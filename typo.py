#!/usr/bin/env python3
"""Piston Noir : typographie française (Python standard, aucune dépendance).

Appliquée par build.py aux pages, aux partials et aux chaînes de script.js. Idempotente.
- apostrophe droite entre deux lettres -> apostrophe typographique ’
- espace insécable avant : (U+00A0) et espace fine insécable avant ; (U+202F), insécable normale avant ! ? (U+00A0, Gelasio dessine la fine trop étroite)
- espaces insécables à l'intérieur des guillemets « … »
- espace insécable entre un nombre et son unité (km, €, h, mm, cm³, min…), dans les milliers
  (espace fine) et dans les numéros de téléphone écrits 05 63 00 00 00
Ne touche QUE le texte visible : jamais les balises, les attributs (href, d, JSON-LD…),
le <head>, les <script> ni les <style>. Dans script.js : seulement l'intérieur des chaînes.
"""
import re

NBSP, NNBSP = " ", " "
L = "A-Za-zÀ-ÖØ-öø-ÿŒœ"
UNITS = r"km|€|h|mm|cm³|cm|min|minutes|ans|an|mois|jours|jour|bars|bar|%|Ko|Mo|m|cl|L|ch"

_RULES = [
    (re.compile(rf"(?<=[{L}])'(?=[{L}])"), "’"),
    (re.compile(r"[   ]+:(?=[\s<]|$)"), NBSP + ":"),
    (re.compile(r" +(?=[;](?:[\s<»\)\"'`]|$))"), NNBSP),
    (re.compile(r" +(?=[!?](?:[\s<»\)\"'`]|$))"), NBSP),
    (re.compile(r"« +"), "«" + NBSP),
    (re.compile(r" +»"), NBSP + "»"),
    (re.compile(r"\b(0\d)[ ](\d\d)[ ](\d\d)[ ](\d\d)[ ](\d\d)\b"), lambda m: NBSP.join(m.groups())),
    (re.compile(r"(?<![\d,])(\d{1,3})[ ](\d{3})(?!\d)"), lambda m: m.group(1) + NNBSP + m.group(2)),
    (re.compile(rf"(\d)[ ](?=(?:{UNITS})(?![{L}\d]))"), lambda m: m.group(1) + NBSP),
    (re.compile(r"\bn°[ ](?=\d)"), "n°" + NBSP),
]


def texte(t):
    for rx, rep in _RULES:
        t = rx.sub(rep, t)
    return t


_TOKEN = re.compile(r"(<!--.*?-->|<[^>]+>)", re.S)
_SKIP_OPEN = re.compile(r"<(script|style|head|textarea)\b", re.I)
_ATTR = re.compile(r'(\s(?:placeholder|aria-label)=")([^"]*)(")')


def html(src):
    """Applique les règles aux nœuds texte (et à placeholder / aria-label) hors head/script/style."""
    out, skip = [], None
    for part in _TOKEN.split(src):
        if not part:
            continue
        if part.startswith("<"):
            if skip:
                if re.match(rf"</{skip}\s*>", part, re.I):
                    skip = None
            else:
                m = _SKIP_OPEN.match(part)
                if m and not part.endswith("/>"):
                    skip = m.group(1).lower()
                elif not part.startswith("<!--"):
                    part = _ATTR.sub(lambda a: a.group(1) + texte(a.group(2)) + a.group(3), part)
            out.append(part)
        else:
            out.append(part if skip else texte(part))
    return "".join(out)


def js(src):
    """Applique les règles à l'intérieur des chaînes '…', "…" et `…` (hors ${…}), jamais au code."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if src.startswith("//", i):
            j = src.find("\n", i); j = n if j < 0 else j
            out.append(src[i:j]); i = j
        elif src.startswith("/*", i):
            j = src.find("*/", i) + 2
            out.append(src[i:j]); i = j
        elif c in "'\"`":
            j, buf, subs = i + 1, [], []
            while j < n and src[j] != c:
                if src[j] == "\\":
                    buf.append(src[j:j + 2]); j += 2; continue
                if c == "`" and src.startswith("${", j):
                    depth, k = 1, j + 2
                    while depth:
                        depth += {"{": 1, "}": -1}.get(src[k], 0); k += 1
                    subs.append(src[j:k]); buf.append(f"\x00{len(subs) - 1}\x01"); j = k; continue
                buf.append(src[j]); j += 1
            body = "".join(buf)
            # les balises HTML et les ${…} des gabarits restent intacts
            if True:
                pieces = re.split(r"(\x00\d+\x01|<[^>]*>)", body)
                body = "".join(p if p.startswith(("\x00", "<")) else texte(p.replace("\\'", "'")).replace("'", "\\'" if c == "'" else "'") for p in pieces)
            body = re.sub(r"\x00(\d+)\x01", lambda m: subs[int(m.group(1))], body)
            out.append(c + body + c); i = j + 1
        else:
            out.append(c); i += 1
    return "".join(out)
