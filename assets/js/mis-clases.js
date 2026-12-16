/* Les meves classes, a la portada: a sota del nom de cada matèria, la unitat
   d'ara («Unitat 5 · Llenguatge algebraic»). La unitat d'ara és la de l'última
   classe de docencia-agenda.json (com fa materia.js); si no n'hi ha, la que
   porta «ara» a docencia-unitats.json. Si falla, queden els enllaços sols. */
(function () {
  const nav = document.querySelector('.mis-clases');
  if (!nav) return;
  const LANG = nav.dataset.lang || 'es', U = nav.dataset.u || 'Unidad';
  const tl = t => (t && typeof t === 'object') ? (t[LANG] || t.es || t.ca || t.en || '') : (t || '');
  const vol = u => fetch(u, { cache: 'no-cache' }).then(r => r.ok ? r.json() : {}).catch(() => ({}));
  Promise.all([vol('/assets/data/docencia-unitats.json'), vol('/assets/data/docencia-agenda.json')]).then(([us, ag]) => {
    nav.querySelectorAll('a[data-codi]').forEach(a => {
      const codi = a.dataset.codi, llista = us[codi] || [];
      const ses = (ag[codi] && ag[codi].sessions) || [];
      const ult = ses.length ? ses[ses.length - 1].unitat : null;
      const u = llista.find(x => x.num === ult) || llista.find(x => x.ara);
      if (!u) return;
      a.querySelector('[data-ara]').textContent = `${U} ${+u.num} · ${tl(u.title)}`;
      // L'enllaç porta directament a la unitat dins la matèria.
      const base = a.getAttribute('href');
      a.setAttribute('href', u.ruta ? base + u.ruta.replace(/^[^#]*/, '') : base + '#u' + u.num);
    });
  });
})();
