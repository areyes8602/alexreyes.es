// ─── LA PARADOXA DE L'ANIVERSARI, al racó «Jocs i curiositats»
// (/docencia/juegos/cumpleanos/). En un grup de n persones, quina és la
// probabilitat que dues facin anys el mateix dia? 1 − 365·364·…·(365−n+1)/365ⁿ.
// Es veu la corba, es fa un grup a l'atzar sobre un calendari i se'n simulen
// molts per comparar la freqüència amb la teoria. L'idioma surt de <html lang>.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { mesos: ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'], si: d => `Coinciden: ${d}.`, no: 'Nadie coincide en este grupo.', grups: 'grupos', amb: 'con coincidencia', freq: 'frecuencia', teo: 'teórica', persones: 'personas' },
    ca: { mesos: ['gen', 'feb', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'oct', 'nov', 'des'], si: d => `Coincideixen: ${d}.`, no: 'Ningú no coincideix en aquest grup.', grups: 'grups', amb: 'amb coincidència', freq: 'freqüència', teo: 'teòrica', persones: 'persones' },
    en: { mesos: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'], si: d => `Shared birthdays: ${d}.`, no: 'Nobody shares a birthday in this group.', grups: 'groups', amb: 'with a match', freq: 'frequency', teo: 'theory', persones: 'people' },
  };
  const TX = TT[L] || TT.es;
  const arrel = document.getElementById('aniversari');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const DIES = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  const pc = x => (100 * x).toLocaleString(LOC, { maximumFractionDigits: 1, minimumFractionDigits: 1 }) + ' %';
  const P = n => { let q = 1; for (let k = 0; k < n; k++) q *= (365 - k) / 365; return 1 - q; };
  const dia = d => { let m = 0; while (d >= DIES[m]) { d -= DIES[m]; m++; } return `${d + 1} ${TX.mesos[m]}`; };

  const E = { n: 23, grup: null, sim: [0, 0] };
  function grup() {
    const ds = Array.from({ length: E.n }, () => Math.floor(Math.random() * 365));
    const c = {}; ds.forEach(d => { c[d] = (c[d] || 0) + 1; });
    return { ds, c, rep: Object.keys(c).filter(d => c[d] > 1).map(Number) };
  }
  function simula(k) {
    for (let i = 0; i < k; i++) { E.sim[0]++; if (grup().rep.length) E.sim[1]++; }
    pinta();
  }

  function pinta() {
    $('#an-n-val').textContent = E.n;
    $('#an-p').textContent = pc(P(E.n));
    // El calendari: cada mes una fila de caselles.
    const g = E.grup;
    let html = '', d0 = 0;
    DIES.forEach((nd, m) => {
      html += `<div class="an-mes"><span>${TX.mesos[m]}</span>`;
      for (let d = 0; d < nd; d++) { const c = g ? g.c[d0 + d] || 0 : 0; html += `<i class="${c > 1 ? 'rep' : c ? 'un' : ''}"></i>`; }
      html += '</div>'; d0 += nd;
    });
    $('#an-cal').innerHTML = html;
    $('#an-grup-msg').textContent = !g ? '' : g.rep.length ? TX.si(g.rep.map(dia).join(', ')) : TX.no;
    $('#an-grup-msg').className = 'an-msg' + (g && g.rep.length ? ' ok' : '');
    $('#an-sim').innerHTML = E.sim[0] ? `<strong>${pc(E.sim[1] / E.sim[0])}</strong> ${TX.freq} · ${E.sim[1].toLocaleString(LOC)} / ${E.sim[0].toLocaleString(LOC)} ${TX.grups} ${TX.amb} · ${TX.teo} ${pc(P(E.n))}` : '';
    corba();
  }
  function corba() {
    const c = $('#an-corba'), dpr = window.devicePixelRatio || 1, w = c.clientWidth, h = c.clientHeight;
    if (c.width !== Math.round(w * dpr)) { c.width = Math.round(w * dpr); c.height = Math.round(h * dpr); }
    const x = c.getContext('2d'); x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, w, h);
    const cs = getComputedStyle(arrel), v = (k, d) => cs.getPropertyValue(k).trim() || d;
    const acc = v('--accent-ink', '#047857'), feble = v('--text-faint', '#999'), vora = v('--border', '#e8e8e8');
    const NMAX = 80, m = { e: 36, d: 10, t: 10, b: 22 }, W = w - m.e - m.d, H = h - m.t - m.b;
    const X = n => m.e + W * (n - 1) / (NMAX - 1), Y = p => m.t + H * (1 - p);
    x.font = '11px Inter, sans-serif'; x.strokeStyle = vora; x.fillStyle = feble;
    [0, 0.25, 0.5, 0.75, 1].forEach(p => { x.beginPath(); x.moveTo(m.e, Y(p)); x.lineTo(m.e + W, Y(p)); x.stroke(); x.fillText(p * 100 + '%', 2, Y(p) + 4); });
    [1, 10, 20, 30, 40, 50, 60, 70, 80].forEach(n => x.fillText(n, X(n) - 5, h - 5));
    x.strokeStyle = acc; x.lineWidth = 2; x.beginPath();
    for (let n = 1; n <= NMAX; n++) n === 1 ? x.moveTo(X(n), Y(P(n))) : x.lineTo(X(n), Y(P(n)));
    x.stroke();
    x.strokeStyle = '#c2410c'; x.setLineDash([4, 4]); x.lineWidth = 1;
    x.beginPath(); x.moveTo(X(E.n), Y(0)); x.lineTo(X(E.n), Y(P(E.n))); x.lineTo(m.e, Y(P(E.n))); x.stroke(); x.setLineDash([]);
    x.fillStyle = '#c2410c'; x.beginPath(); x.arc(X(E.n), Y(P(E.n)), 5, 0, 7); x.fill();
    if (E.sim[0]) { x.fillStyle = '#6366f1'; x.beginPath(); x.arc(X(E.n), Y(E.sim[1] / E.sim[0]), 4, 0, 7); x.fill(); }
  }

  $('#an-n').addEventListener('input', ev => { E.n = +ev.target.value; E.grup = null; E.sim = [0, 0]; pinta(); });
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.id === 'an-fes') { E.grup = grup(); E.sim[0]++; if (E.grup.rep.length) E.sim[1]++; pinta(); }
    else if (b.dataset.sim) simula(+b.dataset.sim);
    else if (b.dataset.posa) { E.n = +b.dataset.posa; $('#an-n').value = E.n; E.grup = null; E.sim = [0, 0]; pinta(); }
  });
  window.addEventListener('resize', corba);
  E.n = +$('#an-n').value;
  pinta();
})();
