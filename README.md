# Piston Noir · site vitrine de démonstration

**Site fictif** réalisé par Vitrine & Co pour son portfolio : entreprise, avis et tarifs inventés.
Direction artistique « L'exemplaire d'atelier » (revue technique en double page, deux encres).

## Fichiers
- `index.html`, `services.html`, `avis.html`, `contact.html`, `mentions-legales.html`, `404.html`
- `style.css` (feuille unique, mobile d'abord, ruptures 768 / 1024 px), `script.js` (JS vanilla), `favicon.svg`
- `partials/` : en-tête, pied de page, panneau d'outils, fiche, fragments SVG (`svg/base|outils|pneu.svg`)
- `build.py` : réinjecte les fragments dans toutes les pages, applique la typographie française (`typo.py`) et passe `404.html` en chemins absolus
- `typo.py` : apostrophes ’ et espaces insécables (avant « : ; ! ? », dans « … », entre un nombre et son unité, dans les numéros de téléphone), uniquement sur le texte visible : jamais sur les attributs, le `<head>` (bloc SEO compris), le JSON-LD ni le code de `script.js`

## Modifier l'en-tête, le pied de page ou les dessins
1. Éditer le fichier dans `partials/` (ou la page elle-même, hors marqueurs).
2. Lancer `python3 build.py` depuis `site/` (Python 3, aucune dépendance). Le script est idempotent : on peut le relancer sans risque.
Les pages livrées contiennent déjà le résultat : le site fonctionne sans lancer le script.

## Avant une vraie mise en ligne
- Formulaire : remplacer `XXXXXXX` dans `contact.html` (`action="https://formspree.io/f/XXXXXXX"`) par l'identifiant Formspree.
  Tant que `XXXXXXX` est présent, le formulaire affiche « Mode démonstration : aucune donnée n'a été envoyée ».
- Mentions légales : compléter tous les `[À CONFIRMER]` (surlignés en rouge pointillé sur la page) et ne garder qu'un hébergeur.
- Polices : le site charge pour l'instant Gelasio et Archivo Narrow depuis Google Fonts (Google reçoit l'adresse IP des visiteurs ; c'est écrit au § A.8 des mentions légales). **Avant une vraie mise en ligne, les auto-héberger** (procédure ci-dessous).
- Remplacer les avis d'exemple par de vrais avis et les tarifs par les prix réels.
- 404 : `build.py` écrit `404.html` avec des chemins absolus depuis la racine (`/style.css`, `/script.js`, `/index.html`…), pour qu'elle s'affiche correctement à n'importe quelle adresse (`/services/ancien-lien`). Sur un **site de projet GitHub Pages** (`https://compte.github.io/depot/`), mettre `BASE_404 = "/depot/"` en haut de `build.py`, puis relancer `python3 build.py`. En local (`python3 -m http.server` lancé dans `site/`), la 404 fonctionne telle quelle.

## Auto-héberger les polices (à faire avant une vraie mise en ligne)
1. Télécharger les fichiers `woff2` (licence SIL OFL) : sur https://gwfh.mranftl.com/fonts (google-webfonts-helper), choisir **Gelasio** (400, 600, 700, 400 italique, 600 italique) et **Archivo Narrow** (500, 700), jeu de caractères `latin` (+ `latin-ext` si besoin), format `woff2` seulement.
2. Les copier dans `site/fonts/` (ex. `gelasio-v12-latin-regular.woff2`…).
3. Ajouter en haut de `style.css` un bloc `@font-face` par fichier, par exemple :
   ```css
   @font-face{font-family:"Gelasio";font-style:normal;font-weight:400;font-display:swap;src:url("fonts/gelasio-v12-latin-regular.woff2") format("woff2")}
   @font-face{font-family:"Gelasio";font-style:italic;font-weight:600;font-display:swap;src:url("fonts/gelasio-v12-latin-600italic.woff2") format("woff2")}
   @font-face{font-family:"Archivo Narrow";font-style:normal;font-weight:700;font-display:swap;src:url("fonts/archivo-narrow-v30-latin-700.woff2") format("woff2")}
   ```
   (garder exactement les noms `"Gelasio"` et `"Archivo Narrow"` : les variables `--font-serif` et `--font-narrow` les utilisent déjà).
4. Dans le `<head>` des 6 pages, supprimer les 3 lignes Google (`preconnect` vers `fonts.googleapis.com`, `preconnect` vers `fonts.gstatic.com` et la feuille `fonts.googleapis.com/css2…`). Elles sont hors du bloc `<!-- SEO -->` et hors des marqueurs `build.py`. Optionnel : `<link rel="preload" href="fonts/gelasio-v12-latin-700.woff2" as="font" type="font/woff2" crossorigin>` pour la police du titre.
5. Pour `404.html`, écrire les URL de police depuis la racine (`/fonts/…`) ou les laisser dans `style.css` (les chemins de `url()` sont relatifs à la feuille, donc corrects partout).
6. Mentions légales, § A.8 : remplacer le paragraphe « Polices » par « Les polices sont hébergées sur ce site : aucune donnée n’est envoyée à Google à l’affichage. », et au § A.6 retirer « fournies par le service Google Fonts ».
7. Vérifier dans l'onglet Réseau du navigateur qu'aucune requête ne part vers `fonts.googleapis.com` ni `fonts.gstatic.com`. Poids attendu : environ 150 à 200 Ko pour les 7 fichiers.

## SEO
**Domaine provisoire : `https://pistonnoir.fr/`.** Le domaine définitif n'est pas connu : remplacer `https://pistonnoir.fr/` **partout** avant la mise en ligne :
- `<head>` de chaque page (bloc `<!-- SEO -->` : `canonical`, `og:url`, `og:image`, `twitter:image`) ;
- JSON-LD `AutoRepair` de `index.html` et `contact.html` (`@id`, `url`, `image`, `logo`, `mainEntityOfPage`) ;
- `sitemap.xml` et `robots.txt` (ligne `Sitemap:`).
Commande de contrôle : `grep -rn "pistonnoir.fr/" --include="*.html" --include="*.xml" --include="*.txt" .`
(l'adresse e-mail `contact@pistonnoir.fr` est à changer aussi si le domaine change).

- `og-image.jpg` (1200×630) : capture du haut de l'accueil ; à refaire si l'accueil change.
- `mentions-legales.html` et `404.html` sont en `noindex, follow` et absents du sitemap.
- Coordonnées GPS du JSON-LD : centre approximatif de Soual, à remplacer par celles du garage réel. Mettre à jour `<lastmod>` du sitemap à chaque modification de contenu.
- Le bloc `<!-- SEO -->` n'est **pas** un marqueur `build.py` : il est propre à chaque page.

## Hébergement
Publier le dossier tel quel (`partials/`, `build.py`, `typo.py` et ce README peuvent rester, ils ne sont liés nulle part ; `robots.txt` les bloque).

**Netlify**
1. Aller sur app.netlify.com → « Add new site » → « Deploy manually » et glisser-déposer ce dossier, ou connecter le dépôt GitHub.
2. Domaine perso : Site configuration → Domain management → Add a domain.
3. La page `404.html` est utilisée automatiquement.

**GitHub Pages**
1. Créer un dépôt, y pousser le contenu de ce dossier à la racine.
2. Settings → Pages → Source : branche `main`, dossier `/ (root)`.
3. Domaine perso : ajouter un fichier `CNAME` contenant le domaine (ex. `pistonnoir.fr`) et configurer le DNS chez le registrar.
4. Site de projet (`utilisateur.github.io/depot/`) : régler `BASE_404` dans `build.py` puis relancer `python3 build.py`, sinon la 404 perd son style.

## Notes de comportement
- Fiche service sur mobile : vraie modale `<dialog>` (`showModal()`), fond assombri, reste de la page inerte ; Échap, le bouton « Raccrocher l'outil », un toucher sur le fond et le bouton Retour du téléphone la ferment (une seule entrée d'historique, retirée à la fermeture).
- Services sur mobile : « Quand venir, ce qu'on fait » est replié par défaut (défilement court) ; ouvert à partir de 768 px et sans JavaScript.
- Accueil sur mobile : les deux boutons du premier écran sont ceux de la barre fixe « Appeler / Prendre RDV » (pas de doublon), ce qui garde le pneu entier au-dessus de la barre.
- Transitions de couleur (boutons, champs, onglets) : simples repeints au survol ou au focus, sans effet de mise en page ; le défilement n'anime que `transform` (pneu).
