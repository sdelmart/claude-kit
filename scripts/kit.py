#!/usr/bin/env python3
"""Installation à la carte des agents, skills et outils du kit dans un projet.

Le catalogue (catalogue.json, à la racine du kit) décrit chaque élément : genre, type de projet,
dépendances. Un projet n'installe que ce dont il a besoin ; les dépendances suivent toutes seules.

Usage :
  python3 -I scripts/kit.py lister [--type tous|jeu|godot]
  python3 -I scripts/kit.py installer <projet> [--type T] [--elements a b c] [--plugins p q] [--sans x y]
  python3 -I scripts/kit.py mettre-a-jour <projet>
  python3 -I scripts/kit.py verifier

Exemples :
  kit.py lister --type jeu                       # ce qui est utile à un jeu (sortie courte)
  kit.py installer ~/mon-site --type tous        # le minimum pour tout projet
  kit.py installer ~/mon-jeu --elements dev-godot level-designer
  kit.py mettre-a-jour ~/mon-jeu                 # recopie les éléments déjà installés
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
CATALOGUE = KIT / "catalogue.json"
# Chaque type de projet inclut les types plus généraux.
TYPES = {"tous": ["tous"], "jeu": ["tous", "jeu"], "godot": ["tous", "jeu", "godot"]}
FICHIER_PROJET = ".claude/KIT.json"


def charger() -> dict[str, dict]:
    data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    return {e["nom"]: e for e in data["elements"]}


def description(e: dict) -> str:
    if "description" in e:
        return e["description"]
    fichier = KIT / e["chemin"]
    if e["genre"] == "skill":
        fichier = fichier / "SKILL.md"
    m = re.search(r"^description:\s*(.+)$", fichier.read_text(encoding="utf-8"), re.M)
    texte = m.group(1).strip() if m else ""
    # Première phrase seulement : la liste reste courte.
    return texte.split(". ")[0].rstrip(".") + "."


def fermeture(noms: list[str], cat: dict[str, dict]) -> list[str]:
    """Ajoute les dépendances (requiert) de chaque élément, récursivement."""
    vus: list[str] = []
    pile = list(noms)
    while pile:
        n = pile.pop(0)
        if n in vus:
            continue
        if n not in cat:
            sys.exit(f"Élément inconnu : {n} (voir « kit.py lister »)")
        vus.append(n)
        pile.extend(cat[n]["requiert"])
    return vus


def selection(args: argparse.Namespace, cat: dict[str, dict]) -> list[str]:
    noms: list[str] = []
    if args.type:
        noms += [n for n, e in cat.items() if e["type_projet"] in TYPES[args.type]]
    if args.plugins:
        noms += [n for n, e in cat.items() if e["plugin"] in args.plugins]
    noms += args.elements or []
    if not noms:
        sys.exit("Rien à installer : indiquez --type, --plugins ou --elements.")
    sans = set(args.sans or [])
    return [n for n in fermeture([n for n in noms if n not in sans], cat)]


def version_kit() -> str:
    try:
        sortie = subprocess.run(["git", "-C", str(KIT), "rev-parse", "--short", "HEAD"],
                                capture_output=True, text=True, check=True)
        return sortie.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "inconnue"


def copier(projet: Path, noms: list[str], cat: dict[str, dict]) -> None:
    for n in noms:
        e = cat[n]
        src = KIT / e["chemin"]
        if e["genre"] == "agent":
            dst = projet / ".claude/agents" / src.name
        elif e["genre"] == "skill":
            dst = projet / ".claude/skills" / src.name
        else:
            dst = projet / e["chemin"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        if e.get("ne_pas_ecraser") and dst.exists():
            print(f"  {n} : déjà présent, conservé (version adaptée par le projet)")
            continue
        if src.is_dir():
            shutil.rmtree(dst, ignore_errors=True)
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    etat = {"kit": "sdelmart/claude-kit", "version": version_kit(), "elements": sorted(noms)}
    (projet / FICHIER_PROJET).write_text(json.dumps(etat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Ancien fichier texte, gardé pour les projets qui le lisent encore.
    (projet / ".claude/KIT_VERSION").write_text(f"claude-kit {etat['version']} : {len(noms)} éléments (voir KIT.json)\n",
                                                 encoding="utf-8")
    par_genre: dict[str, list[str]] = {}
    for n in sorted(noms):
        par_genre.setdefault(cat[n]["genre"], []).append(n)
    for genre, liste in par_genre.items():
        print(f"  {genre}s ({len(liste)}) : {', '.join(liste)}")
    print(f"Installé dans {projet} (version du kit {etat['version']}). Pensez à committer.")


def cmd_lister(args: argparse.Namespace) -> None:
    cat = charger()
    types = TYPES[args.type] if args.type else list(TYPES["godot"])
    for t in types:
        print(f"## {t}")
        for n, e in sorted(cat.items(), key=lambda x: (x[1]["genre"], x[0])):
            if e["type_projet"] == t:
                dep = f" [requiert : {', '.join(e['requiert'])}]" if e["requiert"] else ""
                print(f"- {e['genre']} {n} : {description(e)}{dep}")


def cmd_installer(args: argparse.Namespace) -> None:
    projet = Path(args.projet).expanduser().resolve()
    if not projet.is_dir():
        sys.exit(f"Dossier introuvable : {projet}")
    cat = charger()
    copier(projet, selection(args, cat), cat)


def cmd_mettre_a_jour(args: argparse.Namespace) -> None:
    projet = Path(args.projet).expanduser().resolve()
    cat = charger()
    fichier = projet / FICHIER_PROJET
    if fichier.exists():
        noms = json.loads(fichier.read_text(encoding="utf-8"))["elements"]
    else:
        # Projet installé avec l'ancien script : on reprend ce qui est présent dans .claude/.
        presents = {p.stem for p in (projet / ".claude/agents").glob("*.md")}
        presents |= {p.name for p in (projet / ".claude/skills").glob("*/")}
        noms = [n for n in cat if n in presents]
        noms += [n for n, e in cat.items() if e["genre"] == "outil" and (projet / e["chemin"]).exists()]
    inconnus = [n for n in noms if n not in cat]
    if inconnus:
        print(f"  Retirés du kit, laissés dans le projet : {', '.join(inconnus)}")
    copier(projet, fermeture([n for n in noms if n in cat], cat), cat)


def cmd_verifier(_: argparse.Namespace) -> None:
    """Contrôle que le catalogue et les fichiers du kit correspondent."""
    cat = charger()
    erreurs: list[str] = []
    rang = {"tous": 0, "jeu": 1, "godot": 2}
    for n, e in cat.items():
        if not (KIT / e["chemin"]).exists():
            erreurs.append(f"{n} : chemin absent ({e['chemin']})")
        if e["type_projet"] not in TYPES:
            erreurs.append(f"{n} : type_projet inconnu ({e['type_projet']})")
        for d in e["requiert"] + e["suggere"]:
            if d not in cat:
                erreurs.append(f"{n} : dépendance inconnue ({d})")
            elif d in e["requiert"] and rang[cat[d]["type_projet"]] > rang[e["type_projet"]]:
                print(f"  note : {n} ({e['type_projet']}) entraîne {d} ({cat[d]['type_projet']})")
    connus = {e["chemin"] for e in cat.values()}
    for p in sorted(KIT.glob("plugins/*/agents/*.md")):
        if str(p.relative_to(KIT)) not in connus:
            erreurs.append(f"agent absent du catalogue : {p.relative_to(KIT)}")
    for p in sorted(KIT.glob("plugins/*/skills/*/")):
        if str(p.relative_to(KIT)).rstrip("/") not in connus:
            erreurs.append(f"skill absent du catalogue : {p.relative_to(KIT)}")
    for err in erreurs:
        print(f"  ERREUR {err}")
    print(f"Catalogue : {len(cat)} éléments, {len(erreurs)} erreur(s).")
    sys.exit(1 if erreurs else 0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="commande", required=True)
    p = sub.add_parser("lister")
    p.add_argument("--type", choices=TYPES)
    p.set_defaults(func=cmd_lister)
    p = sub.add_parser("installer")
    p.add_argument("projet")
    p.add_argument("--type", choices=TYPES)
    p.add_argument("--elements", nargs="*")
    p.add_argument("--plugins", nargs="*")
    p.add_argument("--sans", nargs="*")
    p.set_defaults(func=cmd_installer)
    p = sub.add_parser("mettre-a-jour")
    p.add_argument("projet")
    p.set_defaults(func=cmd_mettre_a_jour)
    p = sub.add_parser("verifier")
    p.set_defaults(func=cmd_verifier)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
