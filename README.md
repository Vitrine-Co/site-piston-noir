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
- Mentions légales : elles décrivent le site de démonstration. Pour un vrai garage, ajouter le dirigeant, le SIRET, la TVA, le médiateur et le traitement des données du formulaire.
- Téléphone et e-mail : `05 36 49 81 58` (tranche réservée à la fiction) et `contact@pistonnoir.example` sont à remplacer.
- Polices : Gelasio et Archivo Narrow sont hébergées dans `fonts/` (licence SIL OFL), aucun appel à Google.
- Remplacer les avis d'exemple par de vrais avis et les tarifs par les prix réels.
- 404 : `build.py` écrit `404.html` avec des chemins absolus. `BASE_404` vaut `/site-piston-noir/` (GitHub Pages) ; mettre `/` avec un nom de domaine propre, remplacer aussi ce préfixe dans `404.html`, puis relancer `python3 build.py`.
- Aperçu local fidèle : lancer `python3 -m http.server` dans le dossier **parent**, puis ouvrir `/site-piston-noir/`.

## SEO
**Adresse actuelle : `https://vitrine-co.github.io/site-piston-noir/`.** Si le site change d'adresse, la remplacer partout :
- `<head>` de chaque page (bloc `<!-- SEO -->` : `canonical`, `og:url`, `og:image`, `twitter:image`) ;
- JSON-LD `AutoRepair` de `index.html` et `contact.html` (`@id`, `url`, `image`, `logo`, `mainEntityOfPage`) ;
- `sitemap.xml` et `robots.txt` (ligne `Sitemap:`).
Commande de contrôle : `grep -rn "vitrine-co.github.io" --include="*.html" --include="*.xml" --include="*.txt" .`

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
