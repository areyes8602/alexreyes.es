// ─── LA PIRÀMIDE DE NOMBRES, al racó «Jocs i curiositats»
// (/docencia/juegos/piramide/). Cada maó és la suma dels dos de sota. Se'n
// donen uns quants i s'han d'omplir els altres. Fàcil: tota la base. Normal:
// es resol pas a pas, sumant o restant. Difícil: cal plantejar una equació
// (amb les dades no n'hi ha prou per anar d'un en un, però la solució és única).
(function () {
  'use strict';
  const L = typeof document !== 'undefined' ? (document.documentElement.lang || 'es').slice(0, 2) : 'es';
  const TT = {
    es: { ok: '¡Pirámide completa y correcta!', mal: n => n === 1 ? 'Hay 1 ladrillo que no cuadra.' : `Hay ${n} ladrillos que no cuadran.`, falten: 'Faltan ladrillos por rellenar.' },
    ca: { ok: 'Piràmide completa i correcta!', mal: n => n === 1 ? 'Hi ha 1 maó que no quadra.' : `Hi ha ${n} maons que no quadren.`, falten: 'Falten maons per omplir.' },
    en: { ok: 'Pyramid complete and correct!', mal: n => n === 1 ? '1 brick does not add up.' : `${n} bricks do not add up.`, falten: 'Some bricks are still empty.' },
  };
  const TX = TT[L] || TT.es;
  // Les caselles: fila f (0 = base, n−1 = cim), posició k. Índex lineal.
  function caselles(n) { const c = []; for (let f = 0; f < n; f++) for (let k = 0; k < n - f; k++) c.push([f, k]); return c; }
  function valors(base) {
    const n = base.length, v = [base.slice()];
    for (let f = 1; f < n; f++) { v.push([]); for (let k = 0; k < n - f; k++) v[f].push(v[f - 1][k] + v[f - 1][k + 1]); }
    return v;
  }
  // Es pot resoldre d'un en un (cada pas és una suma o una resta)?
  function perPassos(n, dades) {
    const s = dades.map(r => r.slice()); let canvi = true;
    while (canvi) {
      canvi = false;
      for (let f = 1; f < n; f++) for (let k = 0; k < n - f; k++) {
        const t = s[f][k], a = s[f - 1][k], b = s[f - 1][k + 1];
        const nuls = [t, a, b].filter(x => x == null).length;
        if (nuls !== 1) continue;
        if (t == null) s[f][k] = a + b; else if (a == null) s[f - 1][k] = t - b; else s[f - 1][k + 1] = t - a;
        canvi = true;
      }
    }
    return s.every(r => r.every(x => x != null));
  }
  // La solució és única si les caselles donades determinen la base (rang n).
  function unica(n, donades) {
    // Cada casella (f, k) és Σ C(f, j)·base[k + j]: un vector de coeficients.
    const coef = ([f, k]) => { const v = new Array(n).fill(0); let c = 1; for (let j = 0; j <= f; j++) { v[k + j] = c; c = c * (f - j) / (j + 1); } return v; };
    const M = donades.map(coef); let rang = 0;
    for (let col = 0; col < n && rang < M.length; col++) {
      let p = M.findIndex((r, i) => i >= rang && Math.abs(r[col]) > 1e-9); if (p < 0) continue;
      [M[rang], M[p]] = [M[p], M[rang]];
      for (let i = 0; i < M.length; i++) if (i !== rang) { const q = M[i][col] / M[rang][col]; for (let j = 0; j < n; j++) M[i][j] -= q * M[rang][j]; }
      rang++;
    }
    return rang === n;
  }
  function genera(n, nivell) {
    const max = nivell === 'facil' ? 10 : 15;
    for (let t = 0; t < 4000; t++) {
      const base = Array.from({ length: n }, () => 1 + Math.floor(Math.random() * max));
      const v = valors(base), cs = caselles(n);
      let donades;
      if (nivell === 'facil') donades = cs.filter(([f]) => f === 0);
      else { const bar = cs.slice().sort(() => Math.random() - 0.5); donades = bar.slice(0, n); }
      if (nivell !== 'facil' && donades.every(([f]) => f === 0)) continue;
      const dades = v.map(r => r.map(() => null)); donades.forEach(([f, k]) => { dades[f][k] = v[f][k]; });
      if (!unica(n, donades)) continue;
      const pp = perPassos(n, dades);
      if (nivell === 'normal' && !pp) continue;
      if (nivell === 'dificil' && pp) continue;
      return { n, v, dades };
    }
    return genera(n, 'facil');
  }
  if (typeof module !== 'undefined') { module.exports = { genera, perPassos, unica }; return; }

  const arrel = document.getElementById('piramide');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const E = { n: 4, nivell: 'normal', p: null, msg: '', ok: false };
  function nova() { E.p = genera(E.n, E.nivell); E.msg = ''; E.ok = false; pinta(); }
  function pinta() {
    const { n, dades } = E.p;
    let html = '';
    for (let f = n - 1; f >= 0; f--) {
      html += '<div class="pr-fila">';
      for (let k = 0; k < n - f; k++) {
        const d = dades[f][k];
        html += d != null ? `<span class="pr-mao donat">${d}</span>` : `<input class="pr-mao" inputmode="numeric" data-f="${f}" data-k="${k}" aria-label="${f},${k}">`;
      }
      html += '</div>';
    }
    $('#pr-pir').innerHTML = html;
    $('#pr-pir').style.setProperty('--pr-n', n);
    missatge();
    arrel.querySelectorAll('[data-n]').forEach(b => { const on = +b.dataset.n === E.n; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    arrel.querySelectorAll('[data-nivell]').forEach(b => { const on = b.dataset.nivell === E.nivell; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
  }
  function missatge() { $('#pr-msg').textContent = E.msg; $('#pr-msg').className = 'kb-msg' + (E.ok ? ' ok' : E.msg ? ' ko' : ''); }
  // Es comprova amb les regles (cada maó = suma dels de sota), no amb la solució guardada.
  function comprova() {
    const { n, v } = E.p, val = (f, k) => { const d = E.p.dades[f][k]; if (d != null) return d; const i = arrel.querySelector(`input[data-f="${f}"][data-k="${k}"]`); return i.value.trim() === '' ? null : +i.value; };
    let buits = 0, mals = 0;
    arrel.querySelectorAll('input.pr-mao').forEach(i => { i.classList.remove('be', 'mal'); if (i.value.trim() === '') buits++; });
    if (buits) { E.msg = TX.falten; E.ok = false; return missatge(); }
    arrel.querySelectorAll('input.pr-mao').forEach(i => {
      const f = +i.dataset.f, k = +i.dataset.k, x = +i.value;
      const bo = x === v[f][k];
      i.classList.add(bo ? 'be' : 'mal'); if (!bo) mals++;
    });
    void val; void n;
    E.ok = !mals; E.msg = mals ? TX.mal(mals) : TX.ok; missatge();
  }
  function solucio() {
    arrel.querySelectorAll('input.pr-mao').forEach(i => { i.value = E.p.v[+i.dataset.f][+i.dataset.k]; i.classList.remove('mal'); i.classList.add('be'); });
    E.msg = ''; E.ok = false; missatge();
  }
  arrel.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.n) { E.n = +b.dataset.n; nova(); }
    else if (b.dataset.nivell) { E.nivell = b.dataset.nivell; nova(); }
    else if (b.id === 'pr-comprova') comprova();
    else if (b.id === 'pr-nova') nova();
    else if (b.id === 'pr-sol') solucio();
  });
  arrel.addEventListener('keydown', ev => { if (ev.key === 'Enter' && ev.target.matches('input.pr-mao')) comprova(); });
  arrel.addEventListener('input', ev => { if (ev.target.matches('input.pr-mao')) ev.target.classList.remove('be', 'mal'); });
  nova();
})();
