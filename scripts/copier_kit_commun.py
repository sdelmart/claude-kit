#!/usr/bin/env python3
"""Copie à la carte du kit commun Godot (addons/kit_commun/) d'un jeu de référence vers un autre jeu.

Le kit de référence décrit ses modules dans addons/kit_commun/modules.json (format : skill kit-commun).
On ne copie que les modules demandés et leurs dépendances. Sans modules.json, tout le kit est copié.

Usage :
  python3 -I scripts/copier_kit_commun.py lister <jeu_reference>
  python3 -I scripts/copier_kit_commun.py copier <jeu_reference> <jeu_cible> [module ...]
  python3 -I scripts/copier_kit_commun.py copier <jeu_reference> <jeu_cible> --memes   # mêmes modules qu'avant

Exemple :
  copier_kit_commun.py copier ~/asile-horreur- ~/parkour-ville- player save
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

DOSSIER = Path("addons/kit_commun")
INSTALLES = "modules_installes.json"


def lire_modules(kit: Path) -> dict | None:
    fichier = kit / "modules.json"
    return json.loads(fichier.read_text(encoding="utf-8")) if fichier.exists() else None


def fermeture(noms: list[str], modules: dict[str, dict]) -> list[str]:
    obligatoires = [n for n, m in modules.items() if m.get("obligatoire")]
    vus: list[str] = []
    pile = obligatoires + list(noms)
    while pile:
        n = pile.pop(0)
        if n in vus:
            continue
        if n not in modules:
            sys.exit(f"Module inconnu : {n} (voir « copier_kit_commun.py lister »)")
        vus.append(n)
        pile.extend(modules[n].get("requiert", []))
    return vus


def version(kit: Path) -> str:
    f = kit / "VERSION"
    return f.read_text(encoding="utf-8").strip() if f.exists() else "inconnue"


def cmd_lister(ref: Path) -> None:
    kit = ref / DOSSIER
    data = lire_modules(kit)
    print(f"Kit commun {version(kit)} dans {ref}")
    if data is None:
        print("  Pas de modules.json : le kit se copie en entier.")
        return
    for n, m in data["modules"].items():
        etat = "obligatoire" if m.get("obligatoire") else "optionnel"
        dep = f" [requiert : {', '.join(m['requiert'])}]" if m.get("requiert") else ""
        print(f"- {n} ({etat}) : {m.get('description', '')}{dep}")


def cmd_copier(ref: Path, cible: Path, demandes: list[str]) -> None:
    src = ref / DOSSIER
    dst = cible / DOSSIER
    if not src.is_dir():
        sys.exit(f"Kit introuvable : {src}")
    data = lire_modules(src)
    if demandes == ["--memes"]:
        f = dst / INSTALLES
        demandes = json.loads(f.read_text(encoding="utf-8"))["modules"] if f.exists() else []
    if dst.exists():
        shutil.rmtree(dst)
    if data is None:
        shutil.copytree(src, dst)
        print(f"Kit {version(src)} copié en entier (pas de modules.json). Pensez à committer.")
        return
    modules = data["modules"]
    choisis = fermeture(demandes, modules)
    dst.mkdir(parents=True)
    for chemin in data.get("toujours", []):
        s = src / chemin
        if s.is_dir():
            shutil.copytree(s, dst / chemin)
        elif s.exists():
            shutil.copy2(s, dst / chemin)
    for n in choisis:
        for chemin in modules[n].get("chemins", []):
            s = src / chemin
            d = dst / chemin
            d.parent.mkdir(parents=True, exist_ok=True)
            if s.is_dir():
                shutil.copytree(s, d, dirs_exist_ok=True)
            elif s.exists():
                shutil.copy2(s, d)
            else:
                print(f"  attention : {chemin} absent du kit de référence")
    etat = {"version": version(src), "modules": sorted(choisis)}
    (dst / INSTALLES).write_text(json.dumps(etat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Kit {etat['version']} : modules {', '.join(etat['modules'])}. "
          "Relisez le CHANGELOG, lancez tools/verifier.sh, puis committez.")


def main() -> None:
    args = sys.argv[1:]
    if len(args) >= 2 and args[0] == "lister":
        cmd_lister(Path(args[1]).expanduser().resolve())
    elif len(args) >= 3 and args[0] == "copier":
        cmd_copier(Path(args[1]).expanduser().resolve(), Path(args[2]).expanduser().resolve(), args[3:])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
