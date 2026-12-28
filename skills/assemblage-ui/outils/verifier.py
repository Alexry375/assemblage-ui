#!/usr/bin/env python3
"""Vérifie NOTRE rendu avant de le rendre, à 1440 × 900 et 390 × 844.

Bloquant (code de sortie 1) :
  - erreur JavaScript ou erreur dans la console ;
  - requête réseau hors du fichier local (la page doit s'ouvrir en double-clic, sans réseau),
    sauf avec --reseau-permis ;
  - police de repli : la première police déclarée du texte, des titres ou des boutons n'est pas chargée ;
  - débordement horizontal (la page défile de côté) ;
  - tiret long ou demi-cadratin dans le texte visible ou le titre d'onglet ;
  - un mot de la liste --interdits dans le texte visible, le titre ou les fichiers du dossier.

Signalé sans bloquer (à juger à l'œil sur les captures) :
  - texte de moins de 12 px ;
  - fond sombre ;
  - dégradés, ombres ;
  - points de couleur, pastilles, pilules ou badges colorés ;
  - images de plus de 200 Ko, images sans fichier CREDITS.md.

Exemples
  python3 verifier.py demo/index.html
  python3 verifier.py demo/ --interdits "NomReel,NomDeLaReference" --captures captures/verif

Ce script ne remplace pas le regard : il attrape les fautes mécaniques.
Est-ce qu'on comprend l'écran en 5 secondes ? Est-ce que ça a l'air d'un produit de 2026 ?
Ça se juge en ouvrant les captures.
"""
import argparse
import pathlib
import re
import sys

from playwright.sync_api import sync_playwright

from commun import TAILLES, lancer_chromium, vers_url

ANALYSE = r"""() => {
  const cs = e => getComputedStyle(e);
  const vis = e => { const r = e.getBoundingClientRect(); const s = cs(e);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05; };
  const rgb = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const v = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; };
  const sat = c => { const x = rgb(c); if (!x || x.a < 0.3) return 0; const mx = Math.max(x.r, x.g, x.b), mn = Math.min(x.r, x.g, x.b);
    return mx === 0 ? 0 : (mx - mn) / mx; };
  const lum = c => { const x = rgb(c); if (!x || x.a < 0.3) return null; return (0.2126 * x.r + 0.7152 * x.g + 0.0722 * x.b) / 255; };
  const premiere = f => f.split(',')[0].trim().replace(/^["']|["']$/g, '');
  const res = { avertissements: [], erreurs: [] };
  const charges = new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/^["']|["']$/g, '')));
  res.polices_chargees = [...charges];

  // Police de repli : la première police de la pile doit être une police chargée par la page.
  const vus = new Set();
  for (const sel of ['body', 'h1', 'h2', 'h3', 'p', 'button', 'a', 'td', 'li']) {
    for (const e of [...document.querySelectorAll(sel)].filter(vis).slice(0, 3)) {
      const f = premiere(cs(e).fontFamily);
      if (vus.has(f)) continue; vus.add(f);
      if (!charges.has(f) && !/^(monospace)$/i.test(f)) res.erreurs.push(`police de repli : « ${f} » (sur ${sel}) n'est pas une police chargée par la page. Embarquer une police libre.`);
    }
  }

  // Débordement horizontal.
  const deb = document.documentElement.scrollWidth - innerWidth;
  if (deb > 1) {
    const fautifs = [...document.querySelectorAll('body *')].filter(vis)
      .filter(e => e.getBoundingClientRect().right > innerWidth + 1).slice(0, 4)
      .map(e => `${e.tagName.toLowerCase()}${e.className ? '.' + String(e.className).split(' ')[0] : ''}`);
    res.erreurs.push(`débordement horizontal de ${deb} px (éléments : ${fautifs.join(', ')})`);
  }

  // Fond sombre.
  const fonds = [document.documentElement, document.body, document.querySelector('main')].filter(Boolean)
    .map(e => lum(cs(e).backgroundColor)).filter(v => v !== null);
  if (fonds.length && fonds[fonds.length - 1] < 0.25) res.avertissements.push('fond sombre : la règle par défaut est un fond clair');

  let petits = 0, degrades = 0, ombres = 0, points = [], pilules = [];
  for (const e of document.querySelectorAll('body *')) {
    if (!vis(e)) continue;
    const s = cs(e); const r = e.getBoundingClientRect();
    const texte = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
    if (texte && parseFloat(s.fontSize) < 12) petits++;
    if (/gradient/.test(s.backgroundImage)) degrades++;
    if (s.boxShadow !== 'none' && !/inset/.test(s.boxShadow)) ombres++;
    const rayon = parseFloat(s.borderRadius) || 0;
    const rond = rayon >= Math.min(r.width, r.height) / 2 - 1 || s.borderRadius.includes('%');
    const colore = sat(s.backgroundColor) > 0.25 || (sat(s.borderColor) > 0.35 && parseFloat(s.borderWidth) > 0);
    if (rond && colore && r.width <= 16 && r.height <= 16 && !(e.innerText || '').trim())
      points.push(e.tagName.toLowerCase() + (e.className ? '.' + String(e.className).split(' ')[0] : ''));
    if (rond && colore && texte && r.height <= 40 && r.width < 260 && !/^(BUTTON|A|INPUT)$/.test(e.tagName))
      pilules.push(`«${(e.innerText || '').trim().slice(0, 20)}»`);
  }
  if (petits) res.avertissements.push(`${petits} éléments de texte sous 12 px`);
  if (degrades) res.avertissements.push(`${degrades} dégradés`);
  if (ombres) res.avertissements.push(`${ombres} éléments avec une ombre portée`);
  if (points.length) res.avertissements.push(`points de couleur probables (un état se dit par un mot) : ${[...new Set(points)].slice(0, 5).join(', ')}`);
  if (pilules.length) res.avertissements.push(`pilules ou badges colorés probables : ${pilules.slice(0, 5).join(', ')}`);

  // Texte visible, détails ouverts, titre d'onglet compris.
  document.querySelectorAll('details').forEach(d => d.open = true);
  res.texte = document.title + '\n' + document.body.innerText;
  return res;
}"""

IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".avif", ".gif"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cible", help="fichier index.html ou dossier de la démo")
    ap.add_argument("--interdits", default="", help="mots interdits séparés par des virgules, ou chemin d'un fichier (un mot par ligne)")
    ap.add_argument("--reseau-permis", action="store_true", help="ne bloque pas sur les requêtes réseau")
    ap.add_argument("--captures", help="dossier où écrire le premier écran à chaque largeur")
    args = ap.parse_args()

    url = vers_url(args.cible)
    dossier = pathlib.Path(args.cible).resolve()
    dossier = dossier if dossier.is_dir() else dossier.parent
    interdits = []
    if args.interdits:
        p = pathlib.Path(args.interdits)
        brut = p.read_text(encoding="utf-8").splitlines() if p.is_file() else args.interdits.split(",")
        interdits = [m.strip() for m in brut if m.strip()]
    if args.captures:
        pathlib.Path(args.captures).mkdir(parents=True, exist_ok=True)

    erreurs, avertissements = [], []
    with sync_playwright() as p:
        nav = lancer_chromium(p)
        for largeur, (w, h) in TAILLES.items():
            ctx = nav.new_context(viewport={"width": w, "height": h})
            page = ctx.new_page()
            console, reseau = [], []
            page.on("console", lambda m: console.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: console.append(str(e)))
            page.on("request", lambda r: reseau.append(r.url) if not r.url.startswith(("file:", "data:", "blob:", "about:")) else None)
            page.goto(url, wait_until="load", timeout=30000)
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(600)
            if args.captures:
                page.screenshot(path=str(pathlib.Path(args.captures) / f"verif-{largeur}.png"))
            res = page.evaluate(ANALYSE)
            ctx.close()
            pre = f"[{largeur}] "
            erreurs += [pre + e for e in res["erreurs"]]
            avertissements += [pre + a for a in res["avertissements"]]
            if console:
                erreurs.append(pre + "erreurs de console : " + " | ".join(c[:120] for c in console[:5]))
            if reseau:
                msg = pre + f"{len(reseau)} requêtes réseau : " + ", ".join(sorted(set(reseau))[:5])
                (avertissements if args.reseau_permis else erreurs).append(msg)
            texte = res["texte"]
            for signe, nom in (("\u2014", "tiret long"), ("\u2013", "demi-cadratin")):
                lignes = [l.strip()[:90] for l in texte.splitlines() if signe in l]
                if lignes:
                    erreurs.append(pre + f"{nom} dans le texte visible : « {lignes[0]} »" + (f" et {len(lignes) - 1} autres lignes" if len(lignes) > 1 else ""))
            for mot in interdits:
                if re.search(re.escape(mot), texte, re.I):
                    erreurs.append(pre + f"mot interdit visible : {mot}")
            print(f"{largeur} : polices chargées {', '.join(res['polices_chargees']) or 'aucune'}")
        nav.close()

    # Fichiers du dossier : mots interdits dans les sources, poids et sources des images.
    fichiers = [f for f in dossier.rglob("*") if f.is_file()]
    for f in fichiers:
        if f.suffix.lower() in {".html", ".css", ".js", ".json", ".md", ".txt", ".svg"} and interdits:
            contenu = f.read_text(encoding="utf-8", errors="ignore")
            for mot in interdits:
                if re.search(re.escape(mot), contenu, re.I):
                    erreurs.append(f"mot interdit dans {f.relative_to(dossier)} : {mot}")
    images = [f for f in fichiers if f.suffix.lower() in IMAGES]
    lourdes = [f"{f.relative_to(dossier)} ({f.stat().st_size // 1024} Ko)" for f in images if f.stat().st_size > 200 * 1024]
    if lourdes:
        avertissements.append("images de plus de 200 Ko : " + ", ".join(lourdes[:5]))
    if images and not any(f.name.upper().startswith("CREDITS") for f in fichiers):
        avertissements.append("images présentes mais aucun CREDITS.md (source et licence de chaque image)")

    for a in dict.fromkeys(avertissements):
        print("ATTENTION " + a)
    for e in dict.fromkeys(erreurs):
        print("ERREUR    " + e)
    if args.captures:
        print(f"Premiers écrans écrits dans {pathlib.Path(args.captures).resolve()} : ouvre-les et regarde-les.")
    print("OK, aucune faute mécanique." if not erreurs else f"{len(set(erreurs))} erreurs à corriger.")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
