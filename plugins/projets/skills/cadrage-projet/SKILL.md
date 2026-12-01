---
name: cadrage-projet
description: Cadrer un nouveau projet (jeu, appli, site, outil) en posant toutes les questions nécessaires avec des cartes de choix, puis rédiger un brief. À utiliser quand l'utilisateur démarre un projet, dit « pose-moi les questions », ou qu'un dépôt n'a pas encore de brief ou de document de conception.
---

# Cadrage de projet

But : ne rien coder avant d'avoir des décisions claires et écrites.

## Déroulé

1. **Lire l'existant** : `CLAUDE.md`, `README.md`, `docs/BRIEF.md`, `docs/GDD.md`, `docs/SPEC.md`. Ne jamais reposer une question déjà tranchée dans ces fichiers.
2. **Lister les questions** à couvrir, groupées par thème :
   - **Objectif** : pour qui, pourquoi, perso ou commercial, date visée.
   - **Périmètre** : fonctionnalités indispensables vs plus tard.
   - **Plateformes et technique** : appareils cibles, moteur ou framework, langage, contraintes de performance.
   - **Contenu** : histoire, univers, données, assets et leurs licences.
   - **Expérience** : contrôles, accessibilité, langues.
   - **Organisation** : temps disponible, niveau du développeur, dépôts, sauvegarde.
   - **Façon de travailler** : autonomie de l'agent, quand s'arrêter pour valider, quand fusionner, budget de tokens et modèle à utiliser, appareils de test, ce que « terminé » veut dire.
   - **Références** : jeux, applis ou sites précis, avec ce qu'il faut en reprendre et ce qui déplaît.
   - **Niveau de qualité attendu** : prototype, version jouable, version commerciale.
3. **Poser les questions avec l'outil de cartes** (AskUserQuestion) :
   - 4 questions maximum par série, 2 à 4 options chacune.
   - L'option recommandée en premier, avec « (Recommandé) » dans le libellé.
   - Chaque question se comprend seule : nommer le projet et le sujet dans la question.
   - `multiSelect: true` quand les choix se cumulent (mécaniques, plateformes…).
   - Enchaîner les séries jusqu'à tout couvrir. Si l'utilisateur répond par un message libre, l'appliquer et ne pas reposer la question.
4. **Ajouter les questions oubliées** que les réponses font apparaître (une décision en entraîne souvent d'autres).
5. **Écrire le résultat** dans `docs/BRIEF.md` (ou compléter le GDD/la spec) : décisions prises, questions restantes, étapes de travail. Puis le faire valider.

## Avant chaque tâche importante

Avant un nouveau système, un niveau ou un écran, poser 1 à 2 séries de cartes pour fixer : le résultat attendu, les cas limites, les critères de validation et ce qu'il ne faut pas toucher.

## Règles

- **Principe : mieux vaut trois séries de questions de trop qu'une tâche refaite.** Ne pas se retenir de poser une question utile.
- **Noter chaque décision** dans les documents du projet (`CLAUDE.md`, `docs/BRIEF.md`, GDD…), pour qu'aucun agent n'ait à la redemander ni à relire tout le projet.
- Recommander une option quand il y a un choix raisonnable par défaut, en une phrase de justification.
- Signaler les choix coûteux (multijoueur, monde ouvert, beaucoup de contenu) et proposer une version plus petite pour commencer.
- Signaler les points juridiques : licences d'assets, marques réelles, classification d'âge, données personnelles.
