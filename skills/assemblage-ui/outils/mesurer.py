#!/usr/bin/env python3
"""Mesure ciblée : les styles calculés par le navigateur (getComputedStyle) pour des éléments précis,
et la pipette sur une capture pour les couleurs.

Ce sont ces valeurs, et seulement elles, qui remplissent la colonne « valeur mesurée »
du tableau d'assemblage. Aucune valeur plausible de mémoire.

Exemples
  # styles calculés de deux éléments d'une référence, à 1440 de large
  python3 mesurer.py https://exemple.org/page -s h1 -s "button" --largeur 1440

  # même chose sur notre rendu, pour comparer règle par règle
  python3 mesurer.py demo/index.html -s h1 -s ".action" --largeur 390

  # couleur exacte d'un point d'une capture (x,y en px)
  python3 mesurer.py --pipette references/01-reference-1440.png 40,30 700,412

Sortie : JSON sur la sortie standard, à coller ou à résumer dans le tableau d'assemblage.
--sortie FICHIER l'écrit aussi dans un fichier.
"""
import argparse
import json
import pathlib
import sys

PROPRIETES = [
    "fontFamily", "fontSize", "lineHeight", "fontWeight", "letterSpacing", "textTransform", "color",
    "backgroundColor", "backgroundImage", "borderTop", "borderBottom", "borderLeft", "borderRight",
    "borderRadius", "boxShadow", "padding", "margin", "gap", "display", "gridTemplateColumns",
    "maxWidth", "position", "opacity",
]

MESURE_CIBLEE = """([sel, props, n]) => {
  return [...document.querySelectorAll(sel)].slice(0, n).map(e => {
    const s = getComputedStyle(e);
    const r = e.getBoundingClientRect();
    const o = { texte: (e.innerText || '').trim().slice(0, 40),
                boite: [Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)] };
    for (const p of props) {
      const v = s[p];
      if (!v || ['none', 'normal', '0px', 'rgba(0, 0, 0, 0)', 'static', '1', 'auto'].includes(v) || v.startsWith('0px none')) continue;
      o[p] = v;
    }
    return o;
  });
}"""


def pipette(image, points):
    from PIL import Image  # Pillow, seulement pour la pipette
    im = Image.open(image).convert("RGB")
    res = []
    for pt in points:
        x, y = (int(v) for v in pt.split(","))
        r, g, b = im.getpixel((x, y))
        res.append({"point": [x, y], "rgb": f"rgb({r}, {g}, {b})", "hex": f"#{r:02X}{g:02X}{b:02X}"})
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cible", nargs="?", help="adresse https ou fichier local")
    ap.add_argument("-s", "--selecteur", action="append", default=[], help="sélecteur CSS, répétable")
    ap.add_argument("--largeur", type=int, default=1440)
    ap.add_argument("--max", type=int, default=3, help="éléments relevés par sélecteur")
    ap.add_argument("--defilement", type=int, default=0)
    ap.add_argument("--attente", type=int, default=0, help="attente après chargement, en ms")
    ap.add_argument("--pipette", nargs="+", metavar=("IMAGE", "X,Y"), help="image puis points x,y")
    ap.add_argument("--sortie", help="écrit aussi le JSON dans ce fichier")
    args = ap.parse_args()

    if args.pipette:
        res = {"pipette": pipette(args.pipette[0], args.pipette[1:])}
    else:
        if not args.cible or not args.selecteur:
            ap.error("donner une cible et au moins un --selecteur, ou --pipette")
        from playwright.sync_api import sync_playwright
        from commun import hauteur, lancer_chromium, vers_url
        url = vers_url(args.cible)
        res = {"cible": url, "largeur": args.largeur, "elements": {}}
        with sync_playwright() as p:
            nav = lancer_chromium(p)
            page = nav.new_page(viewport={"width": args.largeur, "height": hauteur(args.largeur)})
            rep = page.goto(url, wait_until="domcontentloaded", timeout=40000)
            res["http"] = rep.status if rep else None
            page.wait_for_timeout(args.attente or (3000 if url.startswith("http") else 500))
            page.evaluate("document.fonts && document.fonts.ready")
            if args.defilement:
                page.evaluate(f"window.scrollTo(0, {args.defilement})")
                page.wait_for_timeout(500)
            for sel in args.selecteur:
                res["elements"][sel] = page.evaluate(MESURE_CIBLEE, [sel, PROPRIETES, args.max])
            res["polices_chargees"] = page.evaluate(
                "[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/\"/g, '') + ' ' + f.weight + ' ' + f.style)")
            nav.close()
    texte = json.dumps(res, ensure_ascii=False, indent=1)
    print(texte)
    if args.sortie:
        pathlib.Path(args.sortie).write_text(texte, encoding="utf-8")
    vides = [s for s, v in res.get("elements", {}).items() if not v]
    if vides:
        print("Aucun élément pour : " + ", ".join(vides), file=sys.stderr)


if __name__ == "__main__":
    main()
