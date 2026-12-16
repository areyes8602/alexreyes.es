// ─── EL LEVITRÓ, al racó «Jocs i curiositats» (/docencia/juegos/levitron/).
// Una baldufa imantada sura sobre una base imantada. El camp de la base es calcula
// de debò (espires de corrent amb integrals el·líptiques). La baldufa només sura si
// pesa just el que cal (finestra estreta d'alçades on és estable cap amunt i cap
// als costats) i si gira dins d'una finestra de velocitats; l'aire la va frenant.
(function () {
  'use strict';
  const L = (document.documentElement.lang || 'es').slice(0, 2);
  const LOC = L === 'en' ? 'en-US' : L;
  const TT = {
    es: { alt: 'Altura', gir: 'Giro', temps: 'Flotando', voltes: 'vueltas/s', ar: n => n === 1 ? '1 arandela' : `${n} arandelas`,
      flota: 'Flota.', pesat: 'Pesa demasiado: el imán no puede con ella y cae sobre la base.', lleuger: 'Pesa demasiado poco: sube a una altura donde ya no se aguanta por los lados y sale disparada hacia fuera.',
      lent: 'Gira demasiado despacio: se inclina, se da la vuelta y el imán la atrae hacia la base.', rapid: 'Gira demasiado deprisa: el imán no tiene tiempo de seguir al campo y se cae.', frena: s => `El aire la ha ido frenando y, tras ${s} s, ha bajado del giro mínimo: se cae.`,
      u: 'energía potencial', z: 'altura (mm)', fin: 'zona estable', finestra: 'ventana de giro' },
    ca: { alt: 'Alçada', gir: 'Gir', temps: 'Surant', voltes: 'voltes/s', ar: n => n === 1 ? '1 volandera' : `${n} volanderes`,
      flota: 'Sura.', pesat: "Pesa massa: l'imant no pot amb ella i cau sobre la base.", lleuger: 'Pesa massa poc: puja a una alçada on ja no s’aguanta pels costats i surt disparada cap enfora.',
      lent: "Gira massa a poc a poc: s'inclina, es capgira i l'imant l'atrau cap a la base.", rapid: "Gira massa de pressa: l'imant no té temps de seguir el camp i cau.", frena: s => `L'aire l'ha anat frenant i, al cap de ${s} s, ha baixat del gir mínim: cau.`,
      u: 'energia potencial', z: 'alçada (mm)', fin: 'zona estable', finestra: 'finestra de gir' },
    en: { alt: 'Height', gir: 'Spin', temps: 'Floating', voltes: 'turns/s', ar: n => n === 1 ? '1 washer' : `${n} washers`,
      flota: 'It floats.', pesat: 'Too heavy: the magnet cannot hold it and it drops onto the base.', lleuger: 'Too light: it rises to a height where it is no longer held from the sides and it shoots off sideways.',
      lent: 'Spinning too slowly: it tilts, flips over and the magnet pulls it down onto the base.', rapid: 'Spinning too fast: the magnet cannot keep up with the field and it falls.', frena: s => `The air has slowed it down and, after ${s} s, it dropped below the minimum spin: it falls.`,
      u: 'potential energy', z: 'height (mm)', fin: 'stable zone', finestra: 'spin window' },
  };
  const TX = TT[L] || TT.es;

  // ── El camp de la base: un anell imantat (espira exterior +, interior −, tres capes).
  // Unitats: μ0·I/(2π) = 1, longituds en metres.
  function el(m) { // integrals el·líptiques K, E (paràmetre m = k²), per la mitjana aritmeticogeomètrica
    let a = 1, b = Math.sqrt(1 - m), c = Math.sqrt(m), s = 0.5 * c * c, p = 0.5;
    for (let i = 0; i < 25 && Math.abs(c) > 1e-16; i++) { const an = (a + b) / 2; c = (a - b) / 2; b = Math.sqrt(a * b); a = an; p *= 2; s += p * c * c; }
    const K = Math.PI / (2 * a); return [K, K * (1 - s)];
  }
  function espira(a, r, z) {
    const q = (a + r) ** 2 + z * z, [K, E] = el(4 * a * r / q), d = (a - r) ** 2 + z * z, sq = Math.sqrt(q);
    return [r < 1e-9 ? 0 : (z / r) * (-K + (a * a + r * r + z * z) / d * E) / sq, (K + (a * a - r * r - z * z) / d * E) / sq];
  }
  function B(r, z) {
    let br = 0, bz = 0;
    for (const h of [0, -0.006, -0.012]) { const o = espira(0.04, r, z - h), i = espira(0.012, r, z - h); br += o[0] - i[0]; bz += o[1] - i[1]; }
    return Math.hypot(br, bz);
  }
  // Taules a l'eix: força cap amunt per unitat de moment (−d|B|/dz) i curvatura radial de |B|.
  const Z0 = 0.002, DZ = 0.0002, NZ = 400, FZ = [], RZ = [], UB = [];
  for (let i = 0; i <= NZ; i++) { const z = Z0 + i * DZ, e = 1e-5; FZ.push(-(B(0, z + e) - B(0, z - e)) / (2 * e)); RZ.push((B(2e-4, z) - B(0, z)) / 4e-8); UB.push(B(0, z)); }
  const taula = (T, z) => { const x = Math.max(0, Math.min(NZ - 1e-9, (z - Z0) / DZ)), i = Math.floor(x), f = x - i; return T[i] * (1 - f) + T[i + 1] * f; };
  // Cada volandera fa la baldufa més pesant: és la força per unitat de moment que cal per aguantar-la.
  const PES = n => 1640 + 12 * n;
  const GMIN = 15, GMAX = 35, TAU = 40; // finestra de gir (voltes/s) i temps de frenada de l'aire (s)
  // Alçada d'equilibri (a la branca on la força baixa en pujar) o null si pesa massa.
  function equilibri(k) {
    let zb = null;
    for (let i = Math.round((0.025 - Z0) / DZ); i < NZ; i++) if (FZ[i] < FZ[i - 1] && FZ[i - 1] >= k && FZ[i] < k) { zb = Z0 + (i - 1 + (FZ[i - 1] - k) / (FZ[i - 1] - FZ[i])) * DZ; break; }
    return zb;
  }
  if (typeof module !== 'undefined') { module.exports = { PES, equilibri, taula, FZ, RZ, UB }; return; }

  const arrel = document.getElementById('levitron');
  if (!arrel) return;
  const $ = s => arrel.querySelector(s);
  const cv = $('#lv-cv'), cx = cv.getContext('2d'), CW = cv.width, CH = cv.height;
  const gr = $('#lv-gr'), gx = gr.getContext('2d'), GW = gr.width, GH = gr.height;
  const G = 9.81, TAULA = -0.016;
  const E = { fase: 'repos', z: 0.004, x: 0, vz: 0, vx: 0, incl: 0, gir: 0, t: 0, motiu: '', viu: false, ultim: 0 };
  const n = () => +$('#lv-pes').value, gir0 = () => +$('#lv-gir').value;

  function solta() {
    const k = PES(n()), ze = equilibri(k);
    Object.assign(E, { fase: 'flota', z: ze ? ze + 0.0015 : 0.036, x: 0.0004, vz: 0, vx: 0, incl: 0, gir: gir0(), t: 0, motiu: '' });
    if (!E.viu) { E.viu = true; E.ultim = performance.now(); requestAnimationFrame(bucle); }
  }
  function cau(motiu) { if (E.fase !== 'flota') return; E.fase = 'cau'; E.motiu = motiu; }
  function pas(h) {
    const k = PES(n());
    if (E.fase === 'flota') {
      E.t += h; E.gir *= Math.exp(-h / TAU);
      // Amunt i avall: la força magnètica contra el pes. Als costats: la curvatura del camp.
      const az = G * (taula(FZ, E.z) / k - 1) - 0.4 * E.vz, ax = -G * 2 * taula(RZ, E.z) / k * E.x - 0.2 * E.vx;
      E.vz += az * h; E.z += E.vz * h; E.vx += ax * h; E.x += E.vx * h;
      if (E.gir < GMIN || E.gir > GMAX) { E.incl += h * (0.4 + 4 * E.incl); if (E.incl > 1.2) cau(E.t > 1 && gir0() >= GMIN && gir0() <= GMAX ? TX.frena(Math.round(E.t)) : (E.gir > GMAX ? TX.rapid : TX.lent)); }
      if (E.z < 0.012) cau(TX.pesat);
      if (Math.abs(E.x) > 0.03) cau(TX.lleuger);
    } else if (E.fase === 'cau') {
      // Capgirada (o fora del camp), cau: sobre la base si és a sobre, si no a la taula.
      E.vz -= G * h * (Math.abs(E.x) < 0.06 ? 2 : 1); E.z += E.vz * h; E.x += E.vx * h; E.incl = Math.min(Math.PI / 2, E.incl + h * 3);
      const terra = Math.abs(E.x) < 0.06 ? 0 : TAULA;
      if (E.z <= terra) { E.z = terra; E.fase = 'terra'; E.gir = 0; }
    }
  }
  function bucle(ara) {
    if (!E.viu) return;
    const dt = Math.min(0.05, (ara - E.ultim) / 1000); E.ultim = ara;
    for (let i = 0; i < 10; i++) pas(dt / 10);
    if (E.fase === 'terra') E.viu = false;
    pinta();
    if (E.viu) requestAnimationFrame(bucle);
  }

  // ── Dibuix de costat: base, baldufa (disc amb tija i punta), volanderes i el mesurador de gir.
  const S = 5000;
  function dibuixa() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    cx.clearRect(0, 0, CW, CH);
    const X0 = 380, Y0 = CH - 0.022 * S - 10, P = (x, z) => [X0 + S * x, Y0 - S * z];
    // La taula i la base.
    cx.fillStyle = fosc ? '#2c2c2c' : '#ece9e1'; const t = P(-0.08, TAULA); cx.fillRect(0, t[1], CW, CH - t[1]);
    const b0 = P(-0.06, 0), b1 = P(0.06, TAULA);
    cx.fillStyle = fosc ? '#3b3f48' : '#3c4250'; cx.fillRect(b0[0], b0[1], b1[0] - b0[0], b1[1] - b0[1]);
    cx.fillStyle = fosc ? '#b85a5a' : '#c0392b'; cx.fillRect(b0[0], b0[1], b1[0] - b0[0], 6);
    // L'eix, puntejat.
    cx.setLineDash([4, 6]); cx.strokeStyle = fosc ? '#555' : '#c9c5b8'; cx.lineWidth = 1;
    cx.beginPath(); const a1 = P(0, 0), a2 = P(0, 0.075); cx.moveTo(a1[0], a1[1]); cx.lineTo(a2[0], a2[1]); cx.stroke(); cx.setLineDash([]);
    // La zona estable (on podria surar), en verd suau.
    const z1 = P(0, 0.036), z2 = P(0, 0.0395);
    cx.fillStyle = fosc ? 'rgba(80,170,110,.18)' : 'rgba(60,150,90,.12)'; cx.fillRect(X0 - 0.03 * S, z2[1], 0.06 * S, z1[1] - z2[1]);
    cx.fillStyle = fosc ? '#7fc796' : '#2e7d4a'; cx.font = '13px system-ui, sans-serif'; cx.textAlign = 'left'; cx.fillText(TX.fin, X0 + 0.031 * S, (z1[1] + z2[1]) / 2 + 4);
    // La baldufa (en coordenades pròpies, girada per la inclinació). La punta és a z.
    cx.save(); const c = P(E.x, E.z); cx.translate(c[0], c[1]); cx.rotate(E.incl);
    const mm = S / 1000;
    cx.fillStyle = fosc ? '#ccc' : '#555'; cx.beginPath(); cx.moveTo(-1.5 * mm, -4 * mm); cx.lineTo(1.5 * mm, -4 * mm); cx.lineTo(0, 0); cx.closePath(); cx.fill();
    cx.fillStyle = fosc ? '#d9a25a' : '#c98a2e'; cx.fillRect(-16 * mm, -10 * mm, 32 * mm, 6 * mm);
    cx.strokeStyle = fosc ? '#6b4a1e' : '#7a5418'; cx.lineWidth = 1; cx.strokeRect(-16 * mm, -10 * mm, 32 * mm, 6 * mm);
    cx.fillStyle = fosc ? '#aaa' : '#888';
    for (let i = 0; i < n(); i++) cx.fillRect(-7 * mm, (-11.2 - 1.1 * i) * mm, 14 * mm, 0.9 * mm);
    cx.fillStyle = fosc ? '#ccc' : '#555'; cx.fillRect(-1 * mm, -24 * mm, 2 * mm, 14 * mm);
    // Ratlles que es mouen amb el gir (només per veure que gira).
    if (E.gir > 0) { cx.strokeStyle = fosc ? 'rgba(0,0,0,.35)' : 'rgba(255,255,255,.6)'; cx.lineWidth = 2; const fi = (performance.now() / 1000 * E.gir * 0.37) % 1; for (let i = 0; i < 4; i++) { const u = ((i / 4 + fi) % 1) * 2 - 1; cx.beginPath(); cx.moveTo(u * 16 * mm, -10 * mm); cx.lineTo(u * 16 * mm, -4 * mm); cx.stroke(); } }
    cx.restore();
    // Mesurador de gir, a la dreta, amb la finestra en verd.
    const gx0 = CW - 70, gy0 = 40, gh = CH - 120, gmax = 50, Y = v => gy0 + gh - v / gmax * gh;
    cx.fillStyle = fosc ? '#333' : '#eee'; cx.fillRect(gx0, gy0, 18, gh);
    cx.fillStyle = fosc ? 'rgba(80,170,110,.5)' : 'rgba(60,150,90,.35)'; cx.fillRect(gx0, Y(GMAX), 18, Y(GMIN) - Y(GMAX));
    cx.fillStyle = fosc ? '#8fb3ff' : '#2a5bd7'; const yg = Y(Math.min(gmax, E.gir)); cx.fillRect(gx0 - 6, yg - 2, 30, 4);
    cx.fillStyle = fosc ? '#bbb' : '#666'; cx.textAlign = 'right';
    for (const v of [0, GMIN, GMAX, gmax]) cx.fillText(v, gx0 - 8, Y(v) + 4);
    cx.textAlign = 'center'; cx.fillText(TX.voltes, gx0 + 9, gy0 + gh + 20);
  }
  // ── L'energia potencial a l'eix, U(z) = pes·z + μ|B|: la baldufa sura al fons del clot.
  function grafica() {
    const fosc = document.documentElement.dataset.theme === 'dark';
    gx.clearRect(0, 0, GW, GH);
    const k = PES(n()), za = 0.031, zb = 0.046, ml = 46, mr = 10, mt = 10, mb = 26, W = GW - ml - mr, H = GH - mt - mb;
    const U = z => k * z + taula(UB, z);
    let umin = Infinity; for (let z = za; z <= zb; z += 0.0002) umin = Math.min(umin, U(z));
    const rang = 0.5, X = z => ml + (z - za) / (zb - za) * W, Y = u => mt + H - Math.min(1, (u - umin) / rang) * H;
    gx.fillStyle = fosc ? 'rgba(80,170,110,.18)' : 'rgba(60,150,90,.12)'; gx.fillRect(X(0.036), mt, X(0.0395) - X(0.036), H);
    gx.strokeStyle = fosc ? '#555' : '#ccc'; gx.lineWidth = 1; gx.beginPath(); gx.moveTo(ml, mt + H); gx.lineTo(ml + W, mt + H); gx.moveTo(ml, mt); gx.lineTo(ml, mt + H); gx.stroke();
    gx.font = '13px system-ui, sans-serif'; gx.fillStyle = fosc ? '#bbb' : '#666'; gx.textAlign = 'center';
    for (let z = 32; z <= 46; z += 2) gx.fillText(z, X(z / 1000), GH - 8);
    gx.textAlign = 'left'; gx.fillText(TX.u, ml + 8, mt + 14); gx.textAlign = 'right'; gx.fillText(TX.z, ml + W, mt + 14);
    gx.strokeStyle = fosc ? '#8fb3ff' : '#2a5bd7'; gx.lineWidth = 2; gx.beginPath();
    for (let z = za, i = 0; z <= zb; z += 0.0002, i++) { const p = [X(z), Y(U(z))]; i ? gx.lineTo(...p) : gx.moveTo(...p); }
    gx.stroke();
    if (E.fase === 'flota' && E.z >= za && E.z <= zb) { gx.fillStyle = fosc ? '#f0b45a' : '#c57a12'; gx.beginPath(); gx.arc(X(E.z), Y(U(E.z)), 6, 0, 2 * Math.PI); gx.fill(); }
  }
  function pinta() {
    dibuixa(); grafica();
    const f = (x, d) => x.toLocaleString(LOC, { maximumFractionDigits: d, minimumFractionDigits: d });
    const enAire = E.fase === 'flota' || E.fase === 'cau';
    $('#lv-dades').innerHTML = `<div><dt>${TX.alt}</dt><dd>${enAire ? f(Math.max(0, E.z) * 1000, 1) + ' mm' : '—'}</dd></div><div><dt>${TX.gir}</dt><dd>${f(E.gir, 1)} ${TX.voltes}</dd></div><div><dt>${TX.temps}</dt><dd>${f(E.t, 0)} s</dd></div>`;
    const m = $('#lv-msg');
    m.textContent = E.fase === 'flota' && E.t > 1.5 ? TX.flota : E.motiu;
    m.classList.toggle('ok', E.fase === 'flota' && E.t > 1.5); m.classList.toggle('ko', !!E.motiu);
  }
  const etiq = () => { $('#lv-pes-val').textContent = TX.ar(n()); $('#lv-gir-val').textContent = gir0() + ' ' + TX.voltes; };
  arrel.addEventListener('input', ev => { if (ev.target.matches('#lv-pes, #lv-gir')) { etiq(); if (!E.viu) pinta(); } });
  arrel.addEventListener('click', ev => { const b = ev.target.closest('button'); if (b && b.id === 'lv-solta') solta(); });
  etiq(); pinta();
})();
