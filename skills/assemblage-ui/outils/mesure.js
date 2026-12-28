// Relevé général d'une page : ce que le navigateur a calculé (getComputedStyle).
// Appelé par capturer.py après le chargement de la page. Ne modifie rien.
// Renvoie les tailles de texte rangées de la plus grande à la plus petite,
// les titres, les paragraphes, les boutons, les images, les tableaux et les conteneurs principaux.
() => {
  const cs = e => getComputedStyle(e);
  const vis = e => {
    const r = e.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && r.top < 2600 && cs(e).visibility !== 'hidden';
  };
  const box = e => {
    const r = e.getBoundingClientRect();
    return [Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)];
  };
  const txt = e => {
    const s = cs(e);
    return `${s.fontSize}/${s.lineHeight} w${s.fontWeight} ${s.color} ls${s.letterSpacing} ff:${s.fontFamily.slice(0, 40)}`;
  };
  const aTexte = e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
  const b = cs(document.body);
  const res = {
    titre_onglet: document.title.slice(0, 80),
    police_body: b.fontFamily.slice(0, 90),
    body: txt(document.body),
    fond_body: b.backgroundColor,
    fond_html: cs(document.documentElement).backgroundColor,
    largeur_document: document.documentElement.scrollWidth,
  };

  // Échelle des tailles : une ligne par couple taille + graisse + police, avec un exemple de texte.
  const tailles = {};
  for (const e of document.querySelectorAll('h1,h2,h3,h4,p,span,a,button,div,li,td,th,dt,dd,strong,label,code')) {
    if (!vis(e) || !aTexte(e)) continue;
    const s = cs(e);
    const k = `${s.fontSize} w${s.fontWeight} ${s.fontFamily.slice(0, 18)}`;
    if (!tailles[k]) tailles[k] = { n: 0, ex: e.textContent.trim().slice(0, 30), c: s.color, lh: s.lineHeight, ls: s.letterSpacing, tt: s.textTransform };
    tailles[k].n++;
  }
  res.tailles = Object.entries(tailles)
    .sort((x, y) => parseFloat(y[0]) - parseFloat(x[0]))
    .slice(0, 18)
    .map(([k, v]) => `${k} lh${v.lh} ls${v.ls} ${v.tt} ${v.c} x${v.n} «${v.ex}»`);

  res.titres = [...document.querySelectorAll('h1,h2,h3')].filter(vis).slice(0, 8)
    .map(e => `${e.tagName} «${e.textContent.trim().slice(0, 40)}» ${txt(e)} mt${cs(e).marginTop} mb${cs(e).marginBottom} box${box(e).join(',')}`);

  res.paragraphes = [...document.querySelectorAll('p')].filter(vis).slice(0, 4)
    .map(e => `«${e.textContent.trim().slice(0, 30)}» ${txt(e)} mb${cs(e).marginBottom} box${box(e).join(',')}`);

  res.boutons = [...document.querySelectorAll('button,a[role=button],[class*=utton],input[type=submit]')]
    .filter(vis)
    .filter(e => { const s = cs(e); return s.backgroundColor !== 'rgba(0, 0, 0, 0)' || s.borderStyle !== 'none'; })
    .slice(0, 6)
    .map(e => { const s = cs(e); return `«${e.textContent.trim().slice(0, 25)}» box${box(e).join(',')} fond${s.backgroundColor} ${s.color} rayon${s.borderRadius} bord${s.borderWidth} ${s.borderColor} ${s.fontSize} w${s.fontWeight} pad${s.padding}`; });

  res.images = [...document.querySelectorAll('img,picture,video,[style*=background-image]')]
    .filter(vis)
    .map(e => ({ e, r: e.getBoundingClientRect() }))
    .filter(o => o.r.width * o.r.height > 6000)
    .sort((x, y) => y.r.width * y.r.height - x.r.width * x.r.height)
    .slice(0, 8)
    .map(({ e }) => { const bx = box(e); return `${e.tagName} box${bx.join(',')} ratio${(bx[2] / bx[3]).toFixed(2)} rayon${cs(e).borderRadius} fit${cs(e).objectFit}`; });

  res.tableaux = [...document.querySelectorAll('table')].filter(vis).slice(0, 2).map(t => {
    const th = t.querySelector('th'), td = t.querySelector('td');
    return `table box${box(t).join(',')} th:${th ? txt(th) + ' pad' + cs(th).padding + ' bb' + cs(th).borderBottom : '-'} td:${td ? txt(td) + ' pad' + cs(td).padding + ' bb' + cs(td).borderBottom : '-'}`;
  });

  res.conteneurs = [...document.querySelectorAll('main,article,[role=main],header,nav,aside,footer')].filter(vis).slice(0, 6)
    .map(e => `${e.tagName}.${(e.className || '').toString().slice(0, 30)} box${box(e).join(',')} maxw${cs(e).maxWidth} pad${cs(e).padding} fond${cs(e).backgroundColor}`);

  res.ombres = [...document.querySelectorAll('body *')].filter(vis).map(e => cs(e).boxShadow).filter(s => s !== 'none')
    .reduce((acc, s) => { acc[s] = (acc[s] || 0) + 1; return acc; }, {});

  return res;
}
