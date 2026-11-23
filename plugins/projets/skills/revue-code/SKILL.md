---
name: revue-code
description: Grille de revue de code pour tout langage, centrée sur les vrais bugs. À utiliser pour relire un diff, une branche ou une pull request.
---

# Revue de code

Ordre de priorité :

1. **Correction** : le code fait-il ce qui est demandé ? Cas limites (vide, nul, zéro, très grand), erreurs non gérées, conditions de course, ressources non libérées.
2. **Sécurité** : secrets dans le code, entrées non validées, chemins de fichiers contrôlés par l'utilisateur.
3. **Régressions** : appels existants cassés, changement de format de sauvegarde ou d'API sans migration.
4. **Performance** : travail inutile dans les boucles ou à chaque image, allocations répétées, chargements synchrones lourds.
5. **Lisibilité** : noms, fonctions trop longues, duplication, code mort.
6. **Conventions du projet** : celles de `CLAUDE.md`.

## Format du rapport

- Classer par gravité : **bloquant**, **important**, **mineur**.
- Pour chaque point : fichier et ligne (`chemin:ligne`), le problème, un scénario concret qui le déclenche, la correction proposée.
- Ne signaler que ce qui est vérifié en lisant le code. Pas de remarques vagues.
- Finir par ce qui est bien fait, en une ligne.
