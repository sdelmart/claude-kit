---
name: gdd-jeu
description: Rédiger ou mettre à jour le Game Design Document (docs/GDD.md) d'un jeu à partir du brief et des réponses de l'utilisateur. À utiliser après le cadrage d'un jeu, ou quand une décision de design change.
---

# Game Design Document

Le GDD fait foi sur le brief. Il est concret, chiffré et découpé pour être codé.

## Plan de `docs/GDD.md`
1. **Résumé** : le jeu en 3 phrases, l'expérience visée, les jeux de référence.
2. **Piliers** : 3 à 4 principes qui tranchent les débats (ex. « Le joueur est toujours vulnérable »).
3. **Boucle de jeu** : la boucle de quelques secondes, celle d'une session, celle de tout le jeu.
4. **Contrôles** : tableau action → clavier/souris → manette → tactile.
5. **Mécaniques** : une sous-section par mécanique, avec règles, valeurs chiffrées de départ (vitesses, durées, dégâts) et interactions.
6. **IA / ennemis** : perception, états, comportements, réglages de difficulté.
7. **Contenu** : niveaux, chapitres ou zones, objets, armes, recettes, sous forme de tableaux.
8. **Progression et économie** : déblocages, récompenses, courbe de difficulté.
9. **Histoire et univers** : synopsis, personnages, comment l'histoire est racontée, fins.
10. **Interface** : HUD, menus, options, accessibilité.
11. **Direction artistique et audio** : références visuelles, palette, ambiance sonore, musique.
12. **Technique** : plateformes, rendu PC/mobile, budgets de performance, sauvegarde, langues.
13. **Périmètre** : version minimale jouable (tranche verticale), version de lancement, idées pour plus tard.
14. **Risques** et questions ouvertes.

## Règles
- Chaque valeur chiffrée est un point de départ réglable (Resource ou `@export`), noté comme tel.
- Marquer clairement ce qui est « lancement » et ce qui est « plus tard ».
- Garder le document à jour à chaque décision et noter la date des changements importants en bas.
