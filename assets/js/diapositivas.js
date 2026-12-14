/* diapositivas.js — Vista de presentación de los apuntes (Teoría de la unidad y
 * Apuntes de clase), en es/ca/en según <html lang>.
 *
 * La página sigue siendo la misma: este script corta su <article class="question-block">
 * en diapositivas 16:9 (1280×720) sin tocar el HTML. Cada caja de color (teoría,
 * ejemplo, ejercicio, cuidado) va entera en una diapositiva si cabe; si no cabe, se
 * parte por sus hijos y la parte que sigue repite el título con «(cont.)». Un título
 * suelto (h3.caso, h2) nunca se queda al final de una diapositiva.
 *
 * - Vista en la web: selector «Texto | Diapositivas» bajo la cabecera, flechas,
 *   teclado (← → Inicio Fin), pantalla completa. Las soluciones siguen plegadas:
 *   al abrir una, la diapositiva se reduce para que quepa. Las mini-apps son las de
 *   la página (se mueven a la diapositiva), así que siguen funcionando.
 * - ?diapos=pdf: todas las diapositivas una tras otra, con las soluciones abiertas,
 *   para que scripts/build_diapos.js las imprima en PDF (1280×720 px por página).
 *
 * El <script> lleva data-pdf con la URL del PDF de diapositivas (lo pone
 * scripts/add_diapos.py); sin él no se enseña el botón de descarga.
 */
(function () {
  'use strict';
  var article = document.querySelector('main article.question-block');
  if (!article) return;

  var SCRIPT = document.currentScript;
  var PDF_URL = SCRIPT && SCRIPT.getAttribute('data-pdf');
  var LANG = (document.documentElement.lang || 'es').slice(0, 2);
  var TXTS = {
    es: { texto: 'Texto', diapos: 'Diapositivas', vista: 'Vista de los apuntes', bajar: 'Descargar las diapositivas (PDF)',
          ant: 'Diapositiva anterior', sig: 'Diapositiva siguiente', pc: 'Pantalla completa', cont: 'cont.',
          app: 'Mini-app interactiva: ábrela en la web', de: 'de' },
    ca: { texto: 'Text', diapos: 'Diapositives', vista: 'Vista dels apunts', bajar: 'Descarrega les diapositives (PDF)',
          ant: 'Diapositiva anterior', sig: 'Diapositiva següent', pc: 'Pantalla completa', cont: 'cont.',
          app: 'Mini-app interactiva: obre-la al web', de: 'de' },
    en: { texto: 'Text', diapos: 'Slides', vista: 'Notes view', bajar: 'Download the slides (PDF)',
          ant: 'Previous slide', sig: 'Next slide', pc: 'Full screen', cont: 'cont.',
          app: 'Interactive mini-app: open it on the website', de: 'of' }
  };
  var T = TXTS[LANG] || TXTS.es;

  // El CSS del visor va con el script (misma versión ?v=).
  var cssLlest = Promise.resolve();
  if (SCRIPT && !document.querySelector('link[data-diapos-css]')) {
    var css = document.createElement('link');
    cssLlest = new Promise(function (ok) { css.onload = ok; css.onerror = ok; });
    css.rel = 'stylesheet';
    css.href = SCRIPT.src.replace(/\/js\/diapositivas\.js/, '/css/diapositivas.css');
    css.setAttribute('data-diapos-css', '');
    document.head.appendChild(css);
  }

  var W = 1280, H = 720, ZOOM = 1.32, ZOOM_MIN = 0.5;
  var MODE_PDF = new URLSearchParams(location.search).get('diapos') === 'pdf';
  var header = document.querySelector('main .exam-header');
  var CLAU = 'vista-apunts';

  // ─── Qué es cada bloque ────────────────────────────────────────────────
  var FUERA = 'script,style,noscript,nav,.exam-nav,.pdf-toolbar,.vista-apunts';
  // Encabezados: se pegan al bloque siguiente.
  function esCap(el) {
    return /^H[2-4]$/.test(el.tagName) || el.matches('.caso-met,.exercise-head,.exercise-intro,summary');
  }
  // Lo que no se parte nunca (si no cabe, se reduce).
  function atomico(el) {
    return esCap(el) || el.matches('.mini-app,figure,svg,img,table,.math-block,.katex-display,.final,.ex-final,p,li,summary,pre,.cg-l,.katex') ||
      el.children.length === 0 || ![].some.call(el.children, function (n) { return /^(DIV|P|UL|OL|DETAILS|SECTION|TABLE|FIGURE|H[1-6])$/.test(n.tagName); });
  }
  var CAJA = '.def-box,.prop-box,.proof-box,.tip-box,.warn-box,.example-box,.exercise,.recursos,.prob-card,.fix-note';

  // ─── Medida ────────────────────────────────────────────────────────────
  var mesura = document.createElement('div');
  mesura.className = 'diapos-mesura';
  mesura.setAttribute('aria-hidden', 'true');

  function novaDiapo(kicker) {
    var d = document.createElement('section');
    d.className = 'diapo';
    var cap = document.createElement('div');
    cap.className = 'diapo-cap';
    cap.textContent = kicker || '';
    var cos = document.createElement('div');
    cos.className = 'diapo-cos';
    var z = document.createElement('div');
    z.className = 'diapo-z question-block';
    z.style.zoom = ZOOM;
    cos.appendChild(z);
    var peu = document.createElement('div');
    peu.className = 'diapo-peu';
    d.appendChild(cap); d.appendChild(cos); d.appendChild(peu);
    d._z = z; d._cos = cos; d._n = 0;
    return d;
  }
  function cap(d) { return d._z.getBoundingClientRect().height <= d._cos.getBoundingClientRect().height + 1; }
  function ajusta(d) {
    var z = ZOOM;
    d._z.style.zoom = z;
    while (!cap(d) && z > ZOOM_MIN) { z = Math.max(ZOOM_MIN, z - 0.06); d._z.style.zoom = z; }
    d._cos.classList.toggle('desborda', !cap(d));
  }

  function clon(el, profund) {
    var c;
    if (MODE_PDF && !profund && el.tagName === 'DETAILS') {
      // En el PDF un <details> partido es un <div>: si no, el trozo sin <summary>
      // sale con el «Details» del navegador.
      c = document.createElement('div');
      c.className = (el.className + ' diapo-details').trim();
      c._orig = el;
      return c;
    }
    c = el.cloneNode(profund);
    c._orig = el;
    if (profund) c.querySelectorAll('[id]').forEach(function (n) { n.removeAttribute('id'); });
    c.removeAttribute('id');
    return c;
  }

  // ─── Fulles: trossos que es col·loquen d'un en un ──────────────────────
  // Una fulla és { cami: [ancestres originals], els: [germans originals], seccio }.
  function fulles() {
    var out = [];
    var seccio = '';
    function veus(el) { return !el.matches(FUERA) && !el.hidden && getComputedStyle(el).display !== 'none'; }
    function caben(cami, els) {
      // ¿Caben solos en una diapositiva vacía?
      var d = novaDiapo('');
      mesura.appendChild(d);
      var pare = d._z;
      cami.forEach(function (a) { var w = clon(a, false); pare.appendChild(w); pare = w; });
      els.forEach(function (e) { pare.appendChild(clon(e, true)); });
      var ok = cap(d);
      mesura.removeChild(d);
      return ok;
    }
    function grups(fills) {
      // Encabezados pegados al siguiente; un <p> justo antes de una mini-app, también.
      var gs = [], pend = [];
      fills.forEach(function (el, i) {
        pend.push(el);
        var seg = fills[i + 1];
        // El enunciado de un apartado va con su «Ver la solución».
        var pega = esCap(el) || (seg && seg.matches('.mini-app') && el.tagName === 'P') ||
          (seg && seg.matches('.apart') && !el.matches('.apart'));
        if (!pega || !seg) { gs.push(pend); pend = []; }
      });
      if (pend.length) gs.push(pend);
      return gs;
    }
    function baixa(cami, fills, sec) {
      grups(fills).forEach(function (g) {
        // Un título con una frase corta debajo también viaja con lo que sigue.
        var nomesCap = esCap(g[0]) && g.every(function (e) { return esCap(e) || (e.tagName === 'P' && e.textContent.length < 220); });
        if (caben(cami, g)) { out.push({ cami: cami, els: g, seccio: sec, cap: nomesCap }); return; }
        // Un título o una frase pegados a una pieza que no se parte (una mini-app):
        // juntos, aunque haya que reducirlos.
        if (g.length > 1 && atomico(g[g.length - 1])) { out.push({ cami: cami, els: g, seccio: sec, gran: true }); return; }
        // No cabe: se parte el grupo elemento a elemento.
        g.forEach(function (el, i) {
          // Un envoltorio con un solo hijo (div.apunt-section > .exercise) también se abre.
          var parteix = !atomico(el) && (el.matches(CAJA) || el.matches('div,section,ul,ol,details,article'));
          if (!parteix) { out.push({ cami: cami, els: [el], seccio: sec, cap: esCap(el) }); return; }
          baixa(cami.concat([el]), [].slice.call(el.children).filter(veus), sec);
        });
      });
    }
    [].slice.call(article.children).filter(veus).forEach(function (el) {
      if (el.matches('section,.apunt-section,.seccion-aula')) {
        var h2 = el.querySelector(':scope > h2');
        var sec = h2 ? h2.textContent.trim() : seccio;
        var fills = [].slice.call(el.children).filter(veus);
        out.push({ nova: true });
        baixa([], fills, sec);
      } else if (el.tagName === 'H2') {
        // Un h2 suelto (apuntes sin <section>) también abre diapositiva y da nombre a lo que sigue.
        seccio = el.textContent.trim();
        out.push({ nova: true });
        baixa([], [el], seccio);
      } else {
        baixa([], [el], seccio);
      }
    });
    return out;
  }

  // ─── Muntatge ──────────────────────────────────────────────────────────
  var titol = header ? (header.querySelector('h1') || {}).textContent || '' : document.title;
  titol = titol.trim();

  function portada() {
    var d = novaDiapo('');
    d.classList.add('diapo-portada');
    if (header) {
      var c = clon(header, true);
      c.removeAttribute('style');
      c.querySelectorAll('[style]').forEach(function (n) { n.removeAttribute('style'); });
      d._z.appendChild(c);
    }
    var url = document.createElement('p');
    url.className = 'diapo-url';
    url.textContent = 'alexreyes.es' + location.pathname.replace(/index\.html$/, '');
    d._z.appendChild(url);
    return d;
  }

  function munta() {
    document.body.appendChild(mesura);
    var ds = [portada()];
    var fs = fulles();
    var d = null, iniciats = new Set();
    var cua = []; // títulos recién puestos al final de la diapositiva: viajan con lo que sigue

    function posa(f, diapo, ambCont) {
      // Reconstruye en `diapo` la cadena de envoltorios de la hoja y la añade.
      var pare = diapo._z, creats = [];
      f.cami.forEach(function (a) {
        var ult = pare.lastElementChild;
        if (ult && ult._orig === a) { pare = ult; return; }
        var w = clon(a, false);
        pare.appendChild(w);
        creats.push(w);
        if (ambCont && iniciats.has(a)) {
          var h = [].slice.call(a.children).find(function (n) { return n.matches('h3,h4,.exercise-head,summary'); });
          if (h && f.els.indexOf(h) < 0) {
            var hc = clon(h, true);
            hc.classList.add('diapo-cont');
            hc.setAttribute('data-cont', T.cont);
            w.appendChild(hc);
          }
        }
        pare = w;
      });
      var posats = f.els.map(function (e) { var c = clon(e, true); pare.appendChild(c); return c; });
      return { creats: creats, posats: posats };
    }
    function treu(r) {
      r.posats.forEach(function (n) { n.remove(); });
      r.creats.slice().reverse().forEach(function (n) { n.remove(); });
    }

    fs.forEach(function (f) {
      if (f.nova) { if (d && d._n) d = null; cua = []; return; }
      if (!d) { d = novaDiapo(kick(f.seccio)); mesura.appendChild(d); ds.push(d); cua = []; }
      var r = posa(f, d, true);
      if (!cap(d) && d._n > cua.length) {
        treu(r);
        cua.slice().reverse().forEach(function (c) { treu(c.r); });
        d._n -= cua.length;
        d = novaDiapo(kick(f.seccio)); mesura.appendChild(d); ds.push(d);
        cua.forEach(function (c) { c.r = posa(c.f, d, true); d._n++; });
        r = posa(f, d, true);
      }
      d._n++;
      cua = f.cap ? cua.concat([{ f: f, r: r }]) : [];
      if (!cap(d)) { ajusta(d); d = null; cua = []; }
      f.cami.forEach(function (a) { iniciats.add(a); });
    });
    ds = ds.filter(function (x) { return x._z.children.length; });
    ds.forEach(function (x, i) {
      x.querySelector('.diapo-peu').innerHTML = '<span>alexreyes.es · ' + esc(titol) + '</span><span>' + (i + 1) + ' / ' + ds.length + '</span>';
      // Las mini-apps clonadas: en el PDF son una imagen fija con nota; en la web
      // se cambian por la original al enseñar la diapositiva.
      x.querySelectorAll('.mini-app').forEach(function (m) {
        m.classList.add('diapo-app');
        if (MODE_PDF) {
          var n = document.createElement('p');
          n.className = 'diapo-app-nota';
          n.textContent = T.app;
          m.after(n);
        }
      });
      x.querySelectorAll('details').forEach(function (dt) {
        dt.addEventListener('toggle', function () { ajusta(x); });
      });
    });
    mesura.remove();
    ds.forEach(function (x) { x._z.style.zoom || (x._z.style.zoom = ZOOM); });
    return ds;
  }
  function kick(sec) { return sec && sec !== titol ? titol + ' · ' + sec : titol; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function quanCarregat(fn) {
    var fet = function () { cssLlest.then(function () { (document.fonts ? document.fonts.ready : Promise.resolve()).then(function () { setTimeout(fn, 30); }); }); };
    if (document.readyState === 'complete') fet(); else window.addEventListener('load', fet);
  }

  // ─── PDF ───────────────────────────────────────────────────────────────
  if (MODE_PDF) {
    var preparaPdf = function () {
      article.querySelectorAll('details').forEach(function (dt) {
        dt.open = true;
        // El ▶ que solo dice «Ver la solución» no aporta nada en papel; el que lleva el
        // enunciado del apartado (letra o fórmula) se queda.
        var sm = dt.querySelector(':scope > summary');
        if (sm && !sm.querySelector('.letter') && /^\s*(ver|veure|see|mostra|show)\b/i.test(sm.textContent)) sm.classList.add('diapo-amaga');
      });
      document.documentElement.setAttribute('data-theme', 'light');
      document.documentElement.classList.add('diapos-pdf');
      var pg = document.createElement('style');
      pg.textContent = '@page { size: 1280px 720px; margin: 0; }';
      document.head.appendChild(pg);
      var ds = munta();
      var tira = document.createElement('div');
      tira.className = 'diapos-tira';
      ds.forEach(function (x) { tira.appendChild(x); });
      document.body.appendChild(tira);
      document.documentElement.setAttribute('data-diapos', String(ds.length));
    };
    quanCarregat(preparaPdf);
    return;
  }

  // ─── Vista en la web ───────────────────────────────────────────────────
  var bar = document.createElement('div');
  bar.className = 'vista-apunts';
  bar.innerHTML =
    '<div class="vista-sel" role="group" aria-label="' + esc(T.vista) + '">' +
    '<button type="button" data-v="text" aria-pressed="true">' + esc(T.texto) + '</button>' +
    '<button type="button" data-v="diapos" aria-pressed="false">' + esc(T.diapos) + '</button></div>' +
    (PDF_URL ? '<a class="pdf-download diapos-baixa" href="' + esc(PDF_URL) + '" download>' +
      '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M12 17v4M8 21h8"/></svg> ' +
      esc(T.bajar) + '</a>' : '');
  // Una sola fila: el selector, el PDF de diapositivas y, si la hay, la barra de PDF del texto.
  var tb = document.querySelector('main [data-pdf-toolbar]');
  if (tb) { tb.before(bar); bar.appendChild(tb); } else article.before(bar);

  var visor = null, ds = null, idx = 0, llocs = [];

  function construeix() {
    ds = munta();
    visor = document.createElement('div');
    visor.className = 'diapos-visor';
    visor.tabIndex = 0;
    visor.innerHTML =
      '<div class="diapos-escena"><div class="diapos-marc"></div></div>' +
      '<div class="diapos-ctrl">' +
      '<button type="button" class="d-ant" aria-label="' + esc(T.ant) + '">←</button>' +
      '<span class="d-num" aria-live="polite"></span>' +
      '<button type="button" class="d-sig" aria-label="' + esc(T.sig) + '">→</button>' +
      '<button type="button" class="d-pc" aria-label="' + esc(T.pc) + '" title="' + esc(T.pc) + '">' +
      '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>' +
      '</div>';
    var marc = visor.querySelector('.diapos-marc');
    ds.forEach(function (x) { x.hidden = true; marc.appendChild(x); });
    article.before(visor);
    visor.querySelector('.d-ant').onclick = function () { mostra(idx - 1); };
    visor.querySelector('.d-sig').onclick = function () { mostra(idx + 1); };
    visor.querySelector('.d-pc').onclick = function () {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (visor.requestFullscreen) visor.requestFullscreen();
    };
    visor.addEventListener('keydown', function (e) {
      if (e.target.closest('input,select,textarea')) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { mostra(idx + 1); e.preventDefault(); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { mostra(idx - 1); e.preventDefault(); }
      else if (e.key === 'Home') { mostra(0); e.preventDefault(); }
      else if (e.key === 'End') { mostra(ds.length - 1); e.preventDefault(); }
    });
    var x0 = null;
    visor.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    visor.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 50) mostra(idx + (dx < 0 ? 1 : -1));
    });
    new ResizeObserver(escala).observe(visor.querySelector('.diapos-escena'));
    document.addEventListener('fullscreenchange', escala);
  }
  function escala() {
    var esc = visor.querySelector('.diapos-escena');
    var r = esc.getBoundingClientRect();
    var s = Math.min(r.width / W, (document.fullscreenElement ? r.height : Infinity) / H);
    visor.querySelector('.diapos-marc').style.transform = 'scale(' + s + ')';
    if (!document.fullscreenElement) esc.style.height = (H * s) + 'px'; else esc.style.height = '';
  }
  function retornaApps() {
    llocs.forEach(function (p) { p.lloc.replaceWith(p.app); p.clon.hidden = false; });
    llocs = [];
  }
  function mostra(i) {
    idx = Math.max(0, Math.min(ds.length - 1, i));
    retornaApps();
    ds.forEach(function (x, j) { x.hidden = j !== idx; });
    var x = ds[idx];
    // La mini-app original entra en la diapositiva y deja un hueco en el texto.
    x.querySelectorAll('.diapo-app').forEach(function (c) {
      var app = c._orig;
      if (!app || !app.isConnected) return;
      var lloc = document.createElement('span');
      lloc.hidden = true;
      app.replaceWith(lloc);
      c.hidden = true;
      c.after(app);
      llocs.push({ app: app, lloc: lloc, clon: c });
    });
    ajusta(x);
    visor.querySelector('.d-num').textContent = (idx + 1) + ' ' + T.de + ' ' + ds.length;
    visor.querySelector('.d-ant').disabled = idx === 0;
    visor.querySelector('.d-sig').disabled = idx === ds.length - 1;
    try { history.replaceState(null, '', '#diapo-' + (idx + 1)); } catch (e) {}
  }
  function posa(v) {
    bar.querySelectorAll('[data-v]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.v === v)); });
    try { localStorage.setItem(CLAU, v); } catch (e) {}
    if (v === 'diapos') {
      if (!visor) construeix();
      visor.hidden = false;
      article.hidden = true;
      document.documentElement.classList.add('vista-diapos');
      escala();
      var m = /^#diapo-(\d+)$/.exec(location.hash);
      mostra(m ? +m[1] - 1 : idx);
      visor.focus({ preventScroll: true });
    } else {
      if (visor) { visor.hidden = true; retornaApps(); }
      article.hidden = false;
      document.documentElement.classList.remove('vista-diapos');
      if (/^#diapo-/.test(location.hash)) try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    }
  }
  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-v]');
    if (b) posa(b.dataset.v);
  });

  function inicia() {
    var pref = null;
    try { pref = localStorage.getItem(CLAU); } catch (e) {}
    if (/^#diapo-\d+$/.test(location.hash) || pref === 'diapos') posa('diapos');
  }
  // Se espera a KaTeX y a las mini-apps (todo lo de la página ya cargado).
  quanCarregat(inicia);
})();
