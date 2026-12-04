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
  function caixes(cfg) {
    const ev = esdeveniments(cfg.codi);
    const ex = ev.find(e => e.mena === 'examen' && e.data >= AVUI);
    const de = ev.filter(e => e.mena === 'deures' && pendent(e));
    const ses = ag(cfg.codi).sessions || [], ult = ses.length ? ses[ses.length - 1] : null;
    const caixa = (k, cos) => `<div class="mt-caixa"><span class="mt-k">${esc(T(k))}</span>${cos}</div>`;
    return '<div class="mt-caixes">'
      + caixa('proper_ex', ex ? `<strong>${esc(ex.t)}</strong><span class="mt-ks">${esc(fmt(ex.data, LLARG))} · ${esc(falta(ex.data))}</span>` : `<span class="mt-ks">${esc(T('cap_ex'))}</span>`)
      + caixa('deures', de.length ? `<strong>${esc(de[0].prop ? T('prop_classe') : T('deures_per', fmt(de[0].data, LLARG)))}</strong><span class="mt-ks">${esc(de[0].t)}</span>${de.length > 1 ? `<span class="mt-ks">+${de.length - 1}</span>` : ''}` : `<span class="mt-ks">${esc(T('cap_deures'))}</span>`)
      + caixa('ultima', ult ? `<strong>${esc(tl(ult.titol) || T('classe'))}</strong><span class="mt-ks">${esc(fmt(ult.data, LLARG))}</span>${enllacos(ult)}` : `<span class="mt-ks">${esc(T('cap_classe'))}</span>`)
      + '</div>';
  }
  function proximament(cfg, n) {
    const ev = esdeveniments(cfg.codi).filter(e => e.mena !== 'classe' && pendent(e)).slice(0, n || 6);
    return `<div class="mt-sec"><div class="mt-sec-h"><h3 class="arx-h3">${esc(T('prox'))}</h3>${cfg.calHref ? `<a href="${esc(cfg.calHref)}" class="mt-mes">${esc(T('veure_cal'))} ›</a>` : ''}</div>`
      + (ev.length ? `<ul class="mt-llista">${ev.map(fila).join('')}</ul>` : `<p class="mt-buit">${esc(T('res_prox'))}</p>`) + '</div>';
  }
  function targetaUnitat(cfg, ambDesc) {
    const u = unitatAra(cfg); if (!u) return '';
    const us = cfg.units || [], seg = us[us.indexOf(u) + 1];
    const desc = ambDesc ? tl(u.desc) : '';
    return `<div class="mt-unitat"><span class="mt-k">${esc(T('unitat_de', +u.num || u.num, us.length))} <span class="arx-ara">${esc(T('ara'))}</span></span>`
      + `<h3 class="mt-ut">${esc(tl(u.title))}</h3>${desc ? `<p class="mt-um">${esc(desc)}</p>` : ''}${seg ? `<p class="mt-um">${esc(T('despres', tl(seg.title)))}</p>` : ''}`
      + (cfg.unitHref ? `<p class="mt-boto"><a class="btn btn-primary" href="${esc(cfg.unitHref(u.num))}">${esc(T('obre_unitat'))}</a></p>` : '') + '</div>';
  }
  function pintaInici(cfg) {
    if (!OK) return `<div class="arx-pag">${cfg.cap || ''}</div>`;
    return `<div class="arx-pag mt">${cfg.cap || ''}${targetaUnitat(cfg, true)}${caixes(cfg)}${proximament(cfg)}</div>`;
  }
  // El resum de /docencia/: el mateix, sense el botó de la unitat.
  function resum(cfg) {
    if (!OK) return '';
    return `<div class="mt mt-resum">${targetaUnitat(Object.assign({}, cfg, { unitHref: null }), false)}${caixes(cfg)}${proximament(cfg, 4)}</div>`;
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
    h += `<div class="mt-sec"><h3 class="arx-h3">${esc(T('aquest_mes'))}</h3>` + (delMes.length ? `<ul class="mt-llista">${delMes.map(fila).join('')}</ul>` : `<p class="mt-buit">${esc(T('res_mes'))}</p>`) + '</div>';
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
  };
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

  window.Materia = { carrega, index, indexInfo, pinta, resum, lliga, IDS, T, ic, item, capUnitat, lligaUnitat };
})();
