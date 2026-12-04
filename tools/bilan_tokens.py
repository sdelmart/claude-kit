#!/usr/bin/env python3
"""Bilan des tokens d'une conversation Claude Code et estimation de ce qu'elle aurait coûté
sans agents et sans le mode économique.

Usage :
  python3 tools/bilan_tokens.py                          # dernière conversation du projet courant
  python3 tools/bilan_tokens.py --session <id>           # une conversation précise
  python3 tools/bilan_tokens.py --eco-depuis 2026-12-01T17:10:38+00:00
                                                         # date d'activation du mode économique

Mesuré (exact) : tokens de chaque appel au modèle, lus dans les journaux de la conversation
(~/.claude/projects/<projet>/<session>.jsonl) et de ses agents (<session>/subagents/*.jsonl).
Estimé (approximatif, hypothèses affichées) :
  - « sans agents » : chaque appel d'agent fait dans la conversation principale aurait relu tout
    son contexte (taille du contexte principal au lancement de l'agent) ;
  - « sans mode économique » : les agents lancés après son activation auraient consommé autant
    par appel d'outil que ceux d'avant.
N'écrit rien, ne lit que les journaux locaux.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path


@dataclass
class Usage:
    entree: int = 0          # tokens d'entrée non mis en cache
    cache_ecrit: int = 0     # tokens écrits dans le cache
    cache_lu: int = 0        # tokens relus depuis le cache
    sortie: int = 0          # tokens générés (réflexion comprise)
    appels: int = 0          # appels au modèle
    outils: int = 0          # appels d'outils
    debut: datetime | None = None
    contextes: list[tuple[datetime, int]] = field(default_factory=list)

    @property
    def total(self) -> int:
        return self.entree + self.cache_ecrit + self.cache_lu + self.sortie

    @property
    def pondere(self) -> float:
        """Équivalent en tokens d'entrée, selon les rapports de prix de l'API Anthropic :
        cache relu ×0,1, cache écrit (1 h) ×2, sortie ×5. Plus proche de la consommation de quota."""
        return self.entree + self.cache_ecrit * 2.0 + self.cache_lu * 0.1 + self.sortie * 5.0

    def ajouter(self, autre: "Usage") -> None:
        self.entree += autre.entree
        self.cache_ecrit += autre.cache_ecrit
        self.cache_lu += autre.cache_lu
        self.sortie += autre.sortie
        self.appels += autre.appels
        self.outils += autre.outils


def lire_date(texte: str | None) -> datetime | None:
    if not texte:
        return None
    try:
        return datetime.fromisoformat(texte.replace("Z", "+00:00"))
    except ValueError:
        return None


def lire_journal(chemin: Path) -> Usage:
    """Additionne l'usage d'un journal, un appel par requestId (les blocs d'un même appel répètent l'usage)."""
    par_requete: dict[str, tuple[dict, datetime | None, int]] = {}
    usage = Usage()
    with chemin.open(encoding="utf-8", errors="replace") as fichier:
        for ligne in fichier:
            try:
                donnee = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            if donnee.get("type") != "assistant":
                continue
            message = donnee.get("message") or {}
            infos = message.get("usage")
            if not isinstance(infos, dict):
                continue
            outils = sum(1 for bloc in message.get("content") or [] if isinstance(bloc, dict) and bloc.get("type") == "tool_use")
            cle = donnee.get("requestId") or donnee.get("uuid") or str(len(par_requete))
            precedent = par_requete.get(cle)
            outils_total = outils + (precedent[2] if precedent else 0)
            par_requete[cle] = (infos, lire_date(donnee.get("timestamp")), outils_total)
    for infos, date, outils in par_requete.values():
        usage.entree += int(infos.get("input_tokens") or 0)
        usage.cache_ecrit += int(infos.get("cache_creation_input_tokens") or 0)
        usage.cache_lu += int(infos.get("cache_read_input_tokens") or 0)
        usage.sortie += int(infos.get("output_tokens") or 0)
        usage.appels += 1
        usage.outils += outils
        if date is not None:
            if usage.debut is None or date < usage.debut:
                usage.debut = date
            contexte = int(infos.get("input_tokens") or 0) + int(infos.get("cache_creation_input_tokens") or 0) + int(infos.get("cache_read_input_tokens") or 0)
            usage.contextes.append((date, contexte))
    usage.contextes.sort()
    return usage


def contexte_principal_a(principal: Usage, date: datetime | None) -> int:
    """Taille du contexte principal juste avant une date (dernier appel principal connu)."""
    if date is None or not principal.contextes:
        return 0
    taille = 0
    for moment, contexte in principal.contextes:
        if moment > date:
            break
        taille = contexte
    return taille


def fmt(n: float) -> str:
    return f"{int(round(n)):,}".replace(",", " ")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--projet", default=os.getcwd(), help="dossier du projet (par défaut : dossier courant)")
    parser.add_argument("--session", help="identifiant de la conversation (par défaut : la plus récente)")
    parser.add_argument("--eco-depuis", help="date ISO d'activation du mode économique")
    args = parser.parse_args()

    # Claude Code remplace chaque caractère non alphanumérique du chemin par « - » (accents compris).
    # macOS peut écrire les accents en forme décomposée (NFD : « e » + accent) : on essaie les deux formes.
    import re
    import unicodedata
    base = Path.home() / ".claude" / "projects"
    chemin = str(Path(args.projet).resolve())
    candidats = [base / re.sub(r"[^a-zA-Z0-9]", "-", unicodedata.normalize(forme, chemin)) for forme in ("NFC", "NFD")]
    racine = next((c for c in candidats if c.is_dir()), candidats[0])
    if not racine.is_dir() and base.is_dir():
        # Repli : un seul dossier de journaux se terminant par le nom du projet.
        fin = re.sub(r"[^a-zA-Z0-9]", "-", Path(chemin).name)
        proches = [d for d in base.iterdir() if d.is_dir() and d.name.endswith(fin)]
        if len(proches) == 1:
            racine = proches[0]
    if not racine.is_dir():
        print(f"Aucun journal pour ce projet ({racine}).", file=sys.stderr)
        return 1
    if args.session:
        journal = racine / f"{args.session}.jsonl"
    else:
        journaux = sorted(racine.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
        if not journaux:
            print("Aucune conversation trouvée.", file=sys.stderr)
            return 1
        journal = journaux[-1]
    principal = lire_journal(journal)
    eco = lire_date(args.eco_depuis)

    agents: list[tuple[str, str, Usage]] = []
    dossier = journal.with_suffix("") / "subagents"
    for fichier in sorted(dossier.glob("agent-*.jsonl")) if dossier.is_dir() else []:
        meta_chemin = fichier.with_name(fichier.name.replace(".jsonl", ".meta.json"))
        description, type_agent = fichier.stem, "?"
        if meta_chemin.exists():
            try:
                meta = json.loads(meta_chemin.read_text(encoding="utf-8"))
                description = meta.get("description") or description
                type_agent = meta.get("agentType") or type_agent
            except json.JSONDecodeError:
                pass
        usage = lire_journal(fichier)
        if usage.appels:
            agents.append((description, type_agent, usage))
    agents.sort(key=lambda a: a[2].debut or datetime.max.astimezone())

    total_agents = Usage()
    for _, _, usage in agents:
        total_agents.ajouter(usage)
    total = Usage()
    total.ajouter(principal)
    total.ajouter(total_agents)

    print(f"# Bilan des tokens : {journal.stem}\n")
    print("## Mesuré\n")
    print("| Partie | Appels | Entrée | Cache écrit | Cache relu | Sortie | Total brut | Pondéré |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for nom, usage in (("Conversation principale", principal), (f"Agents ({len(agents)})", total_agents), ("**Total**", total)):
        print(f"| {nom} | {fmt(usage.appels)} | {fmt(usage.entree)} | {fmt(usage.cache_ecrit)} | {fmt(usage.cache_lu)} | {fmt(usage.sortie)} | {fmt(usage.total)} | {fmt(usage.pondere)} |")

    print("\n## Agents\n")
    print("| Date | Type | Tâche | Appels | Outils | Total | Tokens par outil |")
    print("|---|---|---|---:|---:|---:|---:|")
    for description, type_agent, usage in agents:
        date = usage.debut.strftime("%d/%m %H:%M") if usage.debut else "?"
        par_outil = usage.total / usage.outils if usage.outils else 0
        print(f"| {date} | {type_agent} | {description} | {fmt(usage.appels)} | {fmt(usage.outils)} | {fmt(usage.total)} | {fmt(par_outil)} |")

    # Estimation 1 : sans agents, chaque appel d'agent aurait relu le contexte principal en plus du sien.
    surcout_sans_agents = 0
    for _, _, usage in agents:
        surcout_sans_agents += usage.appels * contexte_principal_a(principal, usage.debut) * 0.1

    # Estimation 2 : sans mode économique, coût par appel d'outil des agents d'avant appliqué à ceux d'après.
    surcout_sans_eco = 0.0
    avant = [u for _, _, u in agents if eco and u.debut and u.debut < eco and u.outils]
    apres = [u for _, _, u in agents if eco and u.debut and u.debut >= eco and u.outils]
    ratio_avant = sum(u.pondere for u in avant) / max(sum(u.outils for u in avant), 1) if avant else 0
    ratio_apres = sum(u.pondere for u in apres) / max(sum(u.outils for u in apres), 1) if apres else 0
    if avant and apres and ratio_avant > ratio_apres:
        surcout_sans_eco = sum(u.outils for u in apres) * (ratio_avant - ratio_apres)

    print("\n## Estimations (approximatives)\n")
    reel = total.pondere
    def ligne(nom: str, surcout: float) -> None:
        pct = surcout / reel * 100 if reel else 0
        print(f"| {nom} | {fmt(reel + surcout)} | +{fmt(surcout)} (+{pct:.0f} %) |")
    print("En tokens pondérés (équivalent entrée, plus proche du quota consommé).\n")
    print("| Scénario | Tokens pondérés estimés | Écart avec le réel |")
    print("|---|---:|---:|")
    print(f"| Réel | {fmt(reel)} | — |")
    ligne("Sans agents (tout dans la conversation principale)", surcout_sans_agents)
    if eco:
        ligne("Sans mode économique", surcout_sans_eco)
        ligne("Sans agents ni mode économique", surcout_sans_agents + surcout_sans_eco)
    print("\nHypothèses :")
    print("- « Sans agents » : chaque appel d'un agent fait dans la conversation principale aurait relu le contexte principal du moment (taille au lancement de l'agent). Ne compte pas les compactages supplémentaires qu'aurait provoqués ce contexte plus lourd, donc plutôt sous-estimé.")
    if eco:
        print(f"- « Sans mode économique » : agents d'avant le {eco:%d/%m %H:%M} : {fmt(ratio_avant)} tokens pondérés par appel d'outil ({len(avant)} agents) ; après : {fmt(ratio_apres)} ({len(apres)} agents). Les tâches ne sont pas identiques : à lire comme un ordre de grandeur.")
    else:
        print("- Mode économique non estimé : passer --eco-depuis <date ISO>.")
    print("- Pondération : cache relu ×0,1, cache écrit ×2, sortie ×5 (rapports de prix de l'API) ; le « total brut » compte tout à égalité.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
