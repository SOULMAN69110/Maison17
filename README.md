# Maison17

Tableau de bord domestique : météo, températures de la maison, production solaire, chauffage et diaporama de photos. Site statique sans serveur, publié avec GitHub Pages et alimenté par des tâches GitHub Actions.

Projet personnel. Les données de la maison ne sont publiées que **chiffrées** ; seule la page météo est en accès libre.

## Pages

| Page | Contenu |
|---|---|
| `index.html` | tableau de bord |
| `historique.html` | courbes des mesures |
| `energie.html`, `bilans.html` | production solaire, consommation et bilans |
| `chauffage.html` | état et réglage du chauffage |
| `photos.html` | albums et diaporama |
| `meteo.html`, `lieux.html` | météo seule et choix du lieu (accès libre) |

## Fonctionnement

1. La tâche `Horloge` relance `Mesures et publication` toutes les 10 minutes.
2. Celle-ci interroge les sources, ajoute les mesures à l'historique chiffré (branche `donnees`) et republie le site.
3. Les pages déchiffrent les données dans le navigateur, avec une phrase d'accès demandée une fois par appareil.

Les réglages faits depuis les pages lancent d'autres tâches GitHub, avec un jeton gardé sur l'appareil.

## Protection des données

- Chiffrement AES-256-GCM, clé tirée de la phrase d'accès (PBKDF2-SHA256) : `outils/coffre.js` côté tâche, `verrou.js` côté pages.
- Identifiants, mots de passe et phrase d'accès sont dans les secrets GitHub Actions, jamais dans le dépôt.
- Sans phrase d'accès, la tâche s'arrête sans rien publier ; avant chaque mise en ligne, elle vérifie qu'aucun fichier de données n'est en clair.

## Fichiers

| Fichier | Rôle |
|---|---|
| `nav.js`, `tele.js`, `veille.js`, `maj.js` | boutons entre pages, télécommande, écran de veille, rechargement après une mise à jour |
| `verrou.js` | phrase d'accès et déchiffrement |
| `outils/` | lecture des sources, historique, chiffrement, envoi des réglages |
| `.github/workflows/` | tâches automatiques |
| `app/`, `polices/` | icônes et manifestes des applis installables, polices (licence SIL OFL) |

## Entretien

- **Mesures figées** : vérifier dans l'onglet Actions qu'une tâche `Horloge` est en cours, sinon la lancer (*Run workflow*). `publie.txt`, sur le site, donne l'heure de la dernière publication.
- **Ajouter une page** : la créer à la racine, puis l'ajouter à la copie de `pages.yml`, à `PAGES` de `nav.js` et à `RACCOURCIS` d'`index.html`.
