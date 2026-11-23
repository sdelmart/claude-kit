---
name: licences-assets
description: Vérifier qu'un asset externe (modèle 3D, texture, son, musique, police) peut être utilisé dans un jeu vendu, et le créditer dans CREDITS.md. À utiliser à chaque ajout d'asset externe.
---

# Licences d'assets pour un jeu commercial

| Source | Licence | Jeu vendu ? | Obligation |
|---|---|---|---|
| Poly Haven | CC0 | ✅ | Aucune (créditer par courtoisie) |
| ambientCG | CC0 | ✅ | Aucune |
| Quixel Megascans / Fab (gratuits) | Licence Fab | ✅ en général | Lire la licence de chaque produit Fab |
| Kenney | CC0 | ✅ | Aucune |
| Sketchfab | **Variable** | Selon le modèle | Vérifier chaque modèle |
| Freesound | **Variable** (CC0, CC-BY, CC-BY-NC) | Selon le son | Vérifier chaque son |
| Google Fonts | OFL ou Apache | ✅ | Garder le fichier de licence |
| Mixamo (animations) | Conditions Adobe | ✅ dans un jeu | Pas de revente des animations seules |

## Interdit pour un jeu vendu
- **CC-BY-NC** (NonCommercial), **CC-BY-ND** (NoDerivatives) si on modifie l'asset.
- « Éditorial uniquement », « usage personnel », licence absente ou floue.
- Modèles qui reproduisent des **marques, logos, personnages ou véhicules/armes de marque** sous licence.

## CC-BY
Autorisé, mais crédit **obligatoire** : auteur, titre, lien, licence, dans `CREDITS.md` **et** dans l'écran de crédits du jeu.

## Procédure à chaque ajout
1. Retrouver la page source et la licence exacte. Si elle est introuvable, ne pas utiliser l'asset.
2. Ajouter une ligne dans `CREDITS.md` : asset, fichier(s) dans le projet, auteur, URL, licence.
3. Ranger le fichier dans `assets/<type>/<source>/` pour garder la traçabilité.
4. Vérifier qu'il passe par Git LFS (`git lfs ls-files`).
