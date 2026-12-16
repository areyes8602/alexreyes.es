// ─── LA MATÈRIA: EL RESUM D'AVUI, EL CALENDARI I LA INFORMACIÓ ──────────────
// Les peces de la pàgina d'una matèria que no són unitats, a la manera de la
// pàgina de l'alumnat d'Aunova (l'Àlex, 04/12/2026): «Inici» (la unitat d'ara,
// el proper examen, els deures, l'última classe i el que ve), «Calendari»
// (exàmens, entregues, deures i les classes amb els seus apunts) i
// «Informació». /docencia/ en fa servir el resum.
//
// Tot surt del flux de GoodNotes, no d'Aunova (l'Àlex, 04/12/2026):
// assets/data/docencia-agenda.json, que escriu scripts/build_agenda.py amb
// les classes de data/manuscrits.json i els deures, exàmens i entregues de
// data/agenda.json.
//
// Ús:  Materia.carrega(() => repinta())   i després
//      Materia.index(triat, cfg) · Materia.pinta(id, cfg) · Materia.resum(cfg)
// cfg: { codi, units:[{num, title, desc}], ara:'03', unitHref:(num)=>'#u03', calHref, cap }
(function () {
  const TXT = {
    ca: {
      g: 'La matèria', inici: 'Inici', inici_s: 'El que toca ara', cal: 'Calendari', cal_s: 'Exàmens, entregues, deures i classes',
      info: 'Informació', info_s: 'Llibre, avaluació i com funciona',
      u_tria: 'Tria la unitat', u_ant: 'Unitat anterior', u_seg: 'Unitat següent',
      unitat_de: 'Unitat @ de @', ara: 'ara', despres: 'Després: @', obre_unitat: 'Obre la unitat',
      proper_ex: 'Proper examen', cap_ex: 'Cap examen anunciat', deures: 'Deures', deures_per: 'Per al @', prop_classe: 'Per a la propera classe', cap_deures: 'Cap deure pendent',
      ultima: 'Última classe', cap_classe: 'Encara no hi ha cap classe amb apunts', apunts: 'Apunts', manuscrit: 'Manuscrit',
      prox: 'Pròximament', res_prox: 'Res anunciat per als propers dies.', veure_cal: 'Calendari',
      examen: 'Examen', entrega: 'Entrega', classe: 'Classe',
      avui: 'avui', dema: 'demà', en_dies: "d'aquí a @ dies", mes_ant: 'Mes anterior', mes_seg: 'Mes següent',
      aquest_mes: 'Aquest mes', res_mes: 'Res apuntat aquest mes.',
      ara_som: 'Ara som a la unitat @ de @', apunts_ultima: "Apunts de l'última classe", deures_prop: 'Deures per a la propera classe',
      deures_dia: 'Deures per al @', posats: 'Posats el @', ultimes: 'Últimes classes', totes: 'Totes',
      cap_ex_ara: 'Cap examen anunciat de moment.', mat_u: 'Material de la unitat', mat_te: "Teoria de la unitat", mat_ap: "Apunts de classe", mat_ms: "Manuscrits de classe", mat_dte: "l'essencial, igual cada curs", mat_dap: "les classes d'aquest curs, en net", mat_dms: "les mateixes classes, tal com les escric", mat_ll: "Llista d'exercicis", mat_dll: "els exercicis de la unitat, per practicar", mat_no: "encara no n'hi ha", cg_mat: 'Material', cg_repas: 'Copes de repàs a classe', cg_obre: 'Obre-la', mat_tot: 'Tota la unitat', apunts_aquella: "Apunts d'aquella classe", cerca_ph: 'Cerca apunts i exàmens',
    },
    es: {
      g: 'La materia', inici: 'Inicio', inici_s: 'Lo que toca ahora', cal: 'Calendario', cal_s: 'Exámenes, entregas, deberes y clases',
      info: 'Información', info_s: 'Libro, evaluación y cómo funciona',
      u_tria: 'Elige la unidad', u_ant: 'Unidad anterior', u_seg: 'Unidad siguiente',
      unitat_de: 'Unidad @ de @', ara: 'ahora', despres: 'Después: @', obre_unitat: 'Abrir la unidad',
      proper_ex: 'Próximo examen', cap_ex: 'Ningún examen anunciado', deures: 'Deberes', deures_per: 'Para el @', prop_classe: 'Para la próxima clase', cap_deures: 'Ningún deber pendiente',
      ultima: 'Última clase', cap_classe: 'Todavía no hay ninguna clase con apuntes', apunts: 'Apuntes', manuscrit: 'Manuscrito',
      prox: 'Próximamente', res_prox: 'Nada anunciado para los próximos días.', veure_cal: 'Calendario',
      examen: 'Examen', entrega: 'Entrega', classe: 'Clase',
      avui: 'hoy', dema: 'mañana', en_dies: 'dentro de @ días', mes_ant: 'Mes anterior', mes_seg: 'Mes siguiente',
      aquest_mes: 'Este mes', res_mes: 'Nada apuntado este mes.',
      ara_som: 'Ahora estamos en la unidad @ de @', apunts_ultima: 'Apuntes de la última clase', deures_prop: 'Deberes para la próxima clase',
      deures_dia: 'Deberes para el @', posats: 'Puestos el @', ultimes: 'Últimas clases', totes: 'Todas',
      cap_ex_ara: 'Ningún examen anunciado por ahora.', mat_u: 'Material de la unidad', mat_te: "Teoría de la unidad", mat_ap: "Apuntes de clase", mat_ms: "Manuscritos de clase", mat_dte: "lo esencial, igual cada curso", mat_dap: "las clases de este curso, a limpio", mat_dms: "las mismas clases, tal como las escribo", mat_ll: 'Lista de ejercicios', mat_dll: 'los ejercicios de la unidad, para practicar', mat_no: 'todavía no hay', cg_mat: 'Material', cg_repas: 'Copas de repaso en clase', cg_obre: 'Ábrela', mat_tot: 'Toda la unidad', apunts_aquella: 'Apuntes de esa clase', cerca_ph: 'Buscar apuntes y exámenes',
    },
    en: {
      g: 'The subject', inici: 'Home', inici_s: "What's on now", cal: 'Calendar', cal_s: 'Exams, deadlines, homework and classes',
      info: 'Information', info_s: 'Book, assessment and how it works',
      u_tria: 'Choose the unit', u_ant: 'Previous unit', u_seg: 'Next unit',
      unitat_de: 'Unit @ of @', ara: 'now', despres: 'Next: @', obre_unitat: 'Open the unit',
      proper_ex: 'Next exam', cap_ex: 'No exam announced', deures: 'Homework', deures_per: 'For @', prop_classe: 'For the next class', cap_deures: 'No homework due',
      ultima: 'Last class', cap_classe: 'No class with notes yet', apunts: 'Notes', manuscrit: 'Handwritten',
      prox: 'Coming up', res_prox: 'Nothing announced for the coming days.', veure_cal: 'Calendar',
      examen: 'Exam', entrega: 'Deadline', classe: 'Class',
      avui: 'today', dema: 'tomorrow', en_dies: 'in @ days', mes_ant: 'Previous month', mes_seg: 'Next month',
      aquest_mes: 'This month', res_mes: 'Nothing on this month.',
      ara_som: "We're on unit @ of @", apunts_ultima: 'Notes from the last class', deures_prop: 'Homework for the next class',
      deures_dia: 'Homework for @', posats: 'Set on @', ultimes: 'Recent classes', totes: 'All',
      cap_ex_ara: 'No exam announced yet.', mat_u: 'Unit material', mat_te: "Unit theory", mat_ap: "Class notes", mat_ms: "Handwritten class notes", mat_dte: "the essentials, the same every year", mat_dap: "this year's classes, written up", mat_dms: "the same classes, as I wrote them", mat_ll: 'Exercise list', mat_dll: "the unit's exercises, for practice", mat_no: 'not available yet', cg_mat: 'Material', cg_repas: 'Review cups in class', cg_obre: 'Open', mat_tot: 'Whole unit', apunts_aquella: 'Notes from that class', cerca_ph: 'Search notes and exams',
    },
  };
  const LOC = { ca: 'ca-ES', es: 'es-ES', en: 'en-GB' };
  let LANG = (document.documentElement.lang || 'ca').slice(0, 2);
  if (!TXT[LANG]) LANG = 'ca';
  const T = (k, ...a) => { let s = TXT[LANG][k] ?? k; a.forEach(x => { s = s.replace('@', x); }); return s; };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const ymd = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const AVUI = ymd(new Date());
  const dt = s => new Date(s + 'T12:00:00');
  const dies = (a, b) => Math.round((dt(b) - dt(a)) / 864e5);
  const fmt = (s, o) => s ? dt(s).toLocaleDateString(LOC[LANG], o || { weekday: 'short', day: 'numeric', month: 'short' }) : '';
  const LLARG = { weekday: 'long', day: 'numeric', month: 'long' };
  const falta = s => { const n = dies(AVUI, s); return n === 0 ? T('avui') : n === 1 ? T('dema') : T('en_dies', n); };
  const tl = t => (t && typeof t === 'object') ? (t[LANG] || t.ca || t.es || t.en || '') : (t || '');

  // ─── Les dades ─────────────────────────────────────────────────────────────
  let AG = null, OK = false;
  const cues = [];
  function carrega(fet) {
    if (OK) { fet && fet(); return; }
    if (fet) cues.push(fet);
    if (AG) return;
    AG = fetch('/assets/data/docencia-agenda.json', { cache: 'no-cache' })
      .then(r => r.ok ? r.json() : {}).catch(() => ({}))
      .then(d => { AG = d || {}; OK = true; cues.splice(0).forEach(f => f()); });
  }
  const ag = codi => (OK && AG[codi]) || {};

  // La unitat d'ara: la de l'última classe; si no, la que diu la pàgina.
  function unitatAra(cfg) {
    const us = cfg.units || [], ses = ag(cfg.codi).sessions || [];
    const ult = ses.length ? ses[ses.length - 1] : null;
    return (ult && us.find(u => u.num === ult.unitat)) || us.find(u => u.num === cfg.ara) || null;
  }

  // ─── El que hi ha al calendari: classes, exàmens, entregues i deures ───────
  // Uns deures sense dia són per a la classe següent: pendents mentre no hi ha
  // hagut cap classe després del dia que es van posar.
  function esdeveniments(codi) {
    const a = ag(codi), l = [];
    const ses = a.sessions || [];
    const darrera = ses.length ? ses[ses.length - 1].data : '';
    ses.forEach(x => l.push({ data: x.data, mena: 'classe', t: tl(x.titol) || T('classe'), ses: x }));
    (a.examens || []).forEach(x => x.data && l.push({ data: x.data, mena: 'examen', t: tl(x.titol) || T('examen'), s: tl(x.temari) }));
    (a.entregues || []).forEach(x => x.data && l.push({ data: x.data, mena: 'entrega', t: tl(x.titol) || T('entrega') }));
    (a.deures || []).forEach(x => {
      if (x.per) l.push({ data: x.per, mena: 'deures', t: tl(x.text) || T('deures') });
      else if (x.posat) l.push({ data: x.posat, mena: 'deures', t: tl(x.text) || T('deures'), prop: true, pendent: x.posat >= darrera });
    });
    return l.sort((a, b) => a.data < b.data ? -1 : a.data > b.data ? 1 : 0);
  }
  const pendent = e => e.prop ? e.pendent : e.data >= AVUI;
  const pill = m => `<span class="mt-pill mt-${m}">${esc(T(m))}</span>`;
  function enllacos(x) {
    const a = [];
    if (x.apunts) a.push(`<a href="${esc(x.apunts)}">${esc(T('apunts'))}</a>`);
    if (x.pdf) a.push(`<a href="${esc(x.pdf)}" target="_blank" rel="noopener">${esc(T('manuscrit'))}</a>`);
    return a.length ? `<span class="mt-links">${a.join('')}</span>` : '';
  }
  function fila(e) {
    const sub = e.ses ? enllacos(e.ses) : (e.s ? `<span class="mt-fs">${esc(e.s)}</span>` : '');
    const quan = e.mena === 'classe' ? '' : e.prop ? (e.pendent ? `<span class="mt-falta">${esc(T('prop_classe'))}</span>` : '')
      : e.data >= AVUI ? `<span class="mt-falta${dies(AVUI, e.data) <= 2 ? ' urgent' : ''}">${esc(falta(e.data))}</span>` : '';
    return `<li class="mt-f${pendent(e) || e.mena === 'classe' ? '' : ' passat'}"><span class="mt-d">${esc(fmt(e.data))}</span>`
      + `<span class="mt-c"><span class="mt-t">${esc(e.t)}</span>${sub}</span><span class="mt-x">${quan}${pill(e.mena)}</span></li>`;
  }

  // ─── «Inici» i el resum de /docencia/ ──────────────────────────────────────
  // Redisseny del 10/12/2026 (l'Àlex: «algo le falla»): sense la graella de tres
  // caselles. A dalt, on som (la unitat d'ara, amb una barra de progrés sobre el
  // total d'unitats del curs) i, al costat, els deures que toquen; a sota, dues
  // llistes: el que ve i les últimes classes. Si no hi ha cap examen, una línia
  // grisa, no una casella buida.
  const ICO_DEURES = '<svg class="mt-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>';
  // Els deures pendents: el primer va a la caixa i la resta, a «Pròximament».
  function deuresPendents(cfg) { return esdeveniments(cfg.codi).filter(e => e.mena === 'deures' && pendent(e)); }
  // La sessió del dia que es van posar uns deures, per enllaçar-ne els apunts.
  const sessioDe = (cfg, data) => (ag(cfg.codi).sessions || []).filter(x => x.data === data).pop();
  // El mapa del curs (l'Àlex, 10/12/2026: la barra «es bonita pero poco útil»):
  // cada tram és la seva unitat, amb el número a sota, el nom i els exàmens en
  // passar-hi per sobre, i un clic hi porta. Un punt damunt del tram marca un
  // examen d'aquella unitat (ple si encara ha de venir). Les unitats que encara
  // no tenen pàgina surten sense enllaç; entre trimestres hi ha més aire.
  function progres(cfg, u) {
    const us = cfg.units || [];
    // El total del curs: el diu la pàgina (cfg.total) o cada unitat de /docencia/ («de»).
    const total = Math.max(+cfg.total || +((us[0] || {}).de) || 0, us.length);
    const ix = us.indexOf(u);
    const pos = Math.max(1, Math.min(total, ix >= 0 ? ix + 1 : (+u.num || 1)));
    const exs = (ag(cfg.codi).examens || []).filter(x => x.data);
    let h = '', trim = null;
    for (let i = 1; i <= total; i++) {
      const un = us[i - 1];
      const num = un ? String(un.num) : String(i).padStart(2, '0');
      // L'examen diu la unitat pel número («03») o, a l'IB, per l'id («u13-variables-aleatorias»).
      const ex = un ? exs.filter(x => { const k = String(x.unitat || ''); return k && (k === num || k === un.id || String(un.ruta || '').endsWith('#' + k)); }) : [];
      const exVe = ex.some(x => x.data >= AVUI);
      const nouTrim = un && un.trimestre && trim !== null && un.trimestre !== trim;
      if (un && un.trimestre) trim = un.trimestre;
      const cls = [i < pos ? 'fet' : i === pos ? 'ara' : '', nouTrim ? 'nou-trim' : '', un ? '' : 'sense'].filter(Boolean).join(' ');
      const tip = [`${num} · ${un ? tl(un.title) : T('unitat_de', i, total)}`]
        .concat(ex.map(x => `${T('examen')} ${fmt(x.data, { day: 'numeric', month: 'short' })}`)).join(' · ');
      const dins = `<span class="mt-tram"></span>${ex.length ? `<span class="mt-pex${exVe ? ' ve' : ''}"></span>` : ''}<span class="mt-pn">${esc(num)}</span>`;
      const href = un && cfg.unitHref ? cfg.unitHref(un.num) : '';
      h += href
        ? `<a class="${cls}" href="${esc(href)}" data-tip="${esc(tip)}" aria-label="${esc(tip)}"${i === pos ? ' aria-current="step"' : ''}>${dins}</a>`
        : `<span class="${cls}" data-tip="${esc(tip)}">${dins}</span>`;
    }
    // El text («unitat 3 de 10») diu el número de la unitat; el mapa, la posició.
    return { total, pos: Math.max(1, +u.num || pos), barra: `<div class="mt-progres" role="navigation" style="--n:${total}" aria-label="${esc(T('u_tria'))}">${h}</div>` };
  }
  function blocAra(cfg, ambBotons) {
    const u = unitatAra(cfg); if (!u) return '';
    const p = progres(cfg, u), desc = tl(u.desc);
    const ses = ag(cfg.codi).sessions || [], ult = ses.length ? ses[ses.length - 1] : null;
    const bots = ambBotons && cfg.unitHref
      ? `<p class="mt-bots"><a class="btn btn-primary" href="${esc(cfg.unitHref(u.num))}">${esc(T('obre_unitat'))}</a>`
        + (ult && ult.apunts ? `<a class="btn btn-secondary" href="${esc(ult.apunts)}">${esc(T('apunts_ultima'))}</a>` : '') + '</p>'
      : '';
    return `<div class="mt-ara"><span class="mt-k">${esc(T('ara_som', p.pos, p.total))}</span>`
      + `<h3 class="mt-ut">${esc(tl(u.title))}</h3>${desc ? `<p class="mt-um">${esc(desc)}</p>` : ''}${p.barra}${bots}</div>`;
  }
  // El material de la unitat d'ara, a un toc (l'Àlex, 10/12/2026: la pàgina és
  // per als alumnes). Quatre targetes, sempre les mateixes i en el mateix ordre
  // a totes les matèries (l'Àlex, 16/12/2026: «cada curs té les cards
  // diferents»): la teoria de la unitat (fixa), els apunts de classe d'aquest
  // curs, els manuscrits d'aquestes classes i la llista d'exercicis. La que encara
  // no hi és surt en gris, sense enllaç. Van a tota l'amplada, sota la unitat i
  // els deures, perquè la caixa de deures no les faci saltar de línia.
  function materialAra(cfg) {
    const u = unitatAra(cfg); if (!u) return '';
    estilMaterial();
    const tipus = [[u.teoria, 'teoria', 'mat_te', 'te'], [u.apunts, 'apunts', 'mat_ap', 'ap'],
      [u.manuscrits, 'manuscrit', 'mat_ms', 'ms'], [u.fitxes, 'fitxa', 'mat_ll', 'll']];
    const cards = tipus.map(([h, i, k, c]) => {
      const dins = `${ic(i)}<span class="mt-m-t"><b>${esc(T(k))}</b><small>${esc(h ? T(k.replace('mat_', 'mat_d')) : T('mat_no'))}</small></span>`;
      return h ? `<a class="mt-m mt-m-${c}" href="${esc(h)}">${dins}</a>` : `<span class="mt-m mt-m-${c} mt-m-off" aria-disabled="true">${dins}</span>`;
    });
    return `<div class="mt-mat4w"><div class="mt-mat mt-mat-cap"><span class="mt-mat-k">${esc(T('mat_u'))}</span></div><div class="mt-mat4">${cards.join('')}</div></div>`;
  }
  // Copa & Prova Cangur (l'Àlex, 16/12/2026): el resum de /docencia/ i la pàgina
  // de la matèria ensenyen el mateix, amb les mateixes targetes que el material
  // d'una unitat: la Copa, la Prova, els problemes per tema i la web oficial, i a
  // sota les copes de repàs fetes a classe. Tot surt d'assets/data/cangur.json.
  let CG = null, CGcua = [];
  function carregaCangur(fet) {
    if (CG && CG.then === undefined) { fet && fet(); return; }
    if (fet) CGcua.push(fet);
    if (CG) return;
    CG = fetch('/assets/data/cangur.json', { cache: 'no-cache' })
      .then(r => r.ok ? r.json() : {}).catch(() => ({}))
      .then(d => { CG = d || {}; CGcua.splice(0).forEach(f => f()); });
  }
  function cangur() {
    if (!CG || CG.then !== undefined) return '';
    estilMaterial();
    const cards = (CG.targetes || []).map(x => {
      const ext = x.extern ? ' target="_blank" rel="noopener"' : '';
      return `<a class="mt-m" style="--mt-c:${esc(x.color || 'var(--accent-ink)')}" href="${esc(tl(x.href))}"${ext}>${ic(x.icona)}<span class="mt-m-t"><b>${esc(tl(x.titol))}</b><small>${esc(tl(x.desc))}</small></span></a>`;
    });
    const rep = (CG.repas || []).map(x => `<li class="mt-f"><span class="mt-d">${esc(fmt(x.data))}</span><span class="mt-c"><span class="mt-t">${esc(tl(x.titol))}</span><span class="mt-fs">${esc(tl(x.curs))}</span></span><span class="mt-x"><span class="mt-links"><a href="${esc(tl(x.href))}">${esc(T('cg_obre'))}</a></span></span></li>`).join('');
    return `<div class="mt-mat4w" style="margin-top:.4rem"><div class="mt-mat mt-mat-cap"><span class="mt-mat-k">${esc(T('cg_mat'))}</span></div><div class="mt-mat4">${cards.join('')}</div></div>`
      + (rep ? `<div class="mt-sec"><div class="mt-sec-h"><h3 class="arx-h3">${esc(T('cg_repas'))}</h3></div><ul class="mt-llista">${rep}</ul></div>` : '');
  }
  // L'estil de les quatre targetes, un sol cop: així no cal canviar la versió
  // de style.css a tot el web.
  function estilMaterial() {
    if (document.getElementById('mt-mat4-css')) return;
    const st = document.createElement('style'); st.id = 'mt-mat4-css';
    st.textContent = '.mt-mat4w{margin-top:1.6rem}.mt-mat4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.5rem}'
      + '.mt-mat4 .mt-m-t b{white-space:normal}.mt-m-ll{--mt-c:#0d9488}'
      + '.mt-m-off{--mt-c:var(--border-strong);color:var(--text-faint);background:transparent;cursor:default}'
      + '.mt-m-off:hover{background:transparent}.mt-m-off .mt-m-t b{color:var(--text-faint);font-weight:500}'
      + '@media (max-width:900px){.mt-mat4{grid-template-columns:repeat(2,minmax(0,1fr))}}'
      + '@media (max-width:520px){.mt-mat4{grid-template-columns:1fr}}';
    document.head.appendChild(st);
  }
  function blocDeures(cfg) {
    const de = deuresPendents(cfg)[0];
    if (!de) return '';
    const cap = de.prop ? T('deures_prop') : T('deures_dia', fmt(de.data, LLARG));
    const ses = de.prop ? sessioDe(cfg, de.data) : null;
    const peu = de.prop ? esc(T('posats', fmt(de.data, LLARG))) + (ses && ses.apunts ? ` · <a href="${esc(ses.apunts)}">${esc(T('apunts_aquella'))}</a>` : '') : esc(falta(de.data));
    return `<div class="mt-dbox"><span class="mt-dk">${ICO_DEURES}${esc(cap)}</span><p class="mt-dt">${esc(de.t)}</p><span class="mt-ks">${peu}</span></div>`;
  }
  // Un avís destacat (data/agenda.json, «avisos»), entre «des_de» i «fins»,
  // tots dos inclosos: va a dalt de tot, en taronja, perquè es vegi.
  // Només al resum de /docencia/: el hub ja té el seu avís (subject-notice).
  function blocAvisos(cfg) {
    return (ag(cfg.codi).avisos || []).filter(x => (!x.des_de || x.des_de <= AVUI) && (!x.fins || AVUI <= x.fins)).map(x => {
      const h = tl(x.href);
      // Estil en línia: així no cal canviar la versió de style.css a tot el web.
      return `<div class="mt-avis" role="note" style="display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1.2rem;background:rgba(245,158,11,.12);border:1px solid rgba(245,158,11,.4);border-left:5px solid #f59e0b;border-radius:12px;padding:1rem 1.25rem;margin:0 0 1.4rem">`
        + `<span style="flex:1 1 20rem;min-width:0;display:flex;flex-direction:column;gap:.2rem"><b style="font-size:1.1rem">${esc(tl(x.titol))}</b><span>${esc(tl(x.text))}</span></span>`
        + (h ? `<a class="btn btn-primary" style="text-decoration:none" href="${esc(h)}">${esc(tl(x.boto) || h)} →</a>` : '') + '</div>';
    }).join('');
  }
  // El que ve: exàmens, entregues i deures (menys els de la caixa), amb la data
  // a l'esquerra. Uns deures sense dia diuen «Propera classe», no el dia que es van posar.
  function proximament(cfg, n) {
    const primer = deuresPendents(cfg)[0];
    const ev = esdeveniments(cfg.codi).filter(e => e.mena !== 'classe' && pendent(e) && e !== primer && !(primer && e.prop && primer.prop && e.t === primer.t && e.data === primer.data)).slice(0, n || 6);
    const hiHaEx = esdeveniments(cfg.codi).some(e => e.mena === 'examen' && e.data >= AVUI);
    const files = ev.map(e => {
      const quan = e.prop ? T('prop_classe') : fmt(e.data);
      const sub = e.prop ? T('posats', fmt(e.data)) : (e.s || falta(e.data));
      return `<li class="mt-f"><span class="mt-d">${esc(quan)}</span><span class="mt-c"><span class="mt-t">${esc(e.t)}</span><span class="mt-fs">${esc(sub)}</span></span><span class="mt-x">${pill(e.mena)}</span></li>`;
    }).join('');
    const buit = !ev.length && !primer ? `<p class="mt-buit">${esc(T('res_prox'))}</p>` : '';
    const capEx = hiHaEx ? '' : `<p class="mt-buit">${esc(T('cap_ex_ara'))}</p>`;
    return `<div class="mt-sec"><div class="mt-sec-h"><h3 class="arx-h3">${esc(T('prox'))}</h3>${cfg.calHref ? `<a href="${esc(cfg.calHref)}" class="mt-mes">${esc(T('veure_cal'))}</a>` : ''}</div>`
      + (files ? `<ul class="mt-llista">${files}</ul>` : '') + buit + capEx + '</div>';
  }
  // «Medias muestrales (4 dic)»: la data ja és a la seva columna.
  const senseData = t => String(t || '').replace(/\s*\(\d{1,2}\s+[^()\d]+\)$/, '');
  function ultimes(cfg, n) {
    const ses = (ag(cfg.codi).sessions || []).slice(-(n || 3)).reverse();
    if (!ses.length) return `<div class="mt-sec"><h3 class="arx-h3">${esc(T('ultimes'))}</h3><p class="mt-buit">${esc(T('cap_classe'))}</p></div>`;
    return `<div class="mt-sec"><div class="mt-sec-h"><h3 class="arx-h3">${esc(T('ultimes'))}</h3>${cfg.calHref ? `<a href="${esc(cfg.calHref)}" class="mt-mes">${esc(T('totes'))}</a>` : ''}</div>`
      + `<ul class="mt-llista">${ses.map(x => `<li class="mt-f"><span class="mt-d">${esc(fmt(x.data))}</span><span class="mt-c"><span class="mt-t">${esc(senseData(tl(x.titol)) || T('classe'))}</span></span><span class="mt-x">${enllacos(x)}</span></li>`).join('')}</ul></div>`;
  }
  function pintaInici(cfg) {
    if (!OK) return `<div class="arx-pag">${cfg.cap || ''}</div>`;
    return `<div class="arx-pag mt">${cfg.cap || ''}<div class="mt-dalt">${blocAra(cfg, true)}${blocDeures(cfg)}</div>${materialAra(cfg)}`
      + `<div class="mt-dues">${proximament(cfg)}${ultimes(cfg)}</div></div>`;
  }
  // El resum de /docencia/.
  function resum(cfg) {
    if (!OK) return '';
    // El mateix que l'Inici de la matèria (l'Àlex, 10/12/2026: és la seva
    // vista prèvia): botons, material, el que ve i les últimes classes.
    return `<div class="mt mt-resum">${blocAvisos(cfg)}<div class="mt-dalt">${blocAra(cfg, true)}${blocDeures(cfg)}</div>${materialAra(cfg)}`
      + `<div class="mt-dues">${proximament(cfg)}${ultimes(cfg)}</div></div>`;
  }

  // ─── El calendari del mes ──────────────────────────────────────────────────
  const MES = {};
  function pintaCalendari(cfg) {
    if (!OK) return `<div class="arx-pag">${cfg.cap || ''}</div>`;
    const ev = esdeveniments(cfg.codi);
    const lim = s => (s || '').slice(0, 7);
    const mesos = ev.map(e => lim(e.data)).concat([lim(AVUI)]).sort();
    const ini = mesos[0], fi = mesos[mesos.length - 1];
    let mes = MES[cfg.codi] || lim(AVUI); if (mes < ini) mes = ini; if (mes > fi) mes = fi;
    MES[cfg.codi] = mes;
    const perDia = {};
    ev.forEach(x => (perDia[x.data] = perDia[x.data] || []).push(x));
    const y = +mes.slice(0, 4), m = +mes.slice(5, 7) - 1;
    const primer = new Date(y, m, 1), nd = new Date(y, m + 1, 0).getDate(), off = (primer.getDay() + 6) % 7;
    let nom = primer.toLocaleDateString(LOC[LANG], { month: 'long', year: 'numeric' }); nom = nom.charAt(0).toUpperCase() + nom.slice(1);
    let h = `<div class="mt-cal-cap"><button type="button" class="mt-cal-mou" data-mou="-1" aria-label="${esc(T('mes_ant'))}"${mes <= ini ? ' disabled' : ''}>‹</button>`
      + `<strong>${esc(nom)}</strong><button type="button" class="mt-cal-mou" data-mou="1" aria-label="${esc(T('mes_seg'))}"${mes >= fi ? ' disabled' : ''}>›</button></div><div class="mt-cal">`;
    for (let i = 0; i < 7; i++) h += `<div class="mt-dsem">${esc(new Date(2024, 0, 1 + i).toLocaleDateString(LOC[LANG], { weekday: 'short' }))}</div>`;
    for (let i = 0; i < off; i++) h += '<div class="mt-dia buit"></div>';
    for (let d = 1; d <= nd; d++) {
      const dd = new Date(y, m, d), ds = ymd(dd), cls = ['mt-dia'];
      if (dd.getDay() === 0 || dd.getDay() === 6) cls.push('festa');
      if (ds === AVUI) cls.push('avui'); if (ds < AVUI) cls.push('passat');
      const evs = (perDia[ds] || []).map(x => {
        const t = `<span class="mt-ev mt-${x.mena}" title="${esc(x.t)}">${esc(x.t)}</span>`;
        return x.ses && (x.ses.apunts || x.ses.pdf) ? `<a href="${esc(x.ses.apunts || x.ses.pdf)}" class="mt-evl">${t}</a>` : t;
      }).join('');
      h += `<div class="${cls.join(' ')}"><span class="mt-n">${d}</span>${evs}</div>`;
    }
    h += '</div><div class="mt-llegenda">'
      + ['classe', 'examen', 'entrega', 'deures'].map(k => `<span><i class="mt-${k}"></i>${esc(T(k))}</span>`).join('') + '</div>';
    const delMes = ev.filter(x => x.data.slice(0, 7) === mes);
    // En un altre mes, el seu nom: «Aquest mes» només és el d'ara.
    h += `<div class="mt-sec"><h3 class="arx-h3">${esc(mes === lim(AVUI) ? T('aquest_mes') : nom)}</h3>` + (delMes.length ? `<ul class="mt-llista">${delMes.map(fila).join('')}</ul>` : `<p class="mt-buit">${esc(T('res_mes'))}</p>`) + '</div>';
    return `<div class="arx-pag mt">${cfg.cap || ''}${h}</div>`;
  }

  // ─── Informació: la plantilla que porta la pàgina ──────────────────────────
  // La pàgina /info/ de la matèria (horari, avaluació, material) es posa a sota,
  // sencera: és la mateixa informació i així no cal sortir de l'arxiu.
  const INFO = {};
  function pintaInfo(cfg) {
    const tpl = document.getElementById('materia-info');
    const cta = tpl && tpl.content.querySelector('a.info-cta');
    const url = cta ? cta.getAttribute('href') : '';
    return `<div class="arx-pag mt">${cfg.cap || ''}${tpl ? tpl.innerHTML : ''}`
      + (url ? `<div class="mt-info" data-src="${esc(url)}">${INFO[url] || ''}</div>` : '') + '</div>';
  }
  function omplInfo(panell) {
    const el = panell.querySelector('.mt-info'); if (!el) return;
    const url = el.dataset.src;
    if (INFO[url]) return;
    fetch(url).then(r => r.ok ? r.text() : '').then(h => {
      const doc = new DOMParser().parseFromString(h, 'text/html');
      INFO[url] = [...doc.querySelectorAll('head style')].map(x => x.outerHTML).join('') + [...doc.querySelectorAll('main .info-block')].map(x => x.outerHTML).join('');
      if (el.isConnected) el.innerHTML = INFO[url];
    }).catch(() => {});
  }

  // ─── L'índex i el full ─────────────────────────────────────────────────────
  // Les icones de l'índex, com a Aunova: una per entrada, perquè se separin a
  // cop d'ull. Traç d'1,8 sobre 24, del color del text apagat (style.css, .arx-ic).
  const ICONES = {
    inici: '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
    calendari: '<rect x="3" y="4.5" width="18" height="16.5" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.6v.01"/>',
    unitats: '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6v.01M4.5 12v.01M4.5 18v.01"/>',
    examens: '<rect x="5.5" y="4" width="13" height="17" rx="2"/><path d="M9 4V3h6v1M9 13l2 2 4-4"/>',
    syllabus: '<path d="M4 19.5V5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2z"/><path d="M4 19.5A2 2 0 0 0 6 21.5h14M8.5 7.5h7"/>',
    cerca: '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2"/>',
    teoria: '<path d="M12 6.5C10 5 7 4.5 3.5 5v13c3.5-.5 6.5 0 8.5 1.5 2-1.5 5-2 8.5-1.5V5C17 4.5 14 5 12 6.5Z"/><path d="M12 6.5v13"/>',
    apunts: '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9Z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    manuscrit: '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    fitxa: '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    copa: '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M8 21h8M9.5 17h5"/>',
    extern: '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    formulari: '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h3M13 12h3M8 16h3M13 16h3"/>',
  };
  // El material de les unitats el pinten els hubs amb una emoji per tipus: aquí
  // es canvia per la icona de línia que li toca (l'Àlex, 10/12/2026: cap emoji).
  // Les targetes del material: el CSS el posa aquest fitxer, per no canviar la versió de style.css a tot el web.
  const PER_EMOJI = { '📘': 'teoria', '📄': 'apunts', '✍️': 'manuscrit', '✍': 'manuscrit', '📝': 'fitxa', '📋': 'examens', '📐': 'formulari' };
  const icEmoji = e => PER_EMOJI[e] ? ic(PER_EMOJI[e]) : '';
  // El cercador de l'índex: un camp i dos botons, cap als dos bancs, amb el
  // text a l'adreça (els bancs llegeixen «q» del hash).
  function cerca(bancs, etiqueta, apunts, ex) {
    return `<form class="arx-cerca" role="search"><label class="arx-cerca-c">${ic('cerca')}<input type="search" name="q" placeholder="${esc(T('cerca_ph'))}" aria-label="${esc(etiqueta || T('cerca_ph'))}"></label>`
      + `<div class="arx-cerca-b"><button type="submit" data-b="${esc(bancs.apunts)}">${esc(apunts)}</button><button type="submit" data-b="${esc(bancs.ex)}">${esc(ex)}</button></div></form>`;
  }
  document.addEventListener('submit', ev => {
    const f = ev.target.closest && ev.target.closest('.arx-cerca');
    if (!f) return;
    ev.preventDefault();
    const b = (ev.submitter && ev.submitter.dataset.b) || f.querySelector('[data-b]').dataset.b;
    const q = f.querySelector('input').value.trim();
    location.href = b + (q ? (b.includes('#') ? '&' : '#') + 'q=' + encodeURIComponent(q) : '');
  });
  const ic = nom => `<svg class="arx-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONES[nom] || ''}</svg>`;
  // Una entrada de l'índex: icona, nom i, si cal, el comptador. Sense descripció
  // a sota (l'Àlex, 04/12/2026): el nom ja diu què hi ha.
  const item = (id, t, icona, triat, n, href) => `<a class="arx-i${id === triat ? ' on' : ''}" href="${href || '#' + id}" data-id="${id}"><span class="arx-it">${ic(icona)}<span class="arx-tt">${esc(t)}</span>${n ? `<span class="arx-n">${esc(n)}</span>` : ''}</span></a>`;
  function index(triat, cfg) {
    const n = OK ? esdeveniments(cfg.codi).filter(x => x.mena !== 'classe' && pendent(x)).length : 0;
    return item('inici', T('inici'), 'inici', triat) + item('calendari', T('cal'), 'calendari', triat, n);
  }
  // La informació va al final de l'índex, després de les unitats i els exàmens.
  const indexInfo = triat => document.getElementById('materia-info') ? item('info', T('info'), 'info', triat) : '';
  const IDS = ['inici', 'calendari', 'info'];
  function pinta(id, cfg) {
    if (id === 'inici') return pintaInici(cfg);
    if (id === 'calendari') return pintaCalendari(cfg);
    if (id === 'info') return pintaInfo(cfg);
    return null;
  }
  // Els botons de dins del full: moure el mes.
  function lliga(panell, cfg, repinta) {
    omplInfo(panell);
    panell.querySelectorAll('.mt-cal-mou').forEach(b => b.addEventListener('click', () => {
      const [y, m] = MES[cfg.codi].split('-').map(Number), d = new Date(y, m - 1 + (+b.dataset.mou), 1);
      MES[cfg.codi] = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0');
      repinta();
    }));
  }

  // La capçalera d'una unitat amb el selector: el títol obre la llista de
  // totes i ‹ › porten a l'anterior i a la següent. Les unitats ja no són a
  // l'índex de l'esquerra, que hi queda una sola entrada «Unitats».
  // llista: [{id, num, title}] · id: la triada · ara: si és la d'ara · etiqueta: el text de l'«ara»
  function capUnitat(num, title, llista, id, ara, etiqueta) {
    const i = llista.findIndex(o => o.id === id);
    const ant = i > 0 ? llista[i - 1].id : '', seg = i >= 0 && i < llista.length - 1 ? llista[i + 1].id : '';
    return `<div class="arx-cap arx-cap-u"><span class="arx-capn">${esc(num)}</span>`
      + `<div class="arx-tria"><h2>${esc(title)}</h2><span class="arx-chev" aria-hidden="true">▾</span>`
      + `<select aria-label="${esc(T('u_tria'))}">${llista.map(o => `<option value="${esc(o.id)}"${o.id === id ? ' selected' : ''}>${esc(o.num)} · ${esc(o.title)}</option>`).join('')}</select></div>`
      + `<span class="arx-mou"><button type="button" data-va="${esc(ant)}" aria-label="${esc(T('u_ant'))}"${ant ? '' : ' disabled'}>‹</button>`
      + `<button type="button" data-va="${esc(seg)}" aria-label="${esc(T('u_seg'))}"${seg ? '' : ' disabled'}>›</button></span>`
      + (ara ? `<span class="arx-ara">${esc(etiqueta)}</span>` : '') + `</div>`;
  }
  function lligaUnitat(panell, ves) {
    const sel = panell.querySelector('.arx-tria select');
    if (sel) sel.addEventListener('change', () => ves(sel.value));
    panell.querySelectorAll('.arx-mou [data-va]').forEach(b => b.addEventListener('click', () => b.dataset.va && ves(b.dataset.va)));
  }

  window.Materia = { carrega, carregaCangur, cangur, index, indexInfo, pinta, resum, lliga, IDS, T, ic, icEmoji, cerca, item, capUnitat, lligaUnitat };
})();
