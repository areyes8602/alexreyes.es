// El marcador públic de la Copa Cangur (/copa/, /ca/copa/, /en/copa/).
//
// Llegeix /copa/api/estat cada pocs segons i el pinta, pensat per
// projectar-lo a classe. Com el GameViewer del BrainStorm, va canviant sol
// cada 10 segons entre tres pantalles (l'Àlex, 14/12/2026): la classificació,
// el valor de cada problema i la matriu d'encerts i errors de tots els equips.
// La pantalla la tria l'Àlex des de la taula del jurat (rotació, una de fixa o
// totes alhora), i també la revelació final, de pitjor a millor. Els textos surten
// de l'idioma de <html lang>. No rep mai ni les solucions ni les respostes.
(function () {
  "use strict";
  const LANG = (document.documentElement.lang || "es").slice(0, 2);
  const t = {
    es: {
      carregant: "Cargando…", cap: "Todavía no hay ninguna partida en marcha.",
      preparada: "A punto de empezar", en_joc: "En juego", acabada: "Final",
      queden: "quedan", acabat: "tiempo acabado", perComencar: "duración",
      classificacio: "Clasificación", problemes: "Valor de los problemas", matriu: "Equipos y problemas",
      rotacio: "Rotación", tot: "Todo",
      equip: "Equipo", punts: "Puntos", ultims: "Últimas respuestas",
      encerta: "acierta el", falla: "falla el", resolt: "resuelto", resolts: "resueltos",
      perResoldre: "sin resolver", bonus: "de bonificación para el siguiente",
      comodinsAmagats: "Los comodines se verán cuando acaben los 15 minutos para entregarlos.",
      llegenda: "★ comodín · ✔ resuelto (puntos) · ✘ respuestas erróneas",
      final: "Clasificación final", campions: "¡Campeones!", lloc: "puesto", categoria: "Cat.",
      ocult: "Marcador oculto desde el minuto {m}: lo que pase a partir de ahora se verá al final.",
      penalitzacio: "penalización", ajust: "ajuste de puntos",
      evolucio: "Evolución de los puntos", avis5: "¡Quedan 5 minutos!", avisFi: "¡Tiempo!", minut: "minuto", superbonus: "superbonificación",
      pantalla: "Pantalla completa", senseConnexio: "Sin conexión: reintentando…",
      regles: "Cada problema vale 20 puntos al principio, +1 por minuto y +2 por cada error hasta que alguien lo resuelve. Bonificación de +15, +10 y +5 a los tres primeros. Cada error resta 10. El comodín dobla puntos y errores.",
    },
    ca: {
      carregant: "Carregant…", cap: "Encara no hi ha cap partida en marxa.",
      preparada: "A punt de començar", en_joc: "En joc", acabada: "Final",
      queden: "queden", acabat: "temps acabat", perComencar: "durada",
      classificacio: "Classificació", problemes: "Valor dels problemes", matriu: "Equips i problemes",
      rotacio: "Rotació", tot: "Tot",
      equip: "Equip", punts: "Punts", ultims: "Últimes respostes",
      encerta: "encerta el", falla: "falla el", resolt: "resolt", resolts: "resolts",
      perResoldre: "per resoldre", bonus: "de bonificació per al següent",
      comodinsAmagats: "Els comodins es veuran quan s'acabin els 15 minuts per lliurar-los.",
      llegenda: "★ comodí · ✔ resolt (punts) · ✘ respostes errònies",
      final: "Classificació final", campions: "Campions!", lloc: "lloc", categoria: "Cat.",
      ocult: "Marcador ocult des del minut {m}: el que passi a partir d'ara es veurà al final.",
      penalitzacio: "penalització", ajust: "ajust de punts",
      evolucio: "Evolució dels punts", avis5: "Queden 5 minuts!", avisFi: "Temps!", minut: "minut", superbonus: "superbonificació",
      pantalla: "Pantalla completa", senseConnexio: "Sense connexió: es torna a provar…",
      regles: "Cada problema val 20 punts a l'inici, +1 per minut i +2 per cada error fins que algú el resol. Bonificació de +15, +10 i +5 als tres primers. Cada error resta 10. El comodí dobla punts i errors.",
    },
    en: {
      carregant: "Loading…", cap: "No game is running yet.",
      preparada: "About to start", en_joc: "Live", acabada: "Final",
      queden: "left", acabat: "time's up", perComencar: "duration",
      classificacio: "Standings", problemes: "Problem values", matriu: "Teams and problems",
      rotacio: "Rotate", tot: "All",
      equip: "Team", punts: "Points", ultims: "Latest answers",
      encerta: "solves", falla: "misses", resolt: "solved", resolts: "solved",
      perResoldre: "unsolved", bonus: "bonus for the next team",
      comodinsAmagats: "Jokers will be shown once the 15 minutes to hand them in are over.",
      llegenda: "★ joker · ✔ solved (points) · ✘ wrong answers",
      final: "Final standings", campions: "Champions!", lloc: "place", categoria: "Cat.",
      ocult: "Scoreboard hidden since minute {m}: what happens from now on will be shown at the end.",
      penalitzacio: "penalty", ajust: "points adjustment",
      evolucio: "Points over time", avis5: "5 minutes left!", avisFi: "Time's up!", minut: "minute", superbonus: "super bonus",
      pantalla: "Full screen", senseConnexio: "Offline: retrying…",
      regles: "Each problem starts at 20 points, +1 per minute and +2 per wrong answer until someone solves it. Bonus of +15, +10 and +5 for the first three. Each wrong answer costs 10. The joker doubles points and penalties.",
    },
  }[LANG] || {};

  const ROTACIO = ["classificacio", "problemes", "matriu"];

  // Les regles en paraules, a partir de les de la partida.
  function textRegles(r) {
    if (!r) return t.regles;
    const b = (l) => l.map((x) => "+" + x).join(", ");
    const propis = (r) => (r.valorsInicials || []).some((x) => x !== null && x !== undefined);
    const L = {
      es: () => `Cada problema vale ${r.valorInicial} puntos al principio${propis(r) ? " (o el suyo propio)" : ""}${r.perMinut ? `, +${r.perMinut} por minuto${r.aturaMinut ? ` (hasta el minuto ${r.aturaMinut})` : ""}` : ""}${r.perError ? ` y +${r.perError} por cada error` : ""} hasta que alguien lo resuelve. ` +
        `${r.bonificacions.length ? `Bonificación de ${b(r.bonificacions)} a los primeros que lo resuelven. ` : ""}Cada error resta ${r.penalitzacio}.` +
        `${r.comodi ? " El comodín dobla puntos y errores." : ""}${r.superbonificacions.length ? ` Superbonificación de ${b(r.superbonificacions)} a los primeros equipos que lo resuelven todo.` : ""}`,
      ca: () => `Cada problema val ${r.valorInicial} punts a l'inici${propis(r) ? " (o el seu propi)" : ""}${r.perMinut ? `, +${r.perMinut} per minut${r.aturaMinut ? ` (fins al minut ${r.aturaMinut})` : ""}` : ""}${r.perError ? ` i +${r.perError} per cada error` : ""} fins que algú el resol. ` +
        `${r.bonificacions.length ? `Bonificació de ${b(r.bonificacions)} als primers que el resolen. ` : ""}Cada error resta ${r.penalitzacio}.` +
        `${r.comodi ? " El comodí dobla punts i errors." : ""}${r.superbonificacions.length ? ` Superbonificació de ${b(r.superbonificacions)} als primers equips que ho resolen tot.` : ""}`,
      en: () => `Each problem starts at ${r.valorInicial} points${propis(r) ? " (or its own value)" : ""}${r.perMinut ? `, +${r.perMinut} per minute${r.aturaMinut ? ` (until minute ${r.aturaMinut})` : ""}` : ""}${r.perError ? ` and +${r.perError} per wrong answer` : ""} until someone solves it. ` +
        `${r.bonificacions.length ? `Bonus of ${b(r.bonificacions)} for the first teams to solve it. ` : ""}Each wrong answer costs ${r.penalitzacio}.` +
        `${r.comodi ? " The joker doubles points and penalties." : ""}${r.superbonificacions.length ? ` Super bonus of ${b(r.superbonificacions)} for the first teams to solve everything.` : ""}`,
    };
    return (L[LANG] || L.es)();
  }

  // L'evolució dels punts: una línia esglaonada per equip. Els colors són
  // els vuit de la paleta categòrica validada (per número d'equip, mai per
  // posició); a partir del novè, gris. Cada línia porta el número al final.
  const COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"];
  const COLORS_FOSC = ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#0aac23", "#9887ef", "#eb6263"];
  const colorEquip = (n) => {
    const fosc = document.documentElement.getAttribute("data-theme") === "dark";
    return n <= 8 ? (fosc ? COLORS_FOSC : COLORS)[n - 1] : (fosc ? "#6b6b6b" : "#a3a3a3");
  };

  function seccioEvolucio(c) {
    const W = 1000, H = 420, M = { e: 56, d: 110, s: 16, i: 38 };
    const equips = c.classificacio.slice().sort((a, b) => a.equip - b.equip);
    const inici = c.inici ? Date.parse(c.inici) : null;
    const ara = inici === null ? 0 : Math.max(0, (Math.min(Date.now() + desfase, Date.parse(c.fi)) - inici) / 60000);
    const xmax = Math.max(c.partida.durada, ara, 1);
    const tots = equips.flatMap((e) => e.historia.map((h) => h[1]));
    let ymin = Math.min(...tots), ymax = Math.max(...tots);
    if (ymax - ymin < 20) { ymax += 10; ymin -= 10; }
    const pas = Math.pow(10, Math.floor(Math.log10((ymax - ymin) / 4)));
    const tick = [1, 2, 5, 10].map((k) => k * pas).find((k) => (ymax - ymin) / k <= 6) || pas * 10;
    ymin = Math.floor(ymin / tick) * tick; ymax = Math.ceil(ymax / tick) * tick;
    const X = (m) => M.e + (W - M.e - M.d) * (m / xmax);
    const Y = (v) => M.s + (H - M.s - M.i) * (1 - (v - ymin) / (ymax - ymin));
    const linies = equips.map((e) => {
      const pts = e.historia.concat([[ara, e.punts]]);
      let d = `M${X(pts[0][0]).toFixed(1)},${Y(pts[0][1]).toFixed(1)}`;
      for (let i = 1; i < pts.length; i++) d += `H${X(pts[i][0]).toFixed(1)}V${Y(pts[i][1]).toFixed(1)}`;
      return { e, d, y: Y(e.punts) };
    });
    // Que les etiquetes del final no es trepitgin.
    const etiq = linies.map((l) => ({ ...l, ly: l.y })).sort((a, b) => a.ly - b.ly);
    for (let i = 1; i < etiq.length; i++) if (etiq[i].ly - etiq[i - 1].ly < 22) etiq[i].ly = etiq[i - 1].ly + 22;
    const grid = [];
    for (let v = ymin; v <= ymax; v += tick) grid.push(`<line x1="${M.e}" x2="${W - M.d}" y1="${Y(v)}" y2="${Y(v)}" class="g"/><text x="${M.e - 8}" y="${Y(v) + 6}" class="ax" text-anchor="end">${v}</text>`);
    const tx = [];
    const tpas = xmax > 60 ? 15 : xmax > 30 ? 10 : 5;
    for (let m = 0; m <= xmax; m += tpas) tx.push(`<text x="${X(m)}" y="${H - 10}" class="ax" text-anchor="middle">${m}′</text>`);
    return `<section class="cm-v cm-v-evol">
      <h2>${t.evolucio}</h2>
      <div class="cm-llegenda-ev">${equips.map((e) => `<span><i style="background:${colorEquip(e.equip)}"></i>${t.equip} ${e.equip}</span>`).join("")}</div>
      <div class="cm-evol" data-xmax="${xmax}">
        <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${t.evolucio}">
          ${grid.join("")}${tx.join("")}
          ${linies.map((l) => `<path d="${l.d}" fill="none" stroke="${colorEquip(l.e.equip)}" stroke-width="2.5" stroke-linejoin="round"/>`).join("")}
          ${etiq.map((l) => `<text x="${W - M.d + 8}" y="${l.ly + 7}" class="et">${l.e.equip} · ${l.e.punts}</text>`).join("")}
          <line class="creu" x1="0" x2="0" y1="${M.s}" y2="${H - M.i}" style="display:none"/>
          <rect class="zona" x="${M.e}" y="${M.s}" width="${W - M.e - M.d}" height="${H - M.s - M.i}" fill="transparent"/>
        </svg>
        <div class="cm-tip" hidden></div>
      </div>
      <table class="cm-taula-ev"><caption>${t.evolucio}</caption><thead><tr><th>${t.equip}</th><th>${t.punts}</th></tr></thead>
        <tbody>${equips.map((e) => `<tr><td>${e.equip}</td><td>${e.punts}</td></tr>`).join("")}</tbody></table>
    </section>`;
  }

  // El cursor sobre la gràfica: una línia vertical i els punts de cada equip
  // en aquell minut.
  function connectaEvolucio(c) {
    const caixa = arrel.querySelector(".cm-evol");
    if (!caixa) return;
    const svg = caixa.querySelector("svg"), zona = svg.querySelector(".zona"), creu = svg.querySelector(".creu");
    const tip = caixa.querySelector(".cm-tip");
    const xmax = +caixa.dataset.xmax;
    const W = 1000, e0 = 56, e1 = W - 110;
    const puntsA = (e, m) => { let v = e.historia[0][1]; for (const h of e.historia) { if (h[0] <= m) v = h[1]; else break; } return v; };
    zona.addEventListener("pointermove", (ev) => {
      // Coordenades de l'SVG amb la seva matriu: el dibuix pot quedar centrat
      // dins la caixa quan omple la pantalla.
      const pt = svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY;
      const x = pt.matrixTransform(svg.getScreenCTM().inverse()).x;
      const m = Math.max(0, Math.min(xmax, ((x - e0) / (e1 - e0)) * xmax));
      creu.setAttribute("x1", x); creu.setAttribute("x2", x); creu.style.display = "";
      const files = c.classificacio.slice().sort((a, b) => a.equip - b.equip)
        .map((e) => ({ e, v: puntsA(e, m) })).sort((a, b) => b.v - a.v);
      tip.innerHTML = `<b>${t.minut} ${Math.floor(m)}</b>` + files.map(({ e, v }) =>
        `<div><i style="background:${colorEquip(e.equip)}"></i>${t.equip} ${e.equip}<span>${v}</span></div>`).join("");
      tip.hidden = false;
      const px = ev.clientX - caixa.getBoundingClientRect().left;
      tip.style.left = (px > caixa.clientWidth / 2 ? px - tip.offsetWidth - 14 : px + 14) + "px";
    });
    zona.addEventListener("pointerleave", () => { tip.hidden = true; creu.style.display = "none"; });
  }
  const SEGONS = 10;
  const arrel = document.getElementById("marcador");
  const params = new URLSearchParams(location.search);
  const API = "/copa/api/estat" + (params.get("p") ? "?p=" + encodeURIComponent(params.get("p")) : "");
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  // Cada categoria té el seu color, perquè es vegi d'una ullada de quina és cada equip.
  const xipCat = (nom) => {
    const i = E && E.categories ? E.categories.findIndex((k) => k.nom === nom) : -1;
    return `<span class="cm-cat k${Math.max(i, 0) % 8}">${esc(nom)}</span>`;
  };
  const nomEquip = (e, senseCat) => `${t.equip} ${e.equip}` + (e.nom ? ` <small>${esc(e.nom)}</small>` : "") +
    (e.categoria && !senseCat ? ` ${xipCat(e.categoria)}` : "");
  // El nom del problema, si en té (si no, «P1», «P2»…).
  const nomP = (n) => esc(((E && E.partida.nomsProblemes) || [])[n - 1] || "P" + n);
  const ambNoms = () => ((E && E.partida.nomsProblemes) || []).some(Boolean);
  // La capçalera d'una columna de problema: amb nom, en vertical.
  const capP = (n) => ambNoms() ? `<th class="vert" title="${nomP(n)}"><span>${nomP(n)}</span></th>` : `<th>P${n}</th>`;

  // El selector d'idioma conserva la partida (?p=) i la pantalla (?v=).
  const enllacosIdioma = () => document.querySelectorAll(".lang-sw a").forEach((a) => {
    a.href = a.getAttribute("href").split("?")[0] + location.search; });
  enllacosIdioma();

  let E = null, abans = {}, desfase = 0, darrerPintat = 0;
  const c_rev = (d) => !!d.revelacio;
  // La pantalla que mana el jurat; ?v= només serveix per provar-ho.
  const forcat = ["rotacio", "tot", "evolucio", ...ROTACIO].includes(params.get("v")) ? params.get("v") : null;
  let mode = forcat || "rotacio";
  let pas = 0;               // quina pantalla de la rotació es veu
  let proximCanvi = Date.now() + SEGONS * 1000;

  const vista = () => (mode === "rotacio" ? ROTACIO[pas % ROTACIO.length] : mode);

  function mmss(ms) {
    const s = Math.floor(Math.max(0, ms) / 1000);
    return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  }

  function seccioClassificacio(c) {
    // Barra horitzontal amb els punts de cada equip; els tres primers llocs
    // (amb els empats) van d'or, plata i bronze.
    const maxPts = Math.max(...c.classificacio.map((e) => e.punts), 1);
    const medalla = (pos) => ["", "or", "plata", "bronze"][pos] || "";
    return `<section class="cm-v cm-v-class">
      <div class="cm-cos">
        <div>
          <h2>${t.classificacio}</h2>
          <ol class="cm-llista" style="--n:${c.classificacio.length}">${c.classificacio.map((e) => `
            <li class="${abans[e.equip] !== undefined && abans[e.equip] !== e.punts ? "canvi" : ""} ${medalla(e.posicio)}">
              <span class="pos">${e.posicio}</span>
              <span class="qui">${nomEquip(e)}${e.comodi ? ` <span class="cm-com">★ ${nomP(e.comodi)}</span>` : ""}</span>
              <span class="barra" aria-hidden="true"><span style="width:${(100 * Math.max(e.punts, 0) / maxPts).toFixed(1)}%"></span></span>
              <span class="det">${e.resolts} ✔ · ${e.errors} ✘</span>
              <span class="pts">${e.punts}</span>
            </li>`).join("")}</ol>
        </div>
        <div class="cm-ultims">
          <h2>${t.ultims}</h2>
          <ul>${c.fets.slice(0, 10).map((f) => `<li class="${(f.penalitzacio ? f.punts >= 0 : f.ok) ? "ok" : "ko"}">
            <span><b>${t.equip} ${f.equip}</b> ${f.penalitzacio
              ? (f.punts >= 0 ? t.ajust : t.penalitzacio) + (f.motiu ? ` · ${esc(f.motiu)}` : "")
              : `${f.ok ? t.encerta : t.falla} ${nomP(f.problema)}`}</span>
            <span class="pts">${f.punts > 0 ? "+" : ""}${f.punts}${f.doble ? " ★" : ""}</span></li>`).join("") || "<li>—</li>"}</ul>
        </div>
      </div>
    </section>`;
  }

  function seccioProblemes(c) {
    // Amb categories: una fila per categoria i una columna per problema, cada
    // casella amb el valor que té ara (es congela quan algú de la categoria l'encerta).
    if (c.categories) {
      const maxC = Math.max(...c.categories.flatMap((k) => k.problemes.map((p) => p.valor)), 1);
      return `<section class="cm-v cm-v-prob">
      <h2>${t.problemes}</h2>
      <div class="cm-graella cm-prob-cats" style="--n:${c.categories.length + 1}"><table>
        <thead><tr><th></th>${c.problemes.map((p) => capP(p.n)).join("")}</tr></thead>
        <tbody>${c.categories.map((k) => `<tr><th>${xipCat(k.nom)}</th>${k.problemes.map((p) =>
          `<td class="cel ${p.resolt ? "fix" : "obert"}" style="--f:${(p.valor / maxC).toFixed(2)}" title="${p.resolt ? "🔒" : ""}">${p.valor}</td>`).join("")}</tr>`).join("")}</tbody>
      </table></div>
    </section>`;
    }
    const max = Math.max(...c.problemes.map((p) => p.valor), 1);
    return `<section class="cm-v cm-v-prob">
      <h2>${t.problemes}</h2>
      <ul class="cm-barres${ambNoms() ? " amb-noms" : ""}" style="--n:${c.problemes.length}">${c.problemes.map((p) => `
        <li class="${p.resolt ? "fix" : ""}">
          <span class="nom">${nomP(p.n)}</span>
          <span class="barra"><span style="width:${(100 * p.valor / max).toFixed(1)}%"></span></span>
          <span class="val">${p.valor}${p.resolt ? " 🔒" : ""}</span>
          <span class="info">${p.resolt
            ? `${p.resolts} ${p.resolts === 1 ? t.resolt : t.resolts}${p.bonus ? ` · <b>+${p.bonus}</b> ${t.bonus}` : ""}`
            : `${t.perResoldre}${p.bonus ? ` · <b>+${p.bonus}</b> ${t.bonus}` : ""}${p.errors ? ` · ${p.errors} ✘` : ""}`}</span>
        </li>`).join("")}</ul>
    </section>`;
  }

  function seccioMatriu(c) {
    const cel = (e, n) => {
      const x = e.cel[n], com = e.comodi === n;
      const k = ["cel"];
      if (x.ok) k.push("ok"); else if (x.errors) k.push("ko");
      if (com) k.push("com");
      // Els punts, grans; els errors, petits a sota: així hi caben sempre.
      const dins = x.ok ? `<b>${x.punts > 0 ? "+" : ""}${x.punts}</b>` + (x.errors ? `<small>✘${x.errors}</small>` : "")
        : x.errors ? `<b>✘${x.errors}</b>` : "";
      return `<td class="${k.join(" ")}">${com ? '<span class="estrella">★</span>' : ""}${dins}</td>`;
    };
    return `<section class="cm-v cm-v-matriu">
      <h2>${t.matriu}</h2>
      <div class="cm-graella cm-matriu${c.categories ? " amb-cat" : ""}${ambNoms() ? " amb-noms" : ""}" style="--n:${c.classificacio.length + 1};--p:${c.problemes.length}"><table>
        <colgroup><col class="c-eq">${c.categories ? '<col class="c-cat">' : ""}<col class="c-pts">${c.problemes.map(() => "<col>").join("")}</colgroup>
        <thead><tr><th class="eq">${t.equip}</th>${c.categories ? `<th>${t.categoria}</th>` : ""}<th>${t.punts}</th>${c.problemes.map((pr) => capP(pr.n)).join("")}</tr></thead>
        <tbody>${c.classificacio.slice().sort((a, b) => (a.categoria || "").localeCompare(b.categoria || "") || a.equip - b.equip).map((e) => `<tr>
          <th class="eq">${nomEquip(e, true)}</th>${c.categories ? `<td class="cat">${xipCat(e.categoria)}</td>` : ""}<td class="tot">${e.punts}</td>${c.problemes.map((pr) => cel(e, pr.n)).join("")}</tr>`).join("")}
        </tbody>
      </table></div>
      <p class="cm-llegenda">${t.llegenda}</p>
    </section>`;
  }

  function seccioFinal(c) {
    const r = c.revelacio;
    const amagats = r.total - r.revelats;
    const files = [];
    for (let i = 0; i < amagats; i++) files.push(`<li class="amagat"><span class="pos">?</span><span class="qui">· · ·</span><span class="pts">?</span></li>`);
    r.equips.forEach((e, i) => files.push(`<li class="${i === 0 ? "nou" : ""} ${e.posicio === 1 ? "campio" : ""}">
      <span class="pos">${e.posicio}</span><span class="qui"><span class="nom-eq">${nomEquip(e)}</span>${e.posicio === 1 ? `<span class="cm-trofeu">🏆 ${t.campions}</span>` : ""}</span>
      <span class="det">${e.resolts} ✔ · ${e.errors} ✘</span><span class="pts">${e.punts}</span></li>`));
    return `<section class="cm-v cm-v-final"><h2>${t.final}</h2><ol class="cm-llista cm-final" style="--n:${Math.max(files.length, 5)}">${files.join("")}</ol></section>`;
  }

  function pinta() {
    const c = E, p = E.partida;
    if (!forcat) mode = c.vista || "rotacio";
    const v = c.revelacio ? "final" : vista();
    const cos = v === "final" ? seccioFinal(c) : v === "tot"
      ? seccioClassificacio(c) + seccioProblemes(c) + seccioMatriu(c) + seccioEvolucio(c)
      : { classificacio: seccioClassificacio, problemes: seccioProblemes, matriu: seccioMatriu, evolucio: seccioEvolucio }[v](c);
    arrel.innerHTML = `
      <header class="cm-cap">
        <div>
          <p class="cm-etiqueta">Copa Cangur</p>
          <h1>${esc(p.nom)}</h1>
          <span class="cm-xip cm-${c.estat}">${t[c.estat]}</span>
        </div>
        <div class="cm-temps"><div id="cm-rellotge" class="cm-rellotge">--:--</div><div id="cm-sub" class="cm-sub"></div></div>
      </header>
      ${mode === "rotacio" && v !== "final" ? `<nav class="cm-modes"><span class="cm-punts">${ROTACIO.map((_, i) =>
        `<i class="${i === pas % ROTACIO.length ? "on" : ""}"></i>`).join("")}</span></nav>` : ""}
      ${c.ocult && !c.revelacio ? `<p class="cm-ocult">🤫 ${t.ocult.replace("{m}", c.ocult.minut)}</p>` : ""}
      <div class="cm-pantalla${v === "tot" ? "" : " cm-omple"}">${cos}</div>
      ${c.comodinsAmagats ? `<p class="cm-avis">${t.comodinsAmagats}</p>` : ""}
      <p class="cm-regles">${textRegles(c.regles)}</p>
      <p class="cm-peu"><button type="button" id="cm-pantalla">${t.pantalla}</button> <span id="cm-xarxa"></span></p>`;
    abans = Object.fromEntries(c.classificacio.map((e) => [e.equip, e.punts]));
    if (v === "evolucio" || v === "tot") connectaEvolucio(c);
    document.getElementById("cm-pantalla").onclick = () => {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen();
    };
    rellotge();
  }

  function rellotge() {
    if (E && mode === "rotacio" && !E.revelacio && Date.now() >= proximCanvi) {
      pas++; proximCanvi = Date.now() + SEGONS * 1000; pinta(); return;
    }
    const el = document.getElementById("cm-rellotge");
    if (!el || !E) return;
    const sub = document.getElementById("cm-sub");
    if (E.estat === "preparada") { el.textContent = mmss(E.partida.durada * 60000); sub.textContent = t.perComencar; return; }
    const queda = Date.parse(E.fi) - (Date.now() + desfase);
    el.textContent = mmss(queda);
    sub.textContent = queda > 0 ? t.queden : t.acabat;
    el.classList.toggle("poc", queda > 0 && queda < 5 * 60000);
    // Els avisos: quan queden 5 minuts i quan s'acaba el temps (només si
    // s'ha vist passar aquí, no en obrir una partida ja acabada).
    const id = E.partida.id;
    if (E.estat !== "preparada" && !E.revelacio) {
      if (darrerQueda !== null && darrerId === id) {
        if (darrerQueda > 5 * 60000 && queda <= 5 * 60000 && queda > 0) avisa(t.avis5, false);
        if (darrerQueda > 0 && queda <= 0) avisa(t.avisFi, true);
      }
      darrerQueda = queda; darrerId = id;
    }
  }

  let darrerQueda = null, darrerId = null, audio = null;
  // El so necessita que algú hagi tocat la pàgina abans (el navegador ho
  // exigeix): n'hi ha prou amb el botó de pantalla completa o un clic.
  document.addEventListener("pointerdown", () => {
    try { audio = audio || new (window.AudioContext || window.webkitAudioContext)(); audio.resume(); } catch (e) { /* sense so */ }
  });
  function xiulet(llarg) {
    if (!audio) return;
    const ara = audio.currentTime;
    for (let i = 0; i < (llarg ? 3 : 2); i++) {
      const o = audio.createOscillator(), g = audio.createGain();
      o.frequency.value = llarg ? 660 : 880; o.connect(g); g.connect(audio.destination);
      const t0 = ara + i * 0.45;
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(0.4, t0 + 0.02);
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + (llarg ? 0.4 : 0.25));
      o.start(t0); o.stop(t0 + 0.45);
    }
  }
  function avisa(text, fi) {
    let b = document.getElementById("cm-avis-gran");
    if (!b) { b = document.createElement("div"); b.id = "cm-avis-gran"; b.setAttribute("role", "alert"); document.body.appendChild(b); }
    b.textContent = text; b.className = fi ? "fi" : "";
    b.hidden = false; clearTimeout(b._t);
    b._t = setTimeout(() => { b.hidden = true; }, fi ? 10000 : 7000);
    xiulet(fi);
  }

  // Si es publica una versió nova del marcador, la pantalla del projector es
  // recarga sola (cada 2 minuts mira quina versió del codi demana la pàgina).
  const versio = ((document.currentScript && document.currentScript.src) || "").split("v=")[1] || "";
  if (versio) setInterval(async () => {
    try {
      const r = await fetch(location.pathname, { cache: "no-store" });
      const m = (await r.text()).match(/copa-marcador\.js\?v=(\w+)/);
      if (m && m[1] !== versio && !(E && E.revelacio)) location.reload();
    } catch (e) { /* sense xarxa: ja ho tornarà a provar */ }
  }, 120000);

  async function llegeix() {
    try {
      const r = await fetch(API, { cache: "no-store" });
      if (r.status === 404) { E = null; arrel.innerHTML = `<p class="cm-buit">${t.cap}</p>`; return; }
      if (!r.ok) throw new Error(r.status);
      const d = await r.json();
      desfase = Date.parse(d.ara) - Date.now();
      const clau = (x) => JSON.stringify([x.estat, x.classificacio, x.problemes, x.fets, x.comodinsAmagats, x.vista, x.revelacio, x.categories, x.ocult, x.partida.nomsProblemes]);
      if (E && d.vista !== E.vista) { pas = 0; proximCanvi = Date.now() + SEGONS * 1000; }
      const igual = E && clau(E) === clau(d);
      E = d;
      // La gràfica d'evolució s'allarga amb el temps encara que no passi res.
      const evol = !c_rev(d) && (mode === "evolucio" || mode === "tot");
      if (!igual || (evol && Date.now() - darrerPintat > 15000)) { pinta(); darrerPintat = Date.now(); }
      const x = document.getElementById("cm-xarxa"); if (x) x.textContent = "";
    } catch (e) {
      const x = document.getElementById("cm-xarxa"); if (x) x.textContent = t.senseConnexio;
    }
  }

  arrel.innerHTML = `<p class="cm-buit">${t.carregant}</p>`;
  llegeix();
  setInterval(llegeix, 3000);
  setInterval(rellotge, 500);
})();
