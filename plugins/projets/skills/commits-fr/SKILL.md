---
name: commits-fr
description: Règles pour les commits et branches Git en français, petits et fréquents. À utiliser à chaque commit, création de branche ou description de pull request.
---

# Commits en français

- **Un commit = un changement logique.** Pas de « gros commit du soir ».
- **Message** : première ligne à l'impératif, 50 à 72 caractères, sans point final. Exemples : « Ajoute la lampe torche avec gestion des piles », « Corrige la détection du sol sur les pentes ».
- **Corps** (si utile) : le *pourquoi*, pas le *comment*. Ligne vide entre le titre et le corps.
- **Branches** : `fonction/lampe-torche`, `correctif/saut-pentes`, `doc/gdd`.
- **Avant de committer** : vérifier `git status` et `git diff --staged`. Rien de secret (clés, keystores, `.env`, mots de passe), rien de généré (builds, caches).
- **Fichiers lourds** : vérifier qu'ils passent par Git LFS (`git lfs ls-files`).
- **Pull request** : titre clair, résumé de ce qui change, comment tester, captures si visuel.
- Ne pas committer ni pousser sans que l'utilisateur l'ait demandé.
