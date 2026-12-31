# 🔴 QR.NOIR — Lecteur de QR codes en ligne

**Un scan. Tout se révèle.**

QR.NOIR est une application web de lecture de QR codes au design moderne, noir, blanc et rouge. Elle permet de décoder le contenu d'un QR code à partir d'une image importée ou d'un lien direct vers une image, sans compte utilisateur ni serveur de décodage.

![Bannière QR.NOIR](og-image.png)

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Utilisation](#utilisation)
- [Installation sur GitHub Pages](#installation-sur-github-pages)
- [Aperçu Discord et réseaux sociaux](#aperçu-discord-et-réseaux-sociaux)
- [Test local](#test-local)
- [Technologies et architecture](#technologies-et-architecture)
- [Confidentialité et sécurité](#confidentialité-et-sécurité)
- [Limites et dépannage](#limites-et-dépannage)
- [Personnalisation](#personnalisation)
- [Crédits et licence](#crédits-et-licence)

## Fonctionnalités

| Fonctionnalité | Description |
| --- | --- |
| 📁 Import d'image | Sélection d'un fichier depuis l'ordinateur ou le téléphone. Les formats courants PNG, JPEG, WebP et GIF sont acceptés si le navigateur sait les décoder. |
| 🖱️ Glisser-déposer | Déposer directement une image dans la zone d'import, sans passer par le sélecteur. |
| 📋 Coller une image | Copier une image dans le presse-papiers, puis la coller dans le site avec Ctrl+V ou Cmd+V (selon les possibilités du navigateur). |
| 🔗 Scanner depuis une URL | Charger une image distante grâce à son adresse HTTP(S) directe, si le serveur autorise son chargement par un autre site (CORS). |
| ⚡ Décodage local | La bibliothèque jsQR est incluse dans le projet. Les pixels de l'image sont analysés directement dans votre navigateur, sans appel à un service externe de décodage. |
| 👁️ Aperçu | Affichage du QR code importé, de son nom ou de sa provenance, et de l'état du traitement. |
| 📝 Résultat | Affichage du contenu brut du QR code : texte, URL, données Wi-Fi, coordonnées ou autres chaînes encodées. Les formats structurés sont affichés comme texte, sans exécuter leur contenu. |
| 📄 Copier | Copier le résultat dans le presse-papiers ; sélection manuelle possible si l'autorisation est refusée. |
| 🌐 Ouvrir un lien | Si le contenu est une URL HTTP ou HTTPS valide, un bouton permet de l'ouvrir dans un nouvel onglet. Aucun lien n'est ouvert automatiquement. |
| ↺ Réinitialiser | Effacer l'image et le résultat, puis préparer un nouveau scan. |
| 🧪 Exemple intégré | Décoder un QR code de test contenant `https://example.com`, sans importer d'image. |
| 🌙 Mode sombre / clair | Interface sombre par défaut ; le thème peut être modifié et le choix est conservé localement lorsque le navigateur l'autorise. |
| 📱 Responsive | Mise en page adaptée aux téléphones, tablettes et ordinateurs. |
| 🎨 Identité visuelle | Favicon rouge et blanche, icône Apple et bannière de partage personnalisée de 1200 × 630 pixels. |
| 💬 Partage social | Balises Open Graph et Twitter Card générées avec l'URL publique exacte lors du déploiement GitHub Pages. |

## Utilisation

### Lire un QR code à partir d'une image

1. Choisir l'onglet **Importer une image**.
2. Cliquer sur **Choisir une image**, glisser-déposer le fichier dans la zone ou coller une image.
3. Attendre la fin de l'analyse.
4. Consulter le contenu décodé dans le panneau **Aperçu & résultat**.
5. Cliquer sur **Copier** ou, si le QR code contient un lien HTTP(S), **Ouvrir le lien**.

Les fichiers importés sont limités à **15 Mo**. Une image nette et correctement cadrée donne de meilleurs résultats.

### Lire un QR code à partir d'une URL

1. Sélectionner l'onglet **Depuis une URL**.
2. Saisir l'adresse directe d'un fichier image contenant un QR code, par exemple `https://exemple.com/qr.png` (adresse illustrative).
3. Cliquer sur **Scanner l'URL**.
4. Consulter le résultat.

Une adresse de page web ordinaire n'est pas une adresse d'image. Si l'accès est bloqué (CORS, accès privé, lien expiré ou contenu HTTP bloqué sur une page HTTPS), télécharger l'image et l'importer manuellement.

### Tester rapidement le site

Cliquer sur **Tester un exemple**. Le résultat attendu est `https://example.com`.

## Installation sur GitHub Pages

Le projet ne nécessite ni serveur applicatif, ni installation de paquets npm, ni clé API. La méthode recommandée utilise GitHub Actions afin de renseigner automatiquement les bonnes URL Open Graph, y compris si le site est hébergé dans un sous-répertoire ou utilise un domaine personnalisé.

### Étape 1 — Créer le dépôt

1. Se connecter à [GitHub](https://github.com/) et créer un dépôt, par exemple `qr-noir`.
2. Choisir un dépôt public, notamment pour que Discord puisse récupérer la page et l'image sans connexion.
3. Décompresser le ZIP dans un dossier local.

### Étape 2 — Ajouter tous les fichiers

Placer le **contenu** du dossier décompressé à la racine du dépôt. Le dossier caché `.github` doit également être ajouté ; il contient le workflow de déploiement.

Avec Git, depuis le dossier décompressé :

```bash
git init
git add .
git commit -m "Initialisation de QR.NOIR"
git branch -M main
git remote add origin https://github.com/VOTRE-PSEUDO/VOTRE-DEPOT.git
git push -u origin main
```

Remplacer `VOTRE-PSEUDO` et `VOTRE-DEPOT` par les valeurs réelles. Ces commandes supposent un nouveau dépôt GitHub vide et un accès Git configuré. Si le dépôt existe déjà, effectuer les modifications dans son clone au lieu de créer un second historique.

### Étape 3 — Activer GitHub Pages

1. Dans le dépôt, ouvrir **Settings → Pages**.
2. Dans **Build and deployment**, sélectionner **GitHub Actions** comme source.
3. Ouvrir l'onglet **Actions**, sélectionner **Publier QR.NOIR sur GitHub Pages**, puis **Run workflow**.
4. Attendre la réussite du workflow. L'adresse est affichée dans le résultat du déploiement et dans **Settings → Pages**.

Les futurs changements sur les branches `main` ou `master` déclenchent automatiquement la publication.

Exemple d'adresse finale : `https://votre-pseudo.github.io/qr-noir/`.

> Important : ne pas sélectionner « Deploy from a branch » pour publier directement les sources de ce ZIP, car le fichier HTML contient une adresse réservée de remplacement (`https://qr-noir.invalid/`). Le workflow la remplace **avant** publication par l'adresse obtenue auprès de GitHub Pages. Ainsi, les robots de partage lisent des URL absolues directement dans le HTML, sans exécuter de JavaScript.

### Alternative — Publication statique manuelle

Si vous préférez publier depuis une branche, générez d'abord la version finale avec Python 3 (en substituant votre vraie URL) :

```bash
python3 scripts/build_pages.py --base-url https://votre-pseudo.github.io/qr-noir/ --output _site
```

Publiez ensuite **le contenu généré de `_site/`**, y compris `.nojekyll`, depuis une branche ou un dossier de publication séparé. Ne publiez pas le dossier source non généré. Conservez les sources et le README dans votre dépôt de développement.

## Aperçu Discord et réseaux sociaux

Lors du partage de l'URL du site, les services compatibles peuvent afficher :

- **Titre :** QR.NOIR — Lecteur de QR codes en ligne
- **Description :** Scannez vos QR codes depuis une image ou une URL. Rapide, simple, gratuit et sans envoi de vos images à un serveur.
- **Bannière :** `og-image.png` (PNG, 1200 × 630 px)

Le fichier HTML contient les balises `og:title`, `og:description`, `og:type`, `og:site_name`, `og:locale`, `og:url`, `og:image`, `og:image:secure_url`, `og:image:type`, `og:image:width`, `og:image:height` et `og:image:alt`, ainsi que les balises Twitter Card `twitter:card`, `twitter:title`, `twitter:description`, `twitter:image` et `twitter:image:alt`. Une URL canonique est également renseignée.

### Vérifier après publication

1. Ouvrir l'adresse GitHub Pages dans un navigateur déconnecté : le site doit être public.
2. Ouvrir `og-image.png` à partir de cette adresse (ex. `https://votre-pseudo.github.io/qr-noir/og-image.png`) : l'image doit s'afficher directement.
3. Afficher le code source HTML et vérifier que `og:url`, `og:image` et `twitter:image` contiennent les vraies URL HTTPS, et non `.invalid`.
4. Copier l'adresse publique et la coller dans un salon Discord où les aperçus de liens sont autorisés.
5. Si un ancien aperçu s'affiche, tenir compte du cache de Discord. Tester une nouvelle URL de partage avec un paramètre différent (par exemple `?v=2`) peut aider, sans garantie de rafraîchissement immédiat.

L'affichage final dépend également des paramètres de Discord et de son cache ; il ne peut être confirmé qu'après le déploiement public.

## Test local

Avec Python 3, depuis la racine du projet :

```bash
python3 -m http.server 8000
```

Ouvrir [http://localhost:8000](http://localhost:8000) et tester le bouton **Tester un exemple**, l'import d'image, le mode clair, la copie et la réinitialisation. Utiliser un serveur HTTP local plutôt que d'ouvrir directement `index.html`, car le chargement de l'exemple peut être bloqué par les règles de sécurité des navigateurs sur `file://`.

Les métadonnées sociales locales ne sont pas destinées à être lues par Discord ; elles sont finalisées au déploiement.

## Technologies et architecture

- **HTML5** : structure de la page, formulaire URL, interface d'import, métadonnées sociales.
- **CSS3** : design responsive, thèmes et animations visuelles.
- **JavaScript natif** : interactions, traitement d'images, presse-papiers et gestion des états.
- **Canvas API** : conversion des images en pixels avant décodage ; réduction des dimensions à 1800 pixels maximum sur le plus grand côté.
- **jsQR 1.4.0** : moteur principal de décodage, inclus localement ; prise en charge des couleurs inversées lors de l'analyse.
- **BarcodeDetector** : solution de secours lorsque le navigateur propose cette API.
- **GitHub Actions** et **Python 3** : génération statique des métadonnées avec l'URL GitHub Pages, sans dépendance d'exécution côté client.

### Arborescence

```text
qr-noir/
├── index.html                    # Interface et métadonnées
├── style.css                     # Thèmes et mise en page
├── app.js                        # Logique du lecteur
├── jsQR.js                       # Bibliothèque de décodage locale
├── LICENSE-jsQR.txt              # Licence Apache 2.0 de jsQR
├── demo-qr.json                  # Matrice du QR de démonstration
├── favicon.ico                   # Favicon multi-résolutions
├── favicon.png                   # Favicon PNG 64 × 64
├── apple-touch-icon.png          # Icône Apple 180 × 180
├── og-image.png                  # Visuel social 1200 × 630
├── .gitignore
├── .github/
│   └── workflows/
│       └── pages.yml             # Publication automatisée
├── scripts/
│   └── build_pages.py            # Injection de l'URL réelle dans le HTML
└── README.md                     # Documentation du projet
```

## Confidentialité et sécurité

- Les images importées et leur contenu sont traités dans le navigateur ; aucun service de décodage externe n'est utilisé.
- Une URL d'image distante déclenche une requête vers le serveur qui l'héberge. Ce serveur peut recevoir votre adresse IP et les informations habituelles d'une requête web.
- Le résultat du scan et les images ne sont pas sauvegardés par l'application.
- Seule la préférence de thème peut être enregistrée dans le stockage local du navigateur.
- QR.NOIR ne garantit pas la fiabilité des destinations encodées. Vérifier tout lien avant de l'ouvrir, notamment les demandes de connexion ou de paiement.
- Les chaînes décodées sont affichées comme texte ; seuls les liens HTTP(S) valides peuvent être ouverts via le bouton prévu.

## Limites et dépannage

| Problème | Solution |
| --- | --- |
| Aucun QR code détecté | Vérifier la netteté, le contraste, le cadrage et la présence du QR code entier ; essayer une image plus nette. |
| Image trop lourde | Réduire la taille en dessous de 15 Mo. |
| URL inaccessible | Utiliser un lien direct public autorisant CORS ; sinon télécharger et importer l'image. |
| Plusieurs QR codes sur une image | Le lecteur affiche un résultat à la fois ; rogner séparément les codes à lire. |
| Le bouton Copier ne fonctionne pas | Autoriser le presse-papiers, ou sélectionner puis copier le texte manuellement. |
| Le QR de test ne se charge pas | Vérifier que le site est servi par HTTP(S) et que `demo-qr.json` est présent. |
| Favicon ancienne ou absente | Vérifier les fichiers, puis rafraîchir le navigateur (son cache peut conserver une ancienne icône). |
| Aperçu Discord absent | Vérifier l'accès public, la vraie URL dans le HTML généré, l'accessibilité de l'image et les paramètres d'aperçu du salon. |
| Échec de publication GitHub | Vérifier que GitHub Actions est la source Pages, que `.github/workflows/pages.yml` est présent et consulter les logs de l'onglet Actions. |

Le site lit les QR codes depuis une image. Il n'inclut ni scanner caméra en direct, ni générateur de QR codes, ni historique de scans.

## Personnalisation

- **Couleurs et thèmes** : modifier les variables CSS de `style.css`, notamment `--red` et les variables des thèmes.
- **Titre et description de partage** : modifier les balises HTML et Twitter/Open Graph dans `index.html`.
- **Icône et bannière** : remplacer les images en gardant leurs noms et dimensions, ou actualiser les références correspondantes.
- **URL du site** : le workflow injecte automatiquement l'URL de GitHub Pages. Conserver les cinq occurrences de l'adresse réservée dans les sources si vous utilisez la génération automatisée.
- **Fonctionnalités** : modifier `app.js` et tester les interactions avant publication.

## Crédits et licence

La bibliothèque [jsQR](https://github.com/cozmo/jsQR) est distribuée sous licence Apache 2.0. Le texte de la licence est inclus dans `LICENSE-jsQR.txt`.

Documentation de référence :

- [Déploiement avec GitHub Pages](https://docs.github.com/fr/pages/getting-started-with-github-pages)
- [Action GitHub configure-pages](https://github.com/actions/configure-pages)
- [Protocole Open Graph](https://ogp.me/)

---

**QR.NOIR** — Un lecteur QR simple, rapide et pensé pour une utilisation quotidienne.
