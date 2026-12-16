// Cercador i filtre de nivell del rincón de jocs: filtra les targetes pel text (nom, subtítol
// i descripció, sense accents ni majúscules) i pel nivell, i amaga les seccions buides.
(function () {
  const q = document.getElementById('jc-cerca');
  if (!q) return;
  const net = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const cards = [...document.querySelectorAll('.jc-card')].map(c => [c, net(c.textContent)]);
  const seccions = [...document.querySelectorAll('.jc-seccio')];
  const index = document.querySelector('.jc-index'), cap = document.getElementById('jc-cap');
  const nivs = [...document.querySelectorAll('.jc-nivs button')];
  let niv = '';
  function filtra() {
    const paraules = net(q.value).split(/\s+/).filter(Boolean);
    cards.forEach(([c, t]) => { c.hidden = !paraules.every(p => t.includes(p)) || (niv && c.dataset.niv !== niv); });
    let alguna = false;
    seccions.forEach(s => { const n = s.querySelectorAll('.jc-card:not([hidden])').length; s.hidden = !n; alguna = alguna || n > 0; const k = s.querySelector('.jc-n'); if (k) k.textContent = n; });
    index.hidden = paraules.length > 0 || !!niv; cap.hidden = alguna;
  }
  q.addEventListener('input', filtra);
  nivs.forEach(b => b.addEventListener('click', () => {
    niv = b.dataset.niv; nivs.forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); }); filtra();
  }));
})();
