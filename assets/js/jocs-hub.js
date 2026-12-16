// Cercador del rincón de jocs: filtra les targetes pel nom, el subtítol i la descripció,
// sense accents ni majúscules, i amaga les seccions que es queden buides.
(function () {
  const q = document.getElementById('jc-cerca');
  if (!q) return;
  const net = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const cards = [...document.querySelectorAll('.jc-card')].map(c => [c, net(c.textContent)]);
  const seccions = [...document.querySelectorAll('.jc-seccio')];
  const index = document.querySelector('.jc-index'), cap = document.getElementById('jc-cap');
  q.addEventListener('input', () => {
    const paraules = net(q.value).split(/\s+/).filter(Boolean);
    cards.forEach(([c, t]) => { c.hidden = !paraules.every(p => t.includes(p)); });
    let alguna = false;
    seccions.forEach(s => { const n = s.querySelectorAll('.jc-card:not([hidden])').length; s.hidden = !n; alguna = alguna || n > 0; });
    index.hidden = paraules.length > 0; cap.hidden = alguna;
  });
})();
