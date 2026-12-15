// Solucions que s'obren a una hora (fitxes de repàs per a una guàrdia, per exemple).
//
// El repositori és públic, així que les solucions NO són aquí ni a l'HTML: les
// serveix /solucions/<clau> (functions/solucions/[clau].js) des de la base D1, i
// només a partir de l'hora d'obertura, que decideix el servidor. Abans, aquesta
// pàgina només ensenya els enunciats i un compte enrere.
//
// A la pàgina: un <div id="sol-estat" data-clau="…"> amb un <p data-sol-missatge>,
// i cada apartat com <div class="apart" data-sol="id"><p>…enunciat…</p></div>.
(function () {
  var caixa = document.getElementById("sol-estat");
  if (!caixa) return;
  var clau = caixa.getAttribute("data-clau");
  var missatge = caixa.querySelector("[data-sol-missatge]");
  var lang = (document.documentElement.lang || "es").slice(0, 2);
  if (["es", "ca", "en"].indexOf(lang) < 0) lang = "es";

  var T = {
    es: { falta: "Las soluciones se abren a las 13:00. Faltan ", ja: "Las soluciones ya están abiertas: pulsa cada apartado para ver cómo se resuelve.", error: "No se han podido cargar las soluciones. Vuelve a cargar la página más tarde.", h: " h ", min: " min" },
    ca: { falta: "Les solucions s'obren a les 13:00. Falten ", ja: "Les solucions ja són obertes: prem cada apartat per veure com es resol.", error: "No s'han pogut carregar les solucions. Torna a carregar la pàgina més tard.", h: " h ", min: " min" },
    en: { falta: "The solutions open at 13:00. Time left: ", ja: "The solutions are open: click each part to see how it is solved.", error: "The solutions could not be loaded. Reload the page later.", h: " h ", min: " min" },
  }[lang];

  var desfas = 0; // hora del servidor menys hora del dispositiu

  function compte(obre) {
    var resta = obre - (Date.now() + desfas);
    if (resta <= 0) { carrega(); return; }
    var m = Math.ceil(resta / 60000);
    var h = Math.floor(m / 60);
    missatge.textContent = T.falta + (h ? h + T.h : "") + (m % 60) + T.min + ".";
    setTimeout(function () { compte(obre); }, Math.min(resta + 1500, 30000));
  }

  function matematiques(el) {
    if (typeof window.renderMathInElement !== "function") {
      window.addEventListener("load", function () { matematiques(el); }, { once: true });
      return;
    }
    window.renderMathInElement(el, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "\\[", right: "\\]", display: true },
        { left: "$", right: "$", display: false },
        { left: "\\(", right: "\\)", display: false },
      ],
      throwOnError: false,
    });
  }

  function obre(solucions) {
    var aparts = document.querySelectorAll("[data-sol]");
    for (var i = 0; i < aparts.length; i++) {
      var a = aparts[i];
      var cos = solucions[a.getAttribute("data-sol")];
      var p = a.querySelector("p");
      if (!cos || !p || a.querySelector("details")) continue;
      var det = document.createElement("details");
      var sum = document.createElement("summary");
      while (p.firstChild) sum.appendChild(p.firstChild);
      var sol = document.createElement("div");
      sol.className = "apart-solution";
      sol.innerHTML = cos;
      det.appendChild(sum);
      det.appendChild(sol);
      a.replaceChild(det, p);
      matematiques(sol);
    }
    missatge.textContent = T.ja;
  }

  function carrega() {
    fetch("/solucions/" + encodeURIComponent(clau) + "?lang=" + lang, { cache: "no-store" })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (d.ara) desfas = d.ara - Date.now();
        if (d.obert && d.solucions) obre(d.solucions);
        else if (d.obre) compte(d.obre);
        else missatge.textContent = T.error;
      })
      .catch(function () { missatge.textContent = T.error; });
  }

  carrega();
})();
