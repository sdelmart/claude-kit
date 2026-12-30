#!/usr/bin/env bash
# Ancien point d'entrée, gardé pour compatibilité : installe tous les éléments des plugins indiqués.
# Préférez l'installation à la carte : python3 -I scripts/kit.py installer <projet> --type ... | --elements ...
#
# Usage : scripts/installer-dans-projet.sh <chemin_du_projet> [plugin ...]   (sans plugin : projets)
set -euo pipefail
KIT="$(cd "$(dirname "$0")/.." && pwd)"
PROJET="${1:?Indiquez le chemin du projet}"
shift || true
exec python3 -I "$KIT/scripts/kit.py" installer "$PROJET" --plugins "${@:-projets}"
