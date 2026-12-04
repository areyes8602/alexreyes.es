// ─── LES NOVETATS DE L'INICI, EN FORMAT ARXIU ───
// L'HTML continua sent el de sempre (columnes .news-col amb targetes .news-card):
// el llegeixen build_feed.py i qui hi afegeix novetats. Aquí, amb JS, es torna
// un arxiu: a l'esquerra «El més nou» i cada fil (agrupats en Docència i Doctorat),
// a la dreta el fil triat sencer, sense cap caixa amb barra pròpia.
// Sense JS es veuen les targetes, com abans.
(function () {
  const sec = document.querySelector('.news-section');
  const grid = sec && sec.querySelector('.news-grid');
  if (!grid) return;
  const lang = (document.documentElement.lang || 'es').slice(0, 2);
  const LB = {
    es: { nou: 'Lo último', nou_s: 'Todas las novedades, de la más reciente', torna: '‹ Todo' },
    ca: { nou: 'El més nou', nou_s: 'Totes les novetats, de la més recent', torna: '‹ Tot' },
    en: { nou: 'Latest', nou_s: 'All updates, newest first', torna: '‹ All' },
  }[lang] || {};
  const N_NOU = 12;

  // Les dates: «4 dic 2026», «4 des 2026», «Dec 4, 2026», «mar 2026».
  const MESOS = [
    ['ene', 'gen', 'jan'], ['feb'], ['mar'], ['abr', 'apr'], ['may', 'maig'], ['jun', 'juny'],
    ['jul', 'juliol'], ['ago', 'aug'], ['sep', 'set'], ['oct'], ['nov'], ['dic', 'des', 'dec'],
  ];
  function data(t) {
    t = t.toLowerCase().replace(',', '');
    const any = +(t.match(/\b(20\d\d)\b/) || [0, 0])[1];
    const dia = +(t.match(/\b(\d{1,2})\b/) || [0, 1])[1];
    const m = MESOS.findIndex(ms => ms.some(x => new RegExp('\\b' + x + '\\b').test(t)));
    return any * 10000 + (m + 1) * 100 + dia;
  }

  // Els fils, tal com són a l'HTML.
  const grups = [...grid.querySelectorAll('.news-col')].map((col, gi) => ({
    nom: col.querySelector('.news-col-title').textContent.trim(),
    sec: gi === 0 ? 'docencia' : 'doctorado',
    fils: [...col.querySelectorAll('.news-card')].map(card => {
      const cap = card.querySelector('.news-card-head');
      const nom = [...cap.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
      const buit = card.querySelector('.news-card-empty');
      return {
        nom, buit: buit ? buit.textContent.trim() : '',
        items: [...card.querySelectorAll('.news-card-list > li')].map(li => {
          const d = li.querySelector('.news-date');
          return { li, data: d ? d.textContent.trim() : '', ord: d ? data(d.textContent) : 0 };
        }),
      };
    }),
  }));

  let k = 0;
  const entrades = [{ id: 'nou', nom: LB.nou, sub: LB.nou_s, sec: '', n: 0 }];
  grups.forEach(g => g.fils.forEach(f => { f.id = 'f' + (k++); f.sec = g.sec; f.grup = g.nom; entrades.push(f); }));
  const tots = grups.flatMap(g => g.fils.flatMap(f => f.items.map(it => ({ ...it, fil: f }))))
    .sort((a, b) => b.ord - a.ord);

  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const boto = (e, cls) => `<button type="button" class="arx-i${cls}" data-id="${e.id}"${e.sec ? ` data-sec="${e.sec}"` : ''}>` +
    `<span class="arx-it"><span class="arx-tt">${esc(e.nom)}</span>${e.items && e.items.length ? `<span class="arx-n">${e.items.length}</span>` : ''}</span>` +
    (e.sub ? `<span class="arx-is">${esc(e.sub)}</span>` : '') + '</button>';
  let nav = boto(entrades[0], '');
  grups.forEach(g => {
    nav += `<div class="arx-g" data-sec="${g.sec}"><span class="dot"></span>${esc(g.nom)}</div>`;
    g.fils.forEach(f => { nav += boto(f, f.items.length ? '' : ' buida'); });
  });

  const arx = document.createElement('div');
  arx.className = 'arx nov dins';
  arx.innerHTML = `<div class="arx-l sense-num" role="navigation" aria-label="${esc(sec.querySelector('.section-label').textContent)}">${nav}</div>` +
    '<section class="arx-p" aria-live="polite"></section>';
  grid.replaceWith(arx);
  const full = arx.querySelector('.arx-p');

  function fila(it, ambFil) {
    const a = it.li.querySelector('.news-text');
    return `<li${ambFil ? ` data-sec="${it.fil.sec}"` : ''}><span class="news-date">${esc(it.data)}</span><div>` +
      (ambFil ? `<span class="nov-fil">${esc(it.fil.nom)}</span>` : '') + a.outerHTML + '</div></li>';
  }
  function pinta(id) {
    const e = entrades.find(x => x.id === id) || entrades[0];
    arx.querySelectorAll('.arx-i').forEach(b => b.classList.toggle('on', b.dataset.id === e.id));
    if (e.sec) full.dataset.sec = e.sec; else delete full.dataset.sec;
    const llista = e.id === 'nou' ? tots.slice(0, N_NOU) : e.items;
    full.innerHTML = '<div class="arx-pag">' +
      `<button class="arx-torna" type="button">${esc(LB.torna)}</button>` +
      (e.grup ? `<span class="section-label">${esc(e.grup)}</span>` : '') +
      `<div class="arx-cap"><h2>${esc(e.nom)}</h2>${e.items && e.items.length ? `<span class="arx-capn">${e.items.length}</span>` : ''}</div>` +
      (llista.length ? '<ul class="nov-llista">' + llista.map(it => fila(it, e.id === 'nou')).join('') + '</ul>'
                     : `<p class="arx-buit">${esc(e.buit)}</p>`) + '</div>';
    full.querySelector('.arx-torna').addEventListener('click', () => { arx.classList.remove('dins'); arx.scrollIntoView({ block: 'start' }); });
  }
  arx.querySelector('.arx-l').addEventListener('click', ev => {
    const b = ev.target.closest('.arx-i');
    if (!b) return;
    arx.classList.add('dins');
    pinta(b.dataset.id);
    if (window.matchMedia('(max-width: 760px)').matches) arx.scrollIntoView({ block: 'start' });
  });
  pinta('nou');
})();
