// ─── LA BALDUFA QUE ES GIRA (tippe top), al racó «Jocs i curiositats» (/docencia/juegos/tippe-top/).
// Una esfera tallada amb una tija, amb el centre de masses una mica per sota del
// centre de l'esfera. Si gira prou de pressa, el fregament amb la taula la fa
// capgirar fins que acaba girant sobre la tija i el centre de masses puja.
// Model: esfera rígida amb fregament de lliscament (Coulomb suavitzat), RK4.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { t: 'Tiempo', th: 'Inclinación de la tija', gir: 'Giro', cm: 'Altura del centro de masas', voltes: 'vueltas/s', ang: 'inclinación (°)', gira: 'Se ha dado la vuelta: ahora gira sobre la tija.', no: 'No se da la vuelta: gira demasiado despacio.', sense: 'Sin rozamiento no se da la vuelta nunca.', mig: 'Dándose la vuelta…' },
    ca: { t: 'Temps', th: 'Inclinació de la tija', gir: 'Gir', cm: 'Alçada del centre de masses', voltes: 'voltes/s', ang: 'inclinació (°)', gira: "S'ha capgirat: ara gira sobre la tija.", no: 'No es capgira: gira massa a poc a poc.', sense: 'Sense fregament no es capgira mai.', mig: 'Capgirant-se…' },
    en: { t: 'Time', th: 'Stem tilt', gir: 'Spin', cm: 'Height of the centre of mass', voltes: 'turns/s', ang: 'tilt (°)', gira: 'It has flipped over: now it spins on its stem.', no: 'It does not flip: it spins too slowly.', sense: 'Without friction it never flips.', mig: 'Flipping over…' },
  };
  const TX = TT[L] || TT.es;
  const pe = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], vx = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const ad = (a, b) => a.map((x, i) => x + b[i]), es = (s, a) => a.map(x => s * x);

  // Esfera de radi R (m), centre de masses a α·R del centre, massa m (kg).
  const R = 0.02, AL = 0.3, M = 0.015, G = 9.81, A = AL * R;
  const I3 = 0.4 * M * R * R, I1 = I3 * (1 - 2.5 * AL * AL);
  function model(mu) {
    const Iinv = (s, v) => ad(es(1 / I1, v), es((1 / I3 - 1 / I1) * pe(s, v), s));
    const Imul = (s, v) => ad(es(I1, v), es((I3 - I1) * pe(s, v), s));
    // st: s (eix cap a la tija), w (velocitat angular a l'espai), v (velocitat horitzontal del CM).
    function deriv(st) {
      const { s, w, v } = st, ez = [0, 0, 1];
      const r = ad(es(A, s), [0, 0, -R]); // del CM al punt de contacte
      const sp = vx(w, s), vG = [v[0], v[1], -A * sp[2]];
      const vc = ad(vG, vx(w, r)); vc[2] = 0;
      const vn = Math.hypot(vc[0], vc[1]);
      const fh = vn > 0 ? es(-mu * Math.tanh(vn / 1e-3) / vn, vc) : [0, 0, 0];
      const u = Iinv(s, vx(r, ad(ez, fh))), w0 = es(-1, Iinv(s, vx(w, Imul(s, w))));
      // La normal surt de la condició que l'esfera no s'aixeca de la taula.
      const N = (M * G - M * A * (vx(w0, s)[2] + vx(w, vx(w, s))[2])) / (1 + M * A * vx(u, s)[2]);
      return { s: sp, w: ad(es(N, u), w0), v: [N * fh[0] / M, N * fh[1] / M] };
    }
    return function pas(st, h) {
      const S = (x, k, c) => ({ s: x.s.map((y, i) => y + c * k.s[i]), w: x.w.map((y, i) => y + c * k.w[i]), v: x.v.map((y, i) => y + c * k.v[i]) });
      const k1 = deriv(st), k2 = deriv(S(st, k1, h / 2)), k3 = deriv(S(st, k2, h / 2)), k4 = deriv(S(st, k3, h));
      const c = k => (a, i) => (k1[k][i] + 2 * k2[k][i] + 2 * k3[k][i] + k4[k][i]) / 6;
      const r = S(st, { s: st.s.map(c('s')), w: st.w.map(c('w')), v: st.v.map(c('v')) }, h);
      const n = Math.hypot(...r.s); r.s = r.s.map(x => x / n); return r;
    };
  }
  const inici = w => { const th = 0.1; return { s: [Math.sin(th), 0, Math.cos(th)], w: [0, 0, w], v: [0, 0] }; };
  const angle = st => Math.acos(Math.max(-1, Math.min(1, st.s[2]))) * 180 / Math.PI;
  if (typeof module !== 'undefined') { module.exports = { model, inici, angle }; return; }

  const arrel = document.getElementById('tippe-top');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#tt-cv'), cx = cv.getContext('2d'), CW = cv.width, CH = cv.height;
  const gr = $('#tt-gr'), gx = gr.getContext('2d'), GW = gr.width, GH = gr.height;
  const DT = 2e-4, TMAX = 12;
  const E = { st: inici(0), t: 0, hist: [], viu: false, ultim: 0, w0: 150, mu: 0.1 };

  function llanca() {
    E.w0 = +$('#tt-w').value; E.mu = $('#tt-sense').checked ? 0 : 0.1;
    E.pas = model(E.mu); E.st = inici(E.w0); E.t = 0; E.hist = [];
    if (!E.viu) { E.viu = true; E.ultim = performance.now(); requestAnimationFrame(bucle); }
  }
  function bucle(ara) {
    if (!E.viu) return;
    const dt = Math.min(0.05, (ara - E.ultim) / 1000); E.ultim = ara;
    const n = Math.round(dt / DT);
    for (let i = 0; i < n; i++) E.st = E.pas(E.st, DT);
    E.t += n * DT;
    E.hist.push([E.t, angle(E.st), Math.hypot(...E.st.w)]);
    if (E.t >= TMAX) E.viu = false;
    pinta();
    if (E.viu) requestAnimationFrame(bucle);
  }

  // ── Dibuix: esfera tallada (la cara plana i la tija apunten cap a s).
  const S = 3600, EL = 0.22, ce = Math.cos(EL), se = Math.sin(EL), HT = 0.55 * R, LT = 0.9 * R;
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const X0 = CW / 2, Y0 = CH * 0.78;
    const proj = P => [X0 + S * P[0], Y0 - S * (P[2] * ce + P[1] * se), P[1] * ce - P[2] * se];
    const cam = [0, -ce, se]; // cap a l'observador
    const s = E.st.s;
    // El model és una esfera; quan la tija tocaria la taula, s'aixeca el dibuix perquè hi recolzi.
    const C = [0, 0, R + Math.max(0, -(R + (HT + LT + 0.16 * R) * s[2]))];
    // Taula i ombra.
    cx.strokeStyle = fosc ? '#444' : '#d9d6cc'; cx.lineWidth = 1;
    for (const rr of [1.6 * R, 2.8 * R]) { cx.beginPath(); for (let i = 0; i <= 64; i++) { const a = i / 64 * 2 * Math.PI, P = proj([rr * Math.cos(a), rr * Math.sin(a), 0]); i ? cx.lineTo(P[0], P[1]) : cx.moveTo(P[0], P[1]); } cx.stroke(); }
    const Pc = proj(C), P0 = proj([0, 0, 0]);
    cx.fillStyle = fosc ? 'rgba(0,0,0,.45)' : 'rgba(0,0,0,.13)'; cx.beginPath(); cx.ellipse(P0[0], P0[1], R * S * 0.95, R * S * 0.95 * se, 0, 0, 2 * Math.PI); cx.fill();
    // La tija: un cilindre prim de la cara plana cap enfora.
    const tija = () => {
      const a = proj(ad(C, es(HT, s))), b = proj(ad(C, es(HT + LT, s)));
      cx.lineCap = 'round'; cx.strokeStyle = fosc ? '#9a6b3a' : '#8a5a2b'; cx.lineWidth = 0.32 * R * S;
      cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(b[0], b[1]); cx.stroke(); cx.lineCap = 'butt';
    };
    const davant = pe(s, cam) > 0;
    if (!davant) tija();
    // L'esfera, amb ombrejat.
    const gd = cx.createRadialGradient(Pc[0] - 0.35 * R * S, Pc[1] - 0.4 * R * S, 0.1 * R * S, Pc[0], Pc[1], R * S);
    gd.addColorStop(0, fosc ? '#f0a46a' : '#f6b37c'); gd.addColorStop(1, fosc ? '#7a3a18' : '#b5521e');
    cx.fillStyle = gd; cx.beginPath(); cx.arc(Pc[0], Pc[1], R * S, 0, 2 * Math.PI); cx.fill();
    // Un equador (perpendicular a s) per veure la inclinació: la meitat del davant contínua.
    const e1 = Math.abs(s[2]) < 0.9 ? vx(s, [0, 0, 1]) : vx(s, [1, 0, 0]), n1 = Math.hypot(...e1), u = es(1 / n1, e1), v = vx(s, u);
    const anell = (h, rad, col, w) => {
      cx.strokeStyle = col; cx.lineWidth = w;
      for (let i = 0; i < 48; i++) {
        const a0 = i / 48 * 2 * Math.PI, a1 = (i + 1) / 48 * 2 * Math.PI;
        const p = a => ad(ad(C, es(h, s)), ad(es(rad * Math.cos(a), u), es(rad * Math.sin(a), v)));
        const m = re3(p((a0 + a1) / 2), C);
        if (pe(m, cam) < 0) continue;
        const A0 = proj(p(a0)), A1 = proj(p(a1)); cx.beginPath(); cx.moveTo(A0[0], A0[1]); cx.lineTo(A1[0], A1[1]); cx.stroke();
      }
    };
    anell(0, R, fosc ? 'rgba(255,255,255,.55)' : 'rgba(255,255,255,.8)', 2);
    anell(-0.5 * R, Math.sqrt(0.75) * R, fosc ? 'rgba(255,255,255,.3)' : 'rgba(255,255,255,.5)', 1.5);
    // La cara plana: una el·lipse més clara quan mira cap a l'observador.
    if (pe(s, cam) > -0.2) {
      const rc = Math.sqrt(R * R - HT * HT);
      cx.beginPath();
      for (let i = 0; i <= 48; i++) { const a = i / 48 * 2 * Math.PI, P = proj(ad(ad(C, es(HT, s)), ad(es(rc * Math.cos(a), u), es(rc * Math.sin(a), v)))); i ? cx.lineTo(P[0], P[1]) : cx.moveTo(P[0], P[1]); }
      cx.closePath(); cx.fillStyle = fosc ? '#c8804a' : '#f2c49a'; cx.fill(); cx.strokeStyle = fosc ? '#5a2a10' : '#8a3d14'; cx.lineWidth = 1.2; cx.stroke();
    }
    if (davant) tija();
    // El centre de masses (punt negre) i el centre de l'esfera (creu).
    const cm = proj(ad(C, es(-A, s)));
    cx.fillStyle = fosc ? '#111' : '#222'; cx.beginPath(); cx.arc(cm[0], cm[1], 5, 0, 2 * Math.PI); cx.fill();
    cx.strokeStyle = fosc ? '#eee' : '#fff'; cx.lineWidth = 1.5; cx.beginPath(); cx.moveTo(Pc[0] - 6, Pc[1]); cx.lineTo(Pc[0] + 6, Pc[1]); cx.moveTo(Pc[0], Pc[1] - 6); cx.lineTo(Pc[0], Pc[1] + 6); cx.stroke();
  }
  const re3 = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const ml = 46, mr = 10, mt = 12, mb = 26, W = GW - ml - mr, H = GH - mt - mb;
    const X = t => ml + t / TMAX * W, Y = a => mt + H - a / 180 * H;
    gx.strokeStyle = fosc ? '#555' : '#ccc'; gx.lineWidth = 1; gx.font = '13px system-ui, sans-serif'; gx.fillStyle = fosc ? '#bbb' : '#666';
    gx.beginPath(); for (const a of [0, 90, 180]) { gx.moveTo(ml, Y(a)); gx.lineTo(ml + W, Y(a)); } gx.stroke();
    gx.textAlign = 'right'; for (const a of [0, 90, 180]) gx.fillText(a + '°', ml - 6, Y(a) + 4);
    gx.textAlign = 'center'; for (let t = 0; t <= TMAX; t += 2) gx.fillText(t + ' s', X(t), GH - 8);
    const linia = (k, col, f) => { gx.strokeStyle = col; gx.lineWidth = 2; gx.beginPath(); E.hist.forEach((h, i) => { const P = [X(h[0]), Y(f(h[k]))]; i ? gx.lineTo(...P) : gx.moveTo(...P); }); gx.stroke(); };
    linia(1, fosc ? '#8fb3ff' : '#2a5bd7', a => a);
    linia(2, fosc ? '#f0b45a' : '#c57a12', w => Math.min(180, w / 200 * 180));
    gx.textAlign = 'left';
    gx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7'; gx.fillText(TX.ang, ml + 8, mt + 14);
    gx.fillStyle = fosc ? '#f0b45a' : '#c57a12'; gx.fillText(TX.gir, ml + 8, mt + 30);
  }
  function pinta() {
    dibuixa(); grafica();
    const th = angle(E.st), w = Math.hypot(...E.st.w), h = R - A * E.st.s[2];
    const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
    $('#tt-dades').innerHTML = `<div><dt>${TX.t}</dt><dd>${f(E.t, 1)} s</dd></div><div><dt>${TX.th}</dt><dd>${f(th, 0)}°</dd></div><div><dt>${TX.gir}</dt><dd>${f(w / (2 * Math.PI), 1)} ${TX.voltes}</dd></div><div><dt>${TX.cm}</dt><dd>${f(h * 1000, 1)} mm</dd></div>`;
    let msg = '';
    if (E.hist.length) {
      if (th > 150) msg = TX.gira;
      else if (th > 30) msg = TX.mig;
      else if (!E.viu) msg = E.mu === 0 ? TX.sense : TX.no;
    }
    $('#tt-msg').textContent = msg;
    $('#tt-msg').classList.toggle('ok', th > 150);
  }
  $('#tt-w').addEventListener('input', () => { $('#tt-w-val').textContent = (+$('#tt-w').value / (2 * Math.PI)).toLocaleString(LOC, { maximumFractionDigits: 0 }) + ' ' + TX.voltes; });
  arrel.addEventListener('click', ev => { const b = ev.target.closest('button'); if (b && b.id === 'tt-llanca') llanca(); });
  $('#tt-w').dispatchEvent(new Event('input'));
  pinta();
})();
