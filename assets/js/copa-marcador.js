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
      final: "Clasificación final", campions: "¡Campeones!", lloc: "puesto",
      penalitzacio: "penalización", ajust: "ajuste de puntos",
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
      final: "Classificació final", campions: "Campions!", lloc: "lloc",
      penalitzacio: "penalització", ajust: "ajust de punts",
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
      final: "Final standings", campions: "Champions!", lloc: "place",
      penalitzacio: "penalty", ajust: "points adjustment",
      pantalla: "Full screen", senseConnexio: "Offline: retrying…",
      regles: "Each problem starts at 20 points, +1 per minute and +2 per wrong answer until someone solves it. Bonus of +15, +10 and +5 for the first three. Each wrong answer costs 10. The joker doubles points and penalties.",
    },
  }[LANG] || {};

  const ROTACIO = ["classificacio", "problemes", "matriu"];
  const SEGONS = 10;
  const arrel = document.getElementById("marcador");
  const params = new URLSearchParams(location.search);
  const API = "/copa/api/estat" + (params.get("p") ? "?p=" + encodeURIComponent(params.get("p")) : "");
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const nomEquip = (e) => `${t.equip} ${e.equip}` + (e.nom ? ` <small>${esc(e.nom)}</small>` : "");

  // El selector d'idioma conserva la partida (?p=) i la pantalla (?v=).
  const enllacosIdioma = () => document.querySelectorAll(".lang-sw a").forEach((a) => {
    a.href = a.getAttribute("href").split("?")[0] + location.search; });
  enllacosIdioma();

  let E = null, abans = {}, desfase = 0;
  // La pantalla que mana el jurat; ?v= només serveix per provar-ho.
  const forcat = ["rotacio", "tot", ...ROTACIO].includes(params.get("v")) ? params.get("v") : null;
  let mode = forcat || "rotacio";
  let pas = 0;               // quina pantalla de la rotació es veu
  let proximCanvi = Date.now() + SEGONS * 1000;

  const vista = () => (mode === "rotacio" ? ROTACIO[pas % ROTACIO.length] : mode);

  function mmss(ms) {
    const s = Math.floor(Math.max(0, ms) / 1000);
    return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  }

  function seccioClassificacio(c) {
    return `<section class="cm-v cm-v-class">
      <div class="cm-cos">
        <div>
          <h2>${t.classificacio}</h2>
          <ol class="cm-llista">${c.classificacio.map((e) => `
            <li class="${abans[e.equip] !== undefined && abans[e.equip] !== e.punts ? "canvi" : ""}">
              <span class="pos">${e.posicio}</span>
              <span class="qui">${nomEquip(e)}${e.comodi ? ` <span class="cm-com">★ P${e.comodi}</span>` : ""}</span>
              <span class="det">${e.resolts} ✔ · ${e.errors} ✘</span>
              <span class="pts">${e.punts}</span>
            </li>`).join("")}</ol>
        </div>
        <div class="cm-ultims">
          <h2>${t.ultims}</h2>
          <ul>${c.fets.slice(0, 10).map((f) => `<li class="${(f.penalitzacio ? f.punts >= 0 : f.ok) ? "ok" : "ko"}">
            <span><b>${t.equip} ${f.equip}</b> ${f.penalitzacio
              ? (f.punts >= 0 ? t.ajust : t.penalitzacio) + (f.motiu ? ` · ${esc(f.motiu)}` : "")
              : `${f.ok ? t.encerta : t.falla} P${f.problema}`}</span>
            <span class="pts">${f.punts > 0 ? "+" : ""}${f.punts}${f.doble ? " ★" : ""}</span></li>`).join("") || "<li>—</li>"}</ul>
        </div>
      </div>
    </section>`;
  }

  function seccioProblemes(c) {
    const max = Math.max(...c.problemes.map((p) => p.valor), 1);
    return `<section class="cm-v cm-v-prob">
      <h2>${t.problemes}</h2>
      <ul class="cm-barres">${c.problemes.map((p) => `
        <li class="${p.resolt ? "fix" : ""}">
          <span class="nom">P${p.n}</span>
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
      const dins = x.ok ? `✔ ${x.punts > 0 ? "+" : ""}${x.punts}` + (x.errors ? ` <small>✘${x.errors}</small>` : "")
        : x.errors ? `✘${x.errors}` : "";
      return `<td class="${k.join(" ")}">${com ? '<span class="estrella">★</span>' : ""}${dins}</td>`;
    };
    return `<section class="cm-v cm-v-matriu">
      <h2>${t.matriu}</h2>
      <div class="cm-graella"><table>
        <thead><tr><th></th>${c.problemes.map((pr) => `<th>P${pr.n}</th>`).join("")}<th>${t.punts}</th></tr></thead>
        <tbody>${c.classificacio.slice().sort((a, b) => a.equip - b.equip).map((e) => `<tr>
          <th>${nomEquip(e)}</th>${c.problemes.map((pr) => cel(e, pr.n)).join("")}<td class="tot">${e.punts}</td></tr>`).join("")}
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
      <span class="pos">${e.posicio}</span><span class="qui">${nomEquip(e)}${e.posicio === 1 ? ` <span class="cm-trofeu">🏆 ${t.campions}</span>` : ""}</span>
      <span class="det">${e.resolts} ✔ · ${e.errors} ✘</span><span class="pts">${e.punts}</span></li>`));
    return `<section class="cm-v cm-v-final"><h2>${t.final}</h2><ol class="cm-llista cm-final">${files.join("")}</ol></section>`;
  }

  function pinta() {
    const c = E, p = E.partida;
    if (!forcat) mode = c.vista || "rotacio";
    const v = c.revelacio ? "final" : vista();
    const cos = v === "final" ? seccioFinal(c) : v === "tot"
      ? seccioClassificacio(c) + seccioProblemes(c) + seccioMatriu(c)
      : { classificacio: seccioClassificacio, problemes: seccioProblemes, matriu: seccioMatriu }[v](c);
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
      <div class="cm-pantalla">${cos}</div>
      ${c.comodinsAmagats ? `<p class="cm-avis">${t.comodinsAmagats}</p>` : ""}
      <p class="cm-regles">${t.regles}</p>
      <p class="cm-peu"><button type="button" id="cm-pantalla">${t.pantalla}</button> <span id="cm-xarxa"></span></p>`;
    abans = Object.fromEntries(c.classificacio.map((e) => [e.equip, e.punts]));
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
  }

  async function llegeix() {
    try {
      const r = await fetch(API, { cache: "no-store" });
      if (r.status === 404) { E = null; arrel.innerHTML = `<p class="cm-buit">${t.cap}</p>`; return; }
      if (!r.ok) throw new Error(r.status);
      const d = await r.json();
      desfase = Date.parse(d.ara) - Date.now();
      const clau = (x) => JSON.stringify([x.estat, x.classificacio, x.problemes, x.fets, x.comodinsAmagats, x.vista, x.revelacio]);
      if (E && d.vista !== E.vista) { pas = 0; proximCanvi = Date.now() + SEGONS * 1000; }
      const igual = E && clau(E) === clau(d);
      E = d;
      if (!igual) pinta();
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
