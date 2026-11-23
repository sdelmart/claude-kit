---
name: publication-stores
description: Préparer la sortie d'un jeu Godot sur Steam et Google Play (signature Android, AAB, classification d'âge, page de magasin, notarisation macOS). À utiliser à l'approche d'une démo, d'un accès anticipé ou de la sortie.
---

# Publication Steam et Google Play

## Google Play
- Compte développeur Google Play : frais unique (25 $). Les nouveaux comptes personnels doivent faire un **test fermé** avec des testeurs pendant une période avant la mise en production : vérifier les règles en vigueur.
- Export Android : SDK Android et JDK installés, modèles d'export Godot, format **AAB**, `targetSdk` exigé par Google à jour.
- **Keystore de release** : créé une fois, sauvegardé en plusieurs endroits sûrs, **jamais** dans le dépôt. Activer Play App Signing.
- Classification d'âge : questionnaire **IARC** dans la console (violence, sang, horreur). Être honnête : un jeu gore sera classé 18+.
- Fiche : icône 512×512, image de présentation 1024×500, captures tablette, description FR/EN, politique de confidentialité (URL obligatoire même sans collecte de données).
- Modèle économique : appli payante, ou gratuite avec achat intégré pour débloquer le jeu complet (Google Play Billing).

## Steam
- Steam Direct : 100 $ par jeu. Page « Bientôt disponible » le plus tôt possible pour accumuler des listes de souhaits.
- Intégration : addon **GodotSteam** pour les succès, la sauvegarde dans le cloud, l'overlay.
- Builds Windows et Linux (Steam Deck : tester la manette et l'interface lisible en 1280×800), macOS en option.
- Assets de la page : capsules aux formats demandés, bande-annonce, captures, description FR/EN, classification de contenu mature si besoin.

## macOS
- Distribution hors Steam : compte Apple Developer (99 $/an) pour signer et **notariser**, sinon le jeu est bloqué par Gatekeeper.

## Checklist de sortie
- [ ] Crédits complets (`CREDITS.md` + écran de crédits)
- [ ] Toutes les licences vérifiées
- [ ] Traductions FR/EN complètes
- [ ] Testé sur la tablette et sur PC, avec les 3 types de contrôles
- [ ] Sauvegardes compatibles entre les versions
- [ ] Classification d'âge faite sur chaque magasin
