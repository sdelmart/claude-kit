---
name: rendu-pc-mobile
description: Obtenir un rendu réaliste sur PC (Forward+) tout en tenant 60 FPS sur tablette Android (renderer Mobile) dans Godot 4 : préréglages graphiques, éclairage, LOD, budgets. À utiliser pour l'éclairage, les matériaux, l'environnement, les effets ou un problème de performance.
---

# Rendu PC + mobile

## Deux rendus, un projet
- PC : **Forward+**. Tablette : **Mobile** (`rendering_method.mobile="mobile"`).
- Le renderer Mobile n'a **pas** : SDFGI, VoxelGI, brouillard volumétrique, SSR, SSIL. Il garde : PBR, ombres, lightmaps, fog classique, glow, tonemap, réflexions par sondes.
- Donc chaque effet PC doit avoir un **équivalent mobile** :
  - Éclairage global : SDFGI (PC) → **LightmapGI précalculé** (les deux, idéal pour les intérieurs) ou ReflectionProbe + lumière ambiante.
  - Brouillard volumétrique (PC) → fog de profondeur + particules ou cartes de brume (mobile).
  - SSR (PC) → ReflectionProbe.
  - SSAO (PC) → occlusion ambiante dans les textures (cartes AO) et les lightmaps.

## Préréglages (autoload Settings)
| Réglage | Bas | Moyen (cible S9) | Haut | Ultra |
|---|---|---|---|---|
| Échelle 3D | 0.6 | 0.75 (FSR) | 1.0 | 1.0 |
| Ombres | 1024, 1 cascade | 2048, 2 cascades | 4096, 3 | 4096, 4 + douces |
| Distance de vue | courte | moyenne | longue | longue |
| SDFGI / volumétrique / SSR | non | non | oui (PC) | oui (PC) |
| Anticrénelage | aucun | FXAA | TAA ou MSAA 2x | TAA + MSAA |

Choisir le préréglage par défaut selon la plateforme (`OS.has_feature("mobile")`). Limiter le framerate sur mobile (60 par défaut, 120 en option) pour la chauffe et la batterie.

## Budgets indicatifs pour la tablette (60 FPS)
- Appels de dessin visibles : ~300 à 500. Triangles visibles : ~300 000 à 800 000.
- Lumières dynamiques avec ombres à l'écran : 1 à 3. Le reste en lumières sans ombre ou précalculées.
- Textures : 2K maximum sur mobile (4K sur PC via une importation séparée ou des mipmaps limitées), compression ETC2/ASTC.

## Techniques
- **LOD** automatique à l'import des maillages + `visibility_range` pour les détails.
- **Occlusion culling** (OccluderInstance3D) pour les intérieurs et les villes.
- **MultiMeshInstance3D** pour la végétation, les débris, les objets répétés.
- Matériaux : partager les mêmes `StandardMaterial3D`, éviter la transparence (coûteuse sur mobile), préférer l'alpha scissor.
- Lumière d'ambiance réaliste : `WorldEnvironment` avec tonemap ACES ou AgX, exposition, glow léger, ciel physique ou HDRI de Poly Haven.
- Profiler : moniteur de performance de Godot, débogage à distance sur la tablette (« Déployer avec débogage à distance »).

## Règle
Pour chaque effet ajouté : indiquer son coût, son comportement en rendu Mobile et le préréglage minimum où il s'active.
