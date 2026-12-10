/* lang-persist.js
   ─────────────────
   Persistencia + redirect automático según el idioma preferido del usuario.

   Comportamiento:
   1. Si el usuario aún no tiene preferencia guardada, se inicializa con el
      lang del documento actual (heurística: la página que está viendo).
   2. Cuando el usuario clica un enlace del lang switcher, se guarda la nueva
      preferencia.
   3. Al cargar cualquier página, si el lang del documento NO coincide con la
      preferencia, se intenta redirigir a la versión equivalente.

   Importante: el redirect se basa en COMPARAR `<html lang>` con la preferencia,
   no en adivinar por el path. Esto permite que algunas páginas raíz (/aula/...)
   tengan contenido catalán (lang="ca") y NO sean redirigidas si pref=ca.

   Solo se redirige a una versión que EXISTE: la lista sale de
   <html data-versions="es=/… ca=/ca/… en=/en/…">, que escribe
   scripts/add_hreflang.py con lo que hay en disco (10/12/2026). Antes se
   adivinaba la ruta y, si la página no estaba traducida, se acababa en un 404.
   Sin esa lista (página en un solo idioma), no se redirige.

   4. En /ca/ y /en/, los enlaces a la raíz que tienen versión traducida se
      cambian por ella (assets/data/i18n-rutes.json, del mismo script). Así los
      hubs y los índices, que construyen enlaces a la raíz, no sacan del idioma.
*/
(function(){
  'use strict';
  var KEY = 'pref_lang';
  var SUPPORTED = ['es','ca','en'];

  function getStored(){
    try { return localStorage.getItem(KEY); } catch(_){ return null; }
  }
  function setStored(v){
    try { localStorage.setItem(KEY, v); } catch(_){}
  }
  function getPrefix(path){
    var m = path.match(/^\/(ca|en)(\/.*)?$/);
    return m ? m[1] : 'es';
  }
  function cleanPath(path){
    var m = path.match(/^\/(ca|en)(\/.*)?$/);
    return m ? (m[2] || '/') : path;
  }

  // 1) Inicializar preferencia con el lang del documento si no había
  var docLang = (document.documentElement.lang || '').toLowerCase();
  var stored = getStored();
  if (!stored || SUPPORTED.indexOf(stored) < 0) {
    if (SUPPORTED.indexOf(docLang) >= 0) {
      setStored(docLang);
      stored = docLang;
    }
  }

  // 2) Guardar nueva preferencia cuando se clica el switcher
  document.addEventListener('click', function(e){
    var t = e.target;
    if (!t || typeof t.closest !== 'function') return;
    var a = t.closest('.lang-sw a');
    if (!a) return;
    var lang = (a.textContent || '').trim().toLowerCase();
    if (SUPPORTED.indexOf(lang) >= 0) setStored(lang);
  });

  // 4) Enlaces a la raíz dentro de /ca/ y /en/ → su versión traducida.
  localitzaEnllacos(getPrefix(location.pathname));

  // 3) Si el lang del documento ya coincide con la pref, no redirigir.
  //    Esto cubre el caso de páginas /aula/... raíz que tienen contenido
  //    catalán (lang="ca") y donde pref=ca: el usuario ya ve lo que quiere.
  if (!stored || SUPPORTED.indexOf(stored) < 0) return;
  if (docLang === stored) return;

  // El lang del documento NO coincide con pref → redirigir solo si esa
  // versión existe (data-versions). Si no existe, se queda aquí.
  var versions = {};
  (document.documentElement.getAttribute('data-versions') || '').split(/\s+/).forEach(function(v){
    var i = v.indexOf('=');
    if (i > 0) versions[v.slice(0, i)] = v.slice(i + 1);
  });
  var newPath = versions[stored];
  if (!newPath) return;
  var path = location.pathname;
  var norm = function(p){ return p.replace(/\/index\.html$/, '/'); };
  if (norm(newPath) === norm(path)) return;

  location.replace(newPath + location.search + location.hash);

  function localitzaEnllacos(tree){
    if (tree !== 'ca' && tree !== 'en') return;
    var rutes = null;
    var norm = function(p){ return p.replace(/\/index\.html$/, '/'); };
    function canvia(a){
      var h = a.getAttribute('href');
      if (!h || h.charAt(0) !== '/' || h.charAt(1) === '/' || a.closest('.lang-sw')) return;
      if (/^\/(ca|en)(\/|$)/.test(h)) return;
      var m = h.match(/^([^?#]*)(.*)$/);
      if (rutes[norm(m[1])]) a.setAttribute('href', '/' + tree + m[1] + m[2]);
    }
    function tot(arrel){
      var as = (arrel || document).querySelectorAll ? (arrel || document).querySelectorAll('a[href^="/"]') : [];
      for (var i = 0; i < as.length; i++) canvia(as[i]);
      if (arrel && arrel.tagName === 'A') canvia(arrel);
    }
    fetch('/assets/data/i18n-rutes.json').then(function(r){ return r.ok ? r.json() : null; }).then(function(d){
      if (!d || !d[tree]) return;
      rutes = {};
      d[tree].forEach(function(p){ rutes[p] = 1; });
      var arrenca = function(){
        tot();
        // Hubs e índices pintan enlaces después de cargar: también esos.
        new MutationObserver(function(ms){
          ms.forEach(function(m){
            for (var i = 0; i < m.addedNodes.length; i++){
              var n = m.addedNodes[i];
              if (n.nodeType === 1) tot(n);
            }
          });
        }).observe(document.body, { childList: true, subtree: true });
      };
      if (document.body) arrenca(); else document.addEventListener('DOMContentLoaded', arrenca);
    }).catch(function(){});
    // Red de seguridad: enlaces cuyo href cambia el JS sin añadir nodos.
    document.addEventListener('click', function(e){
      if (!rutes || !e.target || typeof e.target.closest !== 'function') return;
      var a = e.target.closest('a[href^="/"]');
      if (a) canvia(a);
    }, true);
  }
})();

/* ── Accesibilidad: skip-link + foco en <main> ──────────────────────────────
   Inyecta "saltar al contenido" como primer elemento del body y asegura que
   <main> sea enfocable. Progresivo: si no hay JS, el resto del sitio funciona.
   (Este script se carga en <head>, por eso esperamos a DOMContentLoaded.) */
document.addEventListener('DOMContentLoaded', function(){
  var main = document.querySelector('main');
  if (main){
    if (!main.id) main.id = 'main';
    if (!main.hasAttribute('tabindex')) main.setAttribute('tabindex', '-1');
  }
  if (document.querySelector('.skip-link')) return;
  var lang = (document.documentElement.getAttribute('lang') || 'es').slice(0,2).toLowerCase();
  var label = lang === 'ca' ? 'Salta al contingut'
            : lang === 'en' ? 'Skip to main content'
            : 'Saltar al contenido';
  var sk = document.createElement('a');
  sk.className = 'skip-link';
  sk.href = '#' + ((main && main.id) || 'main');
  sk.textContent = label;
  document.body.insertBefore(sk, document.body.firstChild);
});
