# Mise en production de GeoData Intelligence

## Vérifications avant fusion

- Modifier le contenu dans `_build.py`, régénérer les pages avec `python3 geodata-intelligence/_build.py` et versionner les sorties.
- Exécuter `python3 geodata-intelligence/_check.py` et `node --check geodata-intelligence/navigation.js`. Le workflow GitHub exécute ces mêmes contrôles sur la branche de préproduction et la pull request.
- Tester l’accueil, le choix d’une prestation et le contact dans les deux langues. Ouvrir les sous-menus au clavier, vérifier la carte et contrôler l’affichage à 320 px et sur ordinateur.
- Faire valider les textes publics et le canal sur lequel les prospects pourront envoyer une demande. La page affiche actuellement les profils X et GitHub.
- Comparer la branche avec `main`. Publier après recette et accord sur la mise en ligne.

## Déploiement et contrôle

GitHub Pages suit la branche `main` à la racine du dépôt. Après fusion, attendre que le workflow Pages soit terminé. Ouvrir les pages publiques en français et en anglais, vérifier une page de service, la carte, le menu et le contact. Contrôler que `sitemap.xml` répond en HTTPS à la racine de GeoData Intelligence.

## Retour arrière

Revertir le commit de fusion avec une pull request dédiée, puis suivre le redéploiement GitHub Pages et vérifier à nouveau les deux langues. L’historique Git permet de retrouver la dernière version validée.
