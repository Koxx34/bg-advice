# bg-advice
# Pioche — BG Advice

Ouvrir index.html dans un navigateur avec stockage local ou lancer python -m http.server 8000 --bind 127.0.0.1 et ouvrir http://127.0.0.1:8000. Le fichier fonctionne seul sur un hébergement statique. Utiliser toujours la même adresse et exporter régulièrement le JSON pour transférer ou sauvegarder ses notes. Les données restent dans le navigateur.

Les 60 fiches initiales sont indicatives, saisies manuellement. Les éditions peuvent varier. Ajouter ses boîtes, puis choisir une note. Pour toi additionne les similarités (70 % de caractéristiques communes normalisées, 18 % de durée et 12 % de capacité maximale) pondérées par la note moins 5,5. Étonne-moi tire parmi les 15 % les plus éloignés de tous les favoris (6/10 ou plus), minimum deux si possible. Sans favori, toute la collection sert de référence. Les filtres de joueurs et durée restent actifs.

## Enrichissement facultatif
Consulter https://boardgamegeek.com/wiki/page/BGG_XML_API2 et les conditions de BoardGameGeek. Après autorisation, définir BGG_TOKEN dans l’environnement local, jamais dans le HTML ou le dépôt. Avec Python 3.10+, lancer par exemple python bgg.py 230802 822 puis choisir Importer JSON et catalogue.json. Les titres principaux peuvent être en anglais. Certains mots-clés sont traduits. Les fiches incomplètes sont ignorées et les titres traduits peuvent créer des doublons. Chaque exécution remplace catalogue.json, importer chaque lot avant le suivant. Une sauvegarde Pioche remplace les données après confirmation tandis qu’un catalogue ajoute les titres absents.
Tests de logique avec DOM simulé : node test.cjs
