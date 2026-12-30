---
name: installer-kit
description: Installer ou mettre à jour dans un projet uniquement les agents, skills et outils de claude-kit dont il a besoin (catalogue + installation à la carte), et, pour un jeu Godot, uniquement les modules utiles du kit commun. À utiliser au démarrage d'un projet, quand une tâche demande un agent absent, ou pour mettre à jour le kit d'un projet.
---

# Installer le kit à la carte

But : chaque projet n'a que ce qui lui sert. Moins de fichiers dans `.claude/`, donc moins de tokens et moins de bruit.

## 1. Récupérer le kit
- Si `~/claude-kit` (ou un clone du dépôt `sdelmart/claude-kit`) n'existe pas, le cloner : `git clone --depth 1 https://github.com/sdelmart/claude-kit.git`. Dans une session cloud, ajouter d'abord le dépôt à la session.
- Ne lire **que** la sortie des commandes ci-dessous, jamais tout le dépôt.

## 2. Choisir
1. Repérer le type de projet : `tous` (appli, site, outil), `jeu` (tout moteur), `godot` (jeu Godot de la série). Chaque type inclut les plus généraux.
2. `python3 -I <kit>/scripts/kit.py lister --type <type>` : la liste courte des éléments utiles, avec leurs dépendances.
3. Proposer la sélection avec des **cartes de choix** (`multiSelect: true`), les éléments recommandés en premier, groupés par rôle (conception, code, qualité, contenu). Ne proposer que ce que le projet utilisera dans les prochaines étapes ; on pourra en ajouter plus tard.

## 3. Installer
- `python3 -I <kit>/scripts/kit.py installer <projet> --elements a b c` (ou `--type <type>` pour tout un type, `--sans x` pour en exclure). Les dépendances (skills d'un agent, outils) suivent toutes seules.
- Le projet reçoit `.claude/KIT.json` : la liste installée et la version du kit.
- Committer : « Installe les éléments du kit : … ».

## 4. Ajouter un élément en cours de projet
Quand une tâche a besoin d'un agent ou d'un skill absent : `kit.py lister`, puis `kit.py installer <projet> --elements <nom> <déjà installés…>`. Pas besoin de tout réinstaller : relancer avec la liste de `KIT.json` plus le nouveau.

## 5. Mettre à jour
`python3 -I <kit>/scripts/kit.py mettre-a-jour <projet>` recopie les éléments de `KIT.json` dans leur dernière version (et retrouve la liste depuis `.claude/` pour un projet installé à l'ancienne). `tools/verifier.sh` n'est jamais écrasé s'il existe déjà : le projet peut l'avoir adapté.

## 6. Kit commun Godot (jeux de la série)
- `python3 -I <kit>/scripts/copier_kit_commun.py lister <jeu_de_référence>` : les modules du kit commun et leurs dépendances.
- Proposer les modules utiles au jeu (cartes de choix), puis `copier_kit_commun.py copier <jeu_de_référence> <projet> <modules…>`. Les modules obligatoires et les dépendances suivent.
- Mise à jour : `copier_kit_commun.py copier <jeu_de_référence> <projet> --memes`.
- Détails du format des modules : skill `kit-commun`.

## Ajouter un élément au kit lui-même
Créer le fichier (agent ou skill), l'ajouter dans `catalogue.json` (genre, plugin, chemin, `type_projet`, `requiert`, `suggere`), puis `python3 -I scripts/kit.py verifier` et `claude plugin validate .`.
