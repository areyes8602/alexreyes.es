// El marcador públic de la Copa Cangur (/copa/, /ca/copa/, /en/copa/).
//
// Llegeix /copa/api/estat cada pocs segons i el pinta, pensat per
// projectar-lo a classe. Els textos surten de l'idioma de <html lang>. No
// rep mai ni les solucions ni les respostes: només punts, encerts i errors.
(function () {
  "use strict";
  const LANG = (document.documentElement.lang || "es").slice(0, 2);
  const T = {
    es: {
      carregant: "Cargando…", cap: "Todavía no hay ninguna partida en marcha.",
      preparada: "A punto de empezar", en_joc: "En juego", acabada: "Final",
      queden: "quedan", acabat: "tiempo acabado", perComencar: "duración",
      classificacio: "Clasificación", equip: "Equipo", punts: "Puntos", resolts: "Resueltos",
      errors: "Errores", valor: "Valor de cada problema", fixat: "fijado",
      ultims: "Últimas respuestas", comodi: "comodín", encerta: "acierta el", falla: "falla el",
      problema: "Problema", llegenda: "★ comodín · ✔ resuelto (puntos) · ✘ respuestas erróneas",
      pantalla: "Pantalla completa", senseConnexio: "Sin conexión: reintentando…",
      regles: "20 puntos por problema al principio, +1 por minuto y +2 por cada error hasta que alguien lo resuelve. Bonificación de +15, +10 y +5 a los tres primeros. Cada error resta 10. El comodín dobla puntos y errores.",
    },
    ca: {
      carregant: "Carregant…", cap: "Encara no hi ha cap partida en marxa.",
      preparada: "A punt de començar", en_joc: "En joc", acabada: "Final",
      queden: "queden", acabat: "temps acabat", perComencar: "durada",
      classificacio: "Classificació", equip: "Equip", punts: "Punts", resolts: "Resolts",
      errors: "Errors", valor: "Valor de cada problema", fixat: "fixat",
      ultims: "Últimes respostes", comodi: "comodí", encerta: "encerta el", falla: "falla el",
      problema: "Problema", llegenda: "★ comodí · ✔ resolt (punts) · ✘ respostes errònies",
      pantalla: "Pantalla completa", senseConnexio: "Sense connexió: es torna a provar…",
      regles: "Cada problema val 20 punts a l'inici, +1 per minut i +2 per cada error fins que algú el resol. Bonificació de +15, +10 i +5 als tres primers. Cada error resta 10. El comodí dobla punts i errors.",
    },
    en: {
      carregant: "Loading…", cap: "No game is running yet.",
      preparada: "About to start", en_joc: "Live", acabada: "Final",
      queden: "left", acabat: "time's up", perComencar: "duration",
      classificacio: "Standings", equip: "Team", punts: "Points", resolts: "Solved",
      errors: "Wrong", valor: "Current value of each problem", fixat: "fixed",
      ultims: "Latest answers", comodi: "joker", encerta: "solves", falla: "misses",
      problema: "Problem", llegenda: "★ joker · ✔ solved (points) · ✘ wrong answers",
      pantalla: "Full screen", senseConnexio: "Offline: retrying…",
      regles: "Each problem starts at 20 points, +1 per minute and +2 per wrong answer until someone solves it. Bonus of +15, +10 and +5 for the first three. Each wrong answer costs 10. The joker doubles points and penalties.",
    },
  }[LANG] || null;
  const t = T || {};

  const arrel = document.getElementById("marcador");
  const params = new URLSearchParams(location.search);
  const API = "/copa/api/estat" + (params.get("p") ? "?p=" + encodeURIComponent(params.get("p")) : "");
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const nomEquip = (e) => `${t.equip} ${e.equip}` + (e.nom ? ` <small>${esc(e.nom)}</small>` : "");

  // El selector d'idioma conserva la partida (?p=).
  document.querySelectorAll(".lang-sw a").forEach((a) => { a.href = a.getAttribute("href") + location.search; });

  let E = null, desfase = 0, abans = {};

  function mmss(ms) {
    const s = Math.floor(Math.max(0, ms) / 1000);
    return String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  }

  function pinta() {
    const c = E, p = E.partida;
    const cel = (e, n) => {
      const x = e.cel[n], com = e.comodi === n;
      const k = ["cel"];
      if (x.ok) k.push("ok"); else if (x.errors) k.push("ko");
      if (com) k.push("com");
      const dins = x.ok ? `✔ ${x.punts > 0 ? "+" : ""}${x.punts}` + (x.errors ? ` <small>✘${x.errors}</small>` : "")
        : x.errors ? `✘${x.errors}` : "";
      return `<td class="${k.join(" ")}">${com ? '<span class="estrella">★</span>' : ""}${dins}</td>`;
    };
    arrel.innerHTML = `
      <header class="cm-cap">
        <div>
          <p class="cm-etiqueta">Copa Cangur</p>
          <h1>${esc(p.nom)}</h1>
          <span class="cm-xip cm-${c.estat}">${t[c.estat]}</span>
        </div>
        <div class="cm-temps"><div id="cm-rellotge" class="cm-rellotge">--:--</div><div id="cm-sub" class="cm-sub"></div></div>
      </header>
      <div class="cm-cos">
        <section class="cm-class">
          <h2>${t.classificacio}</h2>
          <ol class="cm-llista">${c.classificacio.map((e) => `
            <li class="${abans[e.equip] !== undefined && abans[e.equip] !== e.punts ? "canvi" : ""}">
              <span class="pos">${e.posicio}</span>
              <span class="qui">${nomEquip(e)}</span>
              <span class="det">${e.resolts} ✔ · ${e.errors} ✘</span>
              <span class="pts">${e.punts}</span>
            </li>`).join("")}</ol>
        </section>
        <section class="cm-ultims">
          <h2>${t.ultims}</h2>
          <ul>${c.fets.map((f) => `<li class="${f.ok ? "ok" : "ko"}">
            <b>${t.equip} ${f.equip}</b> ${f.ok ? t.encerta : t.falla} P${f.problema}
            <span>${f.punts > 0 ? "+" : ""}${f.punts}${f.doble ? " ★" : ""}</span></li>`).join("") || "<li>—</li>"}</ul>
        </section>
      </div>
      <section class="cm-graella">
        <table>
          <thead><tr><th></th>${c.problemes.map((pr) => `<th>P${pr.n}</th>`).join("")}<th>${t.punts}</th></tr></thead>
          <tbody>${c.classificacio.slice().sort((a, b) => a.equip - b.equip).map((e) => `<tr>
            <th>${t.equip} ${e.equip}</th>${c.problemes.map((pr) => cel(e, pr.n)).join("")}<td class="tot">${e.punts}</td></tr>`).join("")}
          </tbody>
          <tfoot><tr><th>${t.valor}</th>${c.problemes.map((pr) =>
            `<td class="${pr.resolt ? "fix" : ""}" title="${pr.resolt ? t.fixat : ""}">${pr.valor}${pr.resolt ? " 🔒" : ""}</td>`).join("")}<td></td></tr></tfoot>
        </table>
        <p class="cm-llegenda">${t.llegenda}</p>
        <p class="cm-regles">${t.regles}</p>
      </section>
      <p class="cm-peu"><button type="button" id="cm-pantalla">${t.pantalla}</button> <span id="cm-xarxa"></span></p>`;
    abans = Object.fromEntries(c.classificacio.map((e) => [e.equip, e.punts]));
    document.getElementById("cm-pantalla").onclick = () => {
      if (document.fullscreenElement) document.exitFullscreen();
      else document.documentElement.requestFullscreen && document.documentElement.requestFullscreen();
    };
    rellotge();
  }

  function rellotge() {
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
      if (r.status === 404) { arrel.innerHTML = `<p class="cm-buit">${t.cap}</p>`; return; }
      if (!r.ok) throw new Error(r.status);
      const d = await r.json();
      desfase = Date.parse(d.ara) - Date.now();
      const igual = E && JSON.stringify(E.classificacio) === JSON.stringify(d.classificacio) &&
        E.estat === d.estat && JSON.stringify(E.problemes) === JSON.stringify(d.problemes);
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
