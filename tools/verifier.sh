#!/usr/bin/env bash
# Vérifications du projet avec une sortie courte (pour économiser le contexte des agents).
#
# Usage :
#   tools/verifier.sh                      # tout : import, lancement Forward+ et Mobile, GUT complet, traductions
#   tools/verifier.sh tests/x/test_y.gd    # import + ce seul fichier de tests (itération rapide)
#   tools/verifier.sh --rapide             # import + GUT complet, sans les lancements ni les traductions
#
# N'affiche que les résumés, les erreurs et les tests en échec. Code de sortie non nul si un contrôle échoue.
set -u
cd "$(dirname "$0")/.."
GODOT="${GODOT:-godot}"
status=0

etape() { printf '[verifier] %s\n' "$1"; }

etape "import"
"$GODOT" --headless --path . --import >/tmp/verifier_import.log 2>&1
grep -E "SCRIPT ERROR|Parse Error|ERROR:" /tmp/verifier_import.log | grep -v "nope.tscn" | head -15

if [[ "${1:-}" == *.gd ]]; then
	etape "GUT : $1"
	"$GODOT" --headless --path . -s addons/gut/gut_cmdln.gd -gexit -gselect="$(basename "$1")" >/tmp/verifier_gut.log 2>&1 || status=1
else
	if [[ "${1:-}" != "--rapide" ]]; then
		for methode in forward_plus mobile; do
			etape "lancement $methode"
			if "$GODOT" --headless --path . --rendering-method "$methode" --quit 2>&1 | grep -E "SCRIPT ERROR|Parse Error|ERROR:" | head -10 | grep -q .; then
				"$GODOT" --headless --path . --rendering-method "$methode" --quit 2>&1 | grep -E "SCRIPT ERROR|Parse Error|ERROR:" | head -10
				status=1
			fi
		done
	fi
	etape "GUT complet"
	"$GODOT" --headless --path . -s addons/gut/gut_cmdln.gd -gexit >/tmp/verifier_gut.log 2>&1 || status=1
fi

# Tests en échec, avec 3 lignes de contexte chacun (au plus 60 lignes).
grep -B2 -A3 "\[Failed\]" /tmp/verifier_gut.log | sed 's/\x1b\[[0-9;]*m//g' | head -60
grep -E "^(Tests|Passing Tests|Failing Tests|Risky/Pending)" /tmp/verifier_gut.log | sed 's/\x1b\[[0-9;]*m//g'
grep -q "^Failing Tests" /tmp/verifier_gut.log && status=1

if [[ "${1:-}" != *.gd && "${1:-}" != "--rapide" ]]; then
	etape "traductions"
	"$GODOT" --headless --path . -s tools/check_translations.gd >/tmp/verifier_tr.log 2>&1 || status=1
	tail -3 /tmp/verifier_tr.log
fi

etape "$([[ $status -eq 0 ]] && echo 'TOUT EST VERT' || echo 'ÉCHEC (journal complet : /tmp/verifier_gut.log)')"
exit $status
