// ─── LA ONA DE PÈNDOLS, al racó «Jocs i curiositats» (/docencia/juegos/ola-pendulos/).
// Quinze pèndols de llargades triades perquè en 60 s el primer faci 51 oscil·lacions, el
// segon 52… Es desfasen, formen serps i ones, i al cap de 60 s tornen a estar alineats.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { t: 'Tiempo', llarg: 'El más largo', curt: 'El más corto', fases: [[0, 'Todos alineados.'], [3, 'Se desfasan poco a poco: una serpiente.'], [12, 'Ondas que viajan.'], [20, 'A los 20 s: tres grupos.'], [21, 'Ondas, otra vez.'], [29.4, 'A los 30 s: dos filas que se cruzan.'], [30.6, 'Más ondas.'], [39.4, 'A los 40 s: otra vez tres grupos.'], [40.6, 'Ondas que vuelven hacia atrás.'], [57, 'Vuelven a juntarse…'], [59.6, '¡Alineados otra vez a los 60 s!']], cops: n => `${n} oscilaciones en 60 s` },
    ca: { t: 'Temps', llarg: 'El més llarg', curt: 'El més curt', fases: [[0, 'Tots alineats.'], [3, 'Es desfasen a poc a poc: una serp.'], [12, 'Ones que viatgen.'], [20, 'Als 20 s: tres grups.'], [21, 'Ones, un altre cop.'], [29.4, 'Als 30 s: dues files que es creuen.'], [30.6, 'Més ones.'], [39.4, 'Als 40 s: un altre cop tres grups.'], [40.6, 'Ones que tornen enrere.'], [57, 'Es tornen a ajuntar…'], [59.6, 'Alineats un altre cop als 60 s!']], cops: n => `${n} oscil·lacions en 60 s` },
    en: { t: 'Time', llarg: 'Longest', curt: 'Shortest', fases: [[0, 'All in line.'], [3, 'They drift apart slowly: a snake.'], [12, 'Travelling waves.'], [20, 'At 20 s: three groups.'], [21, 'Waves again.'], [29.4, 'At 30 s: two rows crossing.'], [30.6, 'More waves.'], [39.4, 'At 40 s: three groups again.'], [40.6, 'Waves running backwards.'], [57, 'Coming together again…'], [59.6, 'In line again at 60 s!']], cops: n => `${n} swings in 60 s` },
  };
  const TX = TT[L] || TT.es;
  const N = 15, N0 = 51, TC = 60, G = 9.81;
  const periode = k => TC / (N0 + k);
  const llargada = k => G * Math.pow(periode(k) / (2 * Math.PI), 2);
  const angle = (k, t) => Math.cos(2 * Math.PI * t / periode(k));
  if (typeof module !== 'undefined') { module.exports = { periode, llargada, angle }; return; }

  const arrel = document.getElementById('ola');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#ol-cv'), cx = cv.getContext('2d'); const CW = cv.width = 900, CH = cv.height = 480;
  const E = { t: 0, v: 1, rel: null, vista: 'dalt', ult: 0 };
  const dk = () => document.documentElement.dataset.theme === 'dark';
  const f = (x, k) => x.toLocaleString(LOC, { maximumFractionDigits: k, minimumFractionDigits: k });
  function pinta() {
    cx.clearRect(0, 0, CW, CH);
    const t = E.t;
    if (E.vista === 'dalt') {
      // Vista des de dalt: cada pèndol, una bola que va i ve.
      const A = 170, Yc = CH / 2, dx = (CW - 120) / (N - 1);
      cx.strokeStyle = dk() ? '#444' : '#ddd'; cx.lineWidth = 1; cx.beginPath(); cx.moveTo(40, Yc); cx.lineTo(CW - 40, Yc); cx.stroke();
      for (let k = 0; k < N; k++) {
        const x = 60 + k * dx, y = Yc + A * angle(k, t);
        cx.fillStyle = `hsl(${200 + k * 9}, 65%, ${dk() ? 60 : 45}%)`; cx.beginPath(); cx.arc(x, y, 14, 0, 2 * Math.PI); cx.fill();
      }
    } else {
      // Vista de costat (en perspectiva): els fils, de llargades diferents.
      const top = 40, esc = 1050, dx = (CW - 160) / (N - 1);
      cx.strokeStyle = dk() ? '#888' : '#555'; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(50, top); cx.lineTo(CW - 50, top); cx.stroke();
      for (let k = 0; k < N; k++) {
        const Lk = llargada(k) * esc, th = 0.35 * angle(k, t), x0 = 80 + k * dx, x = x0 + Lk * Math.sin(th) * 0.55, y = top + Lk * Math.cos(th);
        cx.strokeStyle = dk() ? '#aaa' : '#666'; cx.lineWidth = 1.2; cx.beginPath(); cx.moveTo(x0, top); cx.lineTo(x, y); cx.stroke();
        cx.fillStyle = `hsl(${200 + k * 9}, 65%, ${dk() ? 60 : 45}%)`; cx.beginPath(); cx.arc(x, y, 11, 0, 2 * Math.PI); cx.fill();
      }
    }
    const tt = t % TC;
    let fr = TX.fases[0][1]; for (const [s, txt] of TX.fases) if (tt >= s) fr = txt;
    $('#ol-msg').textContent = fr;
    $('#ol-t').value = Math.round(tt * 10); $('#ol-t-val').textContent = f(tt, 1) + ' s';
    $('#ol-dades').innerHTML = `<div><dt>${TX.t}</dt><dd>${f(tt, 1)} s</dd></div><div><dt>${TX.llarg}</dt><dd>${f(100 * llargada(0), 1)} cm <span>${TX.cops(N0)}</span></dd></div><div><dt>${TX.curt}</dt><dd>${f(100 * llargada(N - 1), 1)} cm <span>${TX.cops(N0 + N - 1)}</span></dd></div>`;
    $('#ol-play').textContent = E.rel ? $('#ol-play').dataset.atura : $('#ol-play').dataset.juga;
  }
  function para() { cancelAnimationFrame(E.rel); E.rel = null; }
  function bucle(ts) { if (E.ult) E.t += (ts - E.ult) / 1000 * E.v; E.ult = ts; pinta(); E.rel = requestAnimationFrame(bucle); }
  $('#ol-play').addEventListener('click', () => { if (E.rel) { para(); pinta(); } else { E.ult = 0; E.rel = requestAnimationFrame(bucle); } });
  $('#ol-zero').addEventListener('click', () => { E.t = 0; pinta(); });
  $('#ol-t').addEventListener('input', () => { para(); E.t = +$('#ol-t').value / 10; pinta(); });
  const marca = (sel, b) => arrel.querySelectorAll(sel).forEach(x => { const on = x === b; x.classList.toggle('on', on); x.setAttribute('aria-pressed', on); });
  arrel.querySelectorAll('button[data-v]').forEach(b => b.addEventListener('click', () => { E.v = +b.dataset.v; marca('button[data-v]', b); }));
  arrel.querySelectorAll('button[data-vista]').forEach(b => b.addEventListener('click', () => { E.vista = b.dataset.vista; marca('button[data-vista]', b); pinta(); }));
  marca('button[data-v]', arrel.querySelector('button[data-v="1"]')); marca('button[data-vista]', arrel.querySelector('button[data-vista="dalt"]'));
  new MutationObserver(pinta).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  pinta();
})();
