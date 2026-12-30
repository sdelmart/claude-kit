#!/usr/bin/env bash
# Copie les agents et skills d'un ou plusieurs plugins du kit dans le dossier .claude/ d'un projet.
# Utile pour les sessions cloud de Claude Code, qui chargent .claude/agents et .claude/skills du dépôt
# mais n'installent pas les plugins d'une marketplace externe.
#
# Usage : scripts/installer-dans-projet.sh <chemin_du_projet> [plugin ...]
# Exemple : scripts/installer-dans-projet.sh ~/Jeux/asile-horreur- projets godot-studio
# Sans plugin indiqué : projets uniquement.
set -euo pipefail

KIT="$(cd "$(dirname "$0")/.." && pwd)"
PROJET="${1:?Indiquez le chemin du projet}"
shift || true
PLUGINS=("${@:-projets}")

[ -d "$PROJET" ] || { echo "Dossier introuvable : $PROJET" >&2; exit 1; }
mkdir -p "$PROJET/.claude/agents" "$PROJET/.claude/skills"

for plugin in "${PLUGINS[@]}"; do
  src="$KIT/plugins/$plugin"
  [ -d "$src" ] || { echo "Plugin inconnu : $plugin" >&2; exit 1; }
  cp "$src"/agents/*.md "$PROJET/.claude/agents/"
  for skill in "$src"/skills/*/; do
    nom="$(basename "$skill")"
    rm -rf "$PROJET/.claude/skills/$nom"
    cp -R "$skill" "$PROJET/.claude/skills/$nom"
  done
  version="$(sed -n 's/.*"version": *"\([^"]*\)".*/\1/p' "$src/.claude-plugin/plugin.json")"
  echo "$plugin $version" 
done | tee "$PROJET/.claude/KIT_VERSION"

# Outils communs : le bilan des tokens (agent comptable-tokens) sert dans tous les projets.
mkdir -p "$PROJET/tools"
cp "$KIT/tools/bilan_tokens.py" "$PROJET/tools/bilan_tokens.py"
# Vérifications à sortie courte pour les jeux Godot (sans écraser une version adaptée par le projet).
for plugin in "${PLUGINS[@]}"; do
  if [ "$plugin" = godot-studio ] && [ ! -f "$PROJET/tools/verifier.sh" ]; then
    cp "$KIT/tools/verifier.sh" "$PROJET/tools/verifier.sh"
  fi
done

echo "Copié dans $PROJET/.claude/ (agents et skills) et $PROJET/tools/ (bilan_tokens.py, verifier.sh pour Godot). Pensez à committer."
