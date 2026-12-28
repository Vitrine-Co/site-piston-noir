#!/usr/bin/env python3
"""Piston Noir : réinjecte les fragments communs dans toutes les pages (Python standard, aucune dépendance).

Marqueurs reconnus dans chaque page .html du dossier :
  <!-- @header -->…<!-- /@header -->      partials/header.html (lien actif marqué)
  <!-- @footer -->…<!-- /@footer -->      partials/footer.html (lien actif marqué)
  <!-- @board -->…<!-- /@board -->        partials/board.html  (panneau d'outils)
  <!-- @svg base outils -->…<!-- /@svg --> sprite intégré : partials/svg/base.svg + outils.svg
Ensuite :
  - typographie française (typo.py) sur les partials, les pages et les chaînes de script.js
    (apostrophes ’, espaces insécables) : uniquement le texte visible, jamais les attributs ni le JSON-LD ;
  - 404.html : chemins absolus depuis la racine (BASE_404), car l'hébergeur sert cette page
    à n'importe quelle adresse (/services/ancien-lien…). Site de projet GitHub Pages : BASE_404 = "/nom-du-depot/".
Usage : python3 build.py   (depuis n'importe quel dossier)
"""
import pathlib
import sys

sys.dont_write_bytecode = True  # pas de __pycache__ dans le dossier publié
import re

import typo

ROOT = pathlib.Path(__file__).resolve().parent
PARTIALS = ROOT / "partials"
BASE_404 = "/site-piston-noir/"
MARK = re.compile(r"<!-- @(?P<name>[\w-]+)(?P<args>[^>]*?)-->.*?<!-- /@(?P=name) -->", re.S)


def lire(nom):
    return (PARTIALS / nom).read_text(encoding="utf-8").strip()


def sprite(args):
    """Assemble un seul <svg> caché avec les fragments demandés (seulement ceux utiles à la page)."""
    corps = "\n".join(lire(f"svg/{n}.svg") for n in args.split())
    return ('<svg class="sprite" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n'
            f"{corps}\n</svg>")


def lien_actif(html, page):
    """Ajoute aria-current="page" aux liens de navigation (data-nav) qui pointent vers la page."""
    return html.replace(f'data-nav href="{page}"', f'data-nav aria-current="page" href="{page}"')


def absolu(html):
    """Préfixe BASE_404 aux href/src relatifs (pas aux ancres #, http, tel:, mailto:, data:)."""
    return re.sub(r'\b(href|src)="(?![#/]|[a-z]+:)([^"]+)"', lambda m: f'{m.group(1)}="{BASE_404}{m.group(2)}"', html)


def injecter(page_path):
    page = page_path.name
    source = page_path.read_text(encoding="utf-8")

    def remplace(m):
        nom, args = m.group("name"), m.group("args").strip()
        if nom == "svg":
            contenu = sprite(args)
        else:
            contenu = lien_actif(lire(f"{nom}.html"), page)
        ouverture = f"<!-- @{nom}{(' ' + args) if args else ''} -->"
        return f"{ouverture}\n{contenu}\n<!-- /@{nom} -->"

    resultat = typo.html(MARK.sub(remplace, source))
    if page == "404.html":
        resultat = absolu(resultat)
    if resultat != source:
        page_path.write_text(resultat, encoding="utf-8")
        print(f"  mis à jour : {page}")
    else:
        print(f"  inchangé   : {page}")


if __name__ == "__main__":
    for f in sorted(PARTIALS.glob("*.html")):
        t = f.read_text(encoding="utf-8")
        if typo.html(t) != t:
            f.write_text(typo.html(t), encoding="utf-8")
            print(f"  typographie : partials/{f.name}")
    js = ROOT / "script.js"
    t = js.read_text(encoding="utf-8")
    if typo.js(t) != t:
        js.write_text(typo.js(t), encoding="utf-8")
        print("  typographie : script.js")
    for p in sorted(ROOT.glob("*.html")):
        injecter(p)
