// ─── L'ARXIU de Divulgació (/notas/): l'índex a l'esquerra («Notes» i les
// set seccions de Jocs i curiositats) i el full triat a la dreta. L'HTML el
// fa scripts/build_jocs.py; sense JS l'índex són enllaços normals (les notes,
// a #notas; cada secció, al seu lloc del hub). La tria va a l'adreça (#geo).
(function(){
  const arx = document.getElementById('arx');
  if (!arx) return;
  const nav = document.getElementById('arx-l');
  const entrades = [...nav.querySelectorAll('.arx-i')];
  const fulls = [...arx.querySelectorAll('.dv-pan')];

  function pinta() {
    let h = decodeURIComponent(location.hash.slice(1));
    // L'adreça vella del bloc de jocs: la primera secció.
    if (h === 'juegos') h = entrades[1].dataset.id;
    const e = entrades.find(x => x.dataset.id === h) || entrades[0];
    entrades.forEach(x => x.classList.toggle('on', x === e));
    fulls.forEach(f => { f.hidden = f.dataset.id !== e.dataset.id; });
  }

  nav.addEventListener('click', ev => {
    const a = ev.target.closest('.arx-i');
    if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button) return;
    ev.preventDefault();
    history.replaceState(null, '', '#' + a.dataset.id);
    arx.classList.add('dins');
    pinta();
  });
  arx.addEventListener('click', ev => {
    if (!ev.target.closest('.arx-torna')) return;
    arx.classList.remove('dins');
    history.replaceState(null, '', location.pathname + location.search);
    arx.scrollIntoView({ block: 'start' });
  });
  window.addEventListener('hashchange', () => { arx.classList.add('dins'); pinta(); });
  if (location.hash) arx.classList.add('dins');
  pinta();
})();
