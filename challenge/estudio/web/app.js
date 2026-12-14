// Interfaz del Estudio. Toda edición se manda al servidor como operación (ops.js); el servidor la guarda y la devuelve
// por SSE a todas las pestañas, así los cambios de la IA (CLI o chat) aparecen aquí en vivo, igual que los tuyos.
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const r3 = v => Math.round(v * 1000) / 1000;
const FPS = 30;

const S = {
  nombre: null, P: null, ts: [], gs: [], palabras: {}, dur: 0, T: 0, play: false, k: 0,
  sel: null, zoom: 70, banco: [], ondas: {}, selPal: null, arrastre: null, pendiente: null, subs: null, vivas: [],
  eligiendoFoco: false,
};
const guardarLocal = (k, v) => { try { localStorage.setItem('estudio.' + k, v); } catch { /* sin almacenamiento */ } };
const leerLocal = k => { try { return localStorage.getItem('estudio.' + k); } catch { return null; } };

// ---------------------------------------------------------------- servidor
async function api(ruta, cuerpo) {
  const r = await fetch(ruta, cuerpo === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(cuerpo) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || r.statusText);
  return j;
}
async function op(nombre, args, nota) {
  try { return await api(`/api/p/${S.nombre}/op`, { op: nombre, args, autor: 'tú', nota }); }
  catch (e) { aviso(e.message, 'error'); }
}
const trabajo = (tipo, args = {}) => api(`/api/p/${S.nombre}/trabajo`, { tipo, args, autor: 'tú' }).catch(e => aviso(e.message, 'error'));

let tAviso;
function aviso(txt, clase = '') {
  const a = $('#aviso'); a.textContent = txt; a.className = 'on ' + clase;
  clearTimeout(tAviso); tAviso = setTimeout(() => { a.className = ''; }, clase === 'error' ? 5000 : 2600);
}

// ---------------------------------------------------------------- proyectos
async function cargarProyectos(elegir) {
  const ls = await api('/api/proyectos');
  const sel = $('#sel-proyecto');
  sel.innerHTML = ls.map(p => `<option>${esc(p.nombre)}</option>`).join('') || '<option value="">(sin proyectos)</option>';
  const n = elegir || new URLSearchParams(location.hash.slice(1)).get('p') || leerLocal('proyecto');
  const nombre = ls.some(p => p.nombre === n) ? n : (ls[0] || {}).nombre;
  if (nombre) { sel.value = nombre; abrirProyecto(nombre); }
}
let fuente;
async function abrirProyecto(n) {
  S.nombre = n; S.sel = null; S.T = 0; pausar();
  guardarLocal('proyecto', n); history.replaceState(null, '', '#p=' + encodeURIComponent(n));
  ['va', 'vb'].forEach(id => { const v = $('#' + id); v.removeAttribute('src'); delete v.dataset.medio; v.load(); });
  const P = await api(`/api/p/${n}`);
  $('#chat').innerHTML = ''; $('#actividad').innerHTML = '';
  aplicarProyecto(P, [], null);
  conectar();
  const act = await api(`/api/p/${n}/actividad?n=120`);
  act.forEach(a => ponerActividad(a));
}
function conectar() {
  if (fuente) fuente.close();
  fuente = new EventSource(`/api/eventos?p=${encodeURIComponent(S.nombre)}`);
  fuente.onopen = () => { $('#conexion').className = 'punto'; };
  fuente.onerror = () => { $('#conexion').className = 'punto caido'; };
  fuente.onmessage = ev => {
    const e = JSON.parse(ev.data);
    if (e.proyecto_nombre !== S.nombre) return;
    if (e.tipo === 'proyecto') {
      if (S.arrastre) { S.pendiente = e; return; }          // no repintar a mitad de un arrastre
      aplicarProyecto(e.proyecto, e.cambiados || [], e.autor);
    } else if (e.tipo === 'actividad') {
      ponerActividad(e);
      if (e.autor !== 'tú') aviso(`${e.autor}: ${e.nota}`, 'ia');
    } else if (e.tipo === 'trabajo') {
      ponerTrabajo(e);
    } else if (e.tipo === 'ia') {
      ponerIA(e);
    }
  };
}

function recalcular() {
  const P = S.P;
  S.palabras = Object.fromEntries(Object.entries(P.medios || {}).map(([k, m]) => [k, m.palabras || []]));
  S.ts = Linea.tramos(P);
  S.gs = Linea.grupos(P, S.palabras);
  S.dur = Linea.duracion(P);
  S.vivas = [];
  for (const k of Object.keys(P.medios || {})) {
    for (const w of Linea.palabrasEstado(P, k, S.palabras[k])) if (w.vivo) S.vivas.push({ m: k, i: w.i, e0: w.e, e1: w.e + (w.end - w.start) });
  }
  S.vivas.sort((a, b) => a.e0 - b.e0);
}
function aplicarProyecto(P, cambiados, autor) {
  const versionAntes = S.P && S.P._version;
  S.P = P;
  recalcular();
  if (S.sel && S.sel.id && !buscarSel()) S.sel = null;
  ajustarLienzo();
  montarSubs();
  pintarLinea(); pintarTranscripcion(); pintarPropuestas(); pintarMedios();
  if (!$('#inspector').contains(document.activeElement)) pintarInspector();
  S.T = Math.min(S.T, Math.max(0, S.dur - 1 / FPS));
  if (!S.play) mostrar(S.T);
  $('#estado-version').textContent = `v${P._version || 0}` + (autor && versionAntes != null ? ` · ${autor}` : '');
  $('#sin-medio').style.display = Object.keys(P.medios || {}).length ? 'none' : 'block';
  if (autor && autor !== 'tú') resaltar(cambiados);
  precargarAudio();
}
function resaltar(ids) {
  if (!ids || !ids.length) return;
  for (const id of ids) $$(`[data-id="${CSS.escape(id)}"]`).forEach(el => { el.classList.remove('recien'); void el.offsetWidth; el.classList.add('recien'); });
}
function buscarSel() {
  const s = S.sel; if (!s) return null;
  if (s.tipo === 'tramos') return (S.P.tramos || []).find(x => x.id === s.id);
  if (s.tipo === 'grupos') return ((S.P.subtitulos || {}).grupos || []).find(x => x.id === s.id);
  if (s.tipo === 'sonidos') return (S.P.sonidos || []).find(x => x.id === s.id);
  return s.tipo === 'musica' ? S.P.musica : null;
}
function seleccionar(tipo, id) {
  S.sel = tipo ? { tipo, id } : null;
  $$('.sel').forEach(e => { if (!e.classList.contains('w')) e.classList.remove('sel'); });
  if (id) $$(`[data-id="${CSS.escape(id)}"]`).forEach(e => e.classList.add('sel'));
  pintarInspector();
  $$('#der .pestanas button')[0].click();
}

// ---------------------------------------------------------------- vista previa
let activo = $('#va'), espera = $('#vb');
function ajustarLienzo() {
  if (!S.P) return;
  const esc_ = $('#escenario'), l = $('#lienzo');
  const W = S.P.ancho || 1080, H = S.P.alto || 1920;
  const k = Math.min((esc_.clientWidth - 16) / W, (esc_.clientHeight - 16) / H);
  l.style.width = W + 'px'; l.style.height = H + 'px';
  l.style.transform = `translate(${(esc_.clientWidth - W * k) / 2}px, ${(esc_.clientHeight - H * k) / 2}px) scale(${k})`;
  S.k_lienzo = k;
}
new ResizeObserver(() => ajustarLienzo()).observe($('#escenario'));

function montarSubs() {
  const cont = $('#capa-subs');
  const hacer = () => {
    S.subs = Subtitulos.montar(cont, S.gs, { W: S.P.ancho || 1080 });
    if (S.sel && S.sel.tipo === 'grupos') { const el = S.subs.el(S.sel.id); if (el) el.classList.add('sel'); }
    S.subs.en(S.T);
  };
  document.fonts.load('800 100px Montserrat').then(hacer, hacer);
}
function urlMedio(medio) {
  const m = S.P.medios[medio];
  if (!m) return '';
  return m.proxy ? `/p/${S.nombre}/${m.proxy}` : `/archivo?ruta=${encodeURIComponent(m.archivo)}`;
}
function ponerFuente(v, medio) {
  if (v.dataset.medio !== medio) { v.src = urlMedio(medio); v.dataset.medio = medio; }
}
function buscarVideo(v, t) {
  if (Math.abs(v.currentTime - t) < 0.4 / FPS && !v.seeking) return;
  if (v.seeking) { v._pend = t; return; }
  v.currentTime = t;
}
['va', 'vb'].forEach(id => $('#' + id).addEventListener('seeked', e => {
  const v = e.target; if (v._pend != null) { const t = v._pend; v._pend = null; v.currentTime = t; }
}));
function transformar(v, d, tr) {
  const s = S.eligiendoFoco ? 1 : Linea.escala(d.escala, tr);
  const f = d.foco || [0.5, 0.5];
  v.style.transformOrigin = `${f[0] * 100}% ${f[1] * 100}%`;
  v.style.transform = `scale(${s})`;
  const mira = $('#mira-foco');
  if (S.sel && S.sel.tipo === 'tramos' && S.sel.id === d.id) {
    mira.classList.add('on'); mira.style.left = f[0] * 100 + '%'; mira.style.top = f[1] * 100 + '%';
  } else mira.classList.remove('on');
}
/** Pinta el instante t (en pausa): video en su sitio, zoom, flash, subtítulos, cabezal. */
function mostrar(t) {
  S.T = t;
  const d = Linea.tramoEn(S.ts, t);
  if (d) {
    ponerFuente(activo, d.medio);
    activo.classList.add('activo'); espera.classList.remove('activo');
    buscarVideo(activo, Math.min(d.in + (t - d.e_in), d.out - 0.5 / FPS));
    transformar(activo, d, t - d.e_in);
  }
  pintarInstante(t, d);
}
function pintarInstante(t, d) {
  d = d || Linea.tramoEn(S.ts, t);
  const enFlash = d && d.transicion === 'flash' && t - d.e_in < 2 / FPS && d.k > 0;
  $('#flash').style.opacity = enFlash ? 1 : 0;
  if (S.subs) S.subs.en(t);
  $('#tiempo').textContent = Linea.fmt(t);
  $('#duracion').textContent = Linea.fmt(S.dur);
  const x = t * S.zoom;
  $('#cabezal').style.left = x + 'px';
  if (S.play) {
    const pc = $('#pistas');
    if (x > pc.scrollLeft + pc.clientWidth - 40 || x < pc.scrollLeft) pc.scrollLeft = x - 60;
  }
  marcarPalabra(t);
}

function reproducir() {
  if (!S.dur) return;
  if (S.T >= S.dur - 1 / FPS) S.T = 0;
  S.play = true; $('#b-play').textContent = '⏸';
  S.k = Math.max(0, S.ts.findIndex(d => S.T >= d.e_in && S.T < d.e_out));
  const d = S.ts[S.k];
  ponerFuente(activo, d.medio);
  activo.currentTime = d.in + (S.T - d.e_in);
  activo.muted = false; espera.muted = true;
  activo.classList.add('activo'); espera.classList.remove('activo');
  activo.play().catch(() => {});
  precargar(S.k + 1);
  audioIniciar(S.T);
  requestAnimationFrame(bucle);
}
function precargar(k) {
  const n = S.ts[k]; if (!n) return;
  ponerFuente(espera, n.medio); espera.pause(); espera.currentTime = n.in;
}
function bucle() {
  if (!S.play) return;
  let d = S.ts[S.k];
  if (!d) return pausar();
  let t = d.e_in + (activo.currentTime - d.in);
  if (activo.currentTime >= d.out - 0.5 / FPS || t >= d.e_out || activo.ended) {
    S.k++;
    const n = S.ts[S.k];
    if (!n) { pausar(); mostrar(Math.max(0, S.dur - 1 / FPS)); return; }
    if (espera.dataset.medio !== n.medio || Math.abs(espera.currentTime - n.in) > 0.08) { ponerFuente(espera, n.medio); espera.currentTime = n.in; }
    activo.pause();
    [activo, espera] = [espera, activo];
    activo.muted = false; espera.muted = true;
    activo.classList.add('activo'); espera.classList.remove('activo');
    activo.play().catch(() => {});
    precargar(S.k + 1);
    d = n; t = n.e_in;
  }
  S.T = Math.max(d.e_in, Math.min(t, d.e_out));
  transformar(activo, d, S.T - d.e_in);
  pintarInstante(S.T, d);
  requestAnimationFrame(bucle);
}
function pausar() {
  S.play = false; $('#b-play').textContent = '▶';
  activo.pause(); espera.pause();
  audioParar();
}
function irA(t) {
  const era = S.play;
  if (era) pausar();
  mostrar(Math.max(0, Math.min(t, Math.max(0, S.dur - 1 / FPS))));
  if (era) reproducir();
}

// ---------------------------------------------------------------- audio: efectos y música (Web Audio)
const AU = { ctx: null, buf: {}, nodos: [] };
const urlArchivo = r => `/archivo?ruta=${encodeURIComponent(r)}`;
function ctxAudio() { AU.ctx = AU.ctx || new AudioContext(); return AU.ctx; }
async function bufer(url) {
  if (AU.buf[url]) return AU.buf[url];
  AU.buf[url] = fetch(url).then(r => r.arrayBuffer()).then(b => ctxAudio().decodeAudioData(b));
  return AU.buf[url];
}
function precargarAudio() {
  for (const s of S.P.sonidos || []) bufer(`/banco/${s.nombre}.wav`).catch(() => {});
  if (S.P.musica) bufer(urlArchivo(S.P.musica.archivo)).catch(() => {});
}
function sonar(b, cuando, desde, db, dur) {
  const c = ctxAudio(), src = c.createBufferSource(), g = c.createGain();
  src.buffer = b; g.gain.value = Math.pow(10, (db || 0) / 20);
  src.connect(g).connect(c.destination);
  src.start(cuando, desde || 0, dur);
  AU.nodos.push(src);
}
async function audioIniciar(T) {
  const c = ctxAudio(); await c.resume();
  audioParar();
  const t0 = c.currentTime + 0.03;
  for (const s of S.P.sonidos || []) {
    if (s.t < T - 0.01) continue;
    try { const b = await bufer(`/banco/${s.nombre}.wav`); if (S.play) sonar(b, t0 + (s.t - T), 0, s.db); } catch { /* sonido faltante */ }
  }
  const m = S.P.musica;
  if (m) {
    try {
      const b = await bufer(urlArchivo(m.archivo)), off = T - (m.desde || 0);
      if (S.play && off < b.duration) sonar(b, t0 + Math.max(0, -off), Math.max(0, off), m.db ?? -15, Math.max(0.01, S.dur - Math.max(T, m.desde || 0)));
    } catch { aviso('no se pudo cargar la música', 'error'); }
  }
}
function audioParar() { for (const n of AU.nodos) { try { n.stop(); } catch { /* ya parado */ } } AU.nodos = []; }

// ---------------------------------------------------------------- arrastrar subtítulos y elegir foco en el visor
$('#capa-subs').addEventListener('mousedown', e => {
  const kg = e.target.closest('.kg'); if (!kg) return;
  e.preventDefault();
  const id = kg.dataset.id, g = ((S.P.subtitulos || {}).grupos || []).find(x => x.id === id);
  if (!g) return;
  seleccionar('grupos', id);
  const k = S.k_lienzo, x0 = e.clientX, y0 = e.clientY, gx = g.x ?? (S.P.ancho / 2), gy = g.y_clave ?? 1150;
  const top0 = parseFloat(kg.style.top);
  S.arrastre = { tipo: 'sub' };
  const mover = ev => {
    const dx = (ev.clientX - x0) / k, dy = (ev.clientY - y0) / k;
    kg.style.left = gx + dx + 'px'; kg.style.top = top0 + dy + 'px';
    S.arrastre.nuevo = { x: Math.round(gx + dx), y_clave: Math.round(gy + dy) };
  };
  const soltar = () => {
    removeEventListener('mousemove', mover); removeEventListener('mouseup', soltar);
    const n = S.arrastre.nuevo; S.arrastre = null;
    if (n) op('cambiar', { tipo: 'grupos', id, campos: n }, `movió el subtítulo “${g.clave}”`);
    else if (S.pendiente) { const p = S.pendiente; S.pendiente = null; aplicarProyecto(p.proyecto, p.cambiados, p.autor); }
  };
  addEventListener('mousemove', mover); addEventListener('mouseup', soltar);
});
$('#lienzo').addEventListener('click', e => {
  if (!S.eligiendoFoco || !S.sel || S.sel.tipo !== 'tramos') return;
  const r = $('#lienzo').getBoundingClientRect();
  const foco = [r3((e.clientX - r.left) / r.width), r3((e.clientY - r.top) / r.height)];
  S.eligiendoFoco = false; $('#lienzo').classList.remove('eligiendo');
  op('cambiar', { tipo: 'tramos', id: S.sel.id, campos: { foco, foco_manual: true } }, `foco de ${S.sel.id}`);
});

// ---------------------------------------------------------------- línea de tiempo
const segAx = x => x / S.zoom;
function pasoRegla() { const objetivo = 80 / S.zoom; return [0.5, 1, 2, 5, 10, 15, 30, 60].find(p => p >= objetivo) || 120; }
function pintarLinea() {
  const pxs = S.zoom, ancho = Math.max((S.dur + 4) * pxs, $('#pistas').clientWidth);
  $('#pistas-in').style.width = ancho + 'px';
  const paso = pasoRegla();
  let h = '';
  for (let t = 0; t <= S.dur + 4; t += paso) h += `<div class="tick" style="left:${t * pxs}px">${Linea.fmt(t).replace(/\.\d+$/, '')}</div>`;
  $('#regla').innerHTML = h;

  const pv = $('#p-video'); pv.innerHTML = '';
  for (const d of S.ts) {
    const b = document.createElement('div');
    b.className = 'bloque tramo' + (S.sel && S.sel.id === d.id ? ' sel' : '');
    b.dataset.id = d.id; b.dataset.tipo = 'tramos';
    b.style.left = d.e_in * pxs + 'px'; b.style.width = Math.max(2, (d.e_out - d.e_in) * pxs) + 'px';
    const txt = (S.palabras[d.medio] || []).filter(w => (w.start + w.end) / 2 >= d.in && (w.start + w.end) / 2 <= d.out).map(w => w.palabra).join(' ');
    b.title = `${d.id} · fuente ${d.in.toFixed(2)}–${d.out.toFixed(2)} s\n${txt}`;
    b.innerHTML = `<canvas></canvas>${d.transicion === 'flash' && d.k > 0 ? '<div class="flashm"></div>' : ''}<div class="rot">${esc(txt.slice(0, 60))}</div><div class="asa i"></div><div class="asa d"></div>`;
    pv.appendChild(b);
    dibujarTramo(b.querySelector('canvas'), d);
  }
  const pt = $('#p-texto'); pt.innerHTML = '';
  for (const g of S.gs) {
    const b = document.createElement('div');
    b.className = 'bloque grupo' + (S.sel && S.sel.id === g.id ? ' sel' : '');
    b.dataset.id = g.id; b.dataset.tipo = 'grupos';
    b.style.left = g.v0 * pxs + 'px'; b.style.width = Math.max(2, (g.v1 - g.v0) * pxs - 1) + 'px';
    b.textContent = g.clave; b.title = [g.antes, g.clave, g.despues].filter(Boolean).join(' ');
    pt.appendChild(b);
  }
  const ps = $('#p-sonidos'); ps.innerHTML = '';
  for (const s of S.P.sonidos || []) {
    const b = document.createElement('div');
    b.className = 'marca-snd' + (S.sel && S.sel.id === s.id ? ' sel' : '');
    b.dataset.id = s.id; b.dataset.tipo = 'sonidos';
    b.style.left = s.t * pxs + 'px'; b.textContent = s.nombre; b.title = `${s.nombre} · ${s.t.toFixed(2)} s · ${s.db ?? 0} dB`;
    ps.appendChild(b);
  }
  const pm = $('#p-musica'); pm.innerHTML = '';
  if (S.P.musica) {
    const m = S.P.musica, b = document.createElement('div');
    b.className = 'bloque musica' + (S.sel && S.sel.tipo === 'musica' ? ' sel' : '');
    b.dataset.tipo = 'musica'; b.dataset.id = 'musica';
    b.style.left = (m.desde || 0) * pxs + 'px'; b.style.width = Math.max(4, (S.dur - (m.desde || 0)) * pxs) + 'px';
    b.textContent = `♪ ${m.archivo.split('/').pop()} · ${m.db} dB`;
    pm.appendChild(b);
  }
  $('#cabezal').style.left = S.T * pxs + 'px';
}
async function ondas(medio) {
  const m = S.P.medios[medio];
  if (!m || !m.ondas) return null;
  if (!S.ondas[medio]) S.ondas[medio] = fetch(`/p/${S.nombre}/${m.ondas}`).then(r => r.json()).catch(() => null);
  return S.ondas[medio];
}
async function dibujarTramo(cv, d) {
  const w = Math.min(4000, Math.max(2, Math.round((d.e_out - d.e_in) * S.zoom))), h = 44;
  cv.width = w; cv.height = h;
  const c = cv.getContext('2d');
  const o = await ondas(d.medio);
  if (o) {
    c.fillStyle = 'rgba(190, 210, 235, .35)';
    const n = o.fps;
    for (let x = 0; x < w; x++) {
      const a = Math.floor((d.in + x / S.zoom) * n), b = Math.max(a + 1, Math.floor((d.in + (x + 1) / S.zoom) * n));
      let v = 0; for (let i = a; i < b && i < o.picos.length; i++) v = Math.max(v, o.picos[i]);
      const y = v * (h - 6);
      c.fillRect(x, (h - y) / 2, 1, y);
    }
  }
  const esc_ = d.escala || [];                      // curva del zoom: ver de un vistazo dónde entra la cámara
  if (esc_.length > 1 || (esc_[0] && esc_[0][1] !== 1)) {
    c.strokeStyle = '#f2c14e'; c.lineWidth = 1.5; c.beginPath();
    for (let x = 0; x <= w; x += 2) {
      const s = Linea.escala(esc_, x / S.zoom), y = h - 3 - Math.min(1, (s - 1) / 0.6) * (h - 8);
      x ? c.lineTo(x, y) : c.moveTo(x, y);
    }
    c.stroke();
  }
}

$('#pistas-in').addEventListener('mousedown', e => {
  const x = e.clientX - $('#pistas-in').getBoundingClientRect().left;
  const asa = e.target.closest('.asa'), bl = e.target.closest('[data-tipo]');
  if (asa && bl) return arrastrarAsa(e, bl, asa.classList.contains('i') ? 'in' : 'out');
  if (e.target.closest('.marca-snd')) return arrastrarSonido(e, e.target.closest('.marca-snd'));
  if (bl) seleccionar(bl.dataset.tipo, bl.dataset.id);
  else if (e.target.closest('#p-video, #p-texto, #p-sonidos, #p-musica')) seleccionar(null);
  irA(segAx(x));
  if (e.target.closest('#regla')) {                 // arrastrar por la regla = scrub
    const mover = ev => irA(segAx(ev.clientX - $('#pistas-in').getBoundingClientRect().left));
    const soltar = () => { removeEventListener('mousemove', mover); removeEventListener('mouseup', soltar); };
    addEventListener('mousemove', mover); addEventListener('mouseup', soltar);
  }
});
function arrastrarAsa(e, bl, lado) {
  e.preventDefault(); e.stopPropagation();
  const t = S.P.tramos.find(x => x.id === bl.dataset.id); if (!t) return;
  seleccionar('tramos', t.id);
  const x0 = e.clientX, v0 = t[lado];
  S.arrastre = { tipo: 'asa' };
  const mover = ev => {
    const nv = Math.max(0, v0 + (ev.clientX - x0) / S.zoom);
    const largo = lado === 'in' ? t.out - nv : nv - t.in;
    if (largo < 2 / FPS) return;
    bl.style.width = largo * S.zoom + 'px';
    S.arrastre.valor = r3(nv);
    if (lado === 'in') { ponerFuente(activo, t.medio); buscarVideo(activo, nv); } else { ponerFuente(activo, t.medio); buscarVideo(activo, nv - 1 / FPS); }
  };
  const soltar = () => {
    removeEventListener('mousemove', mover); removeEventListener('mouseup', soltar);
    const v = S.arrastre.valor; S.arrastre = null;
    if (v != null) op('recortar', { id: t.id, [lado]: v }, `recortó ${lado === 'in' ? 'la entrada' : 'la salida'} de ${t.id}`);
    else if (S.pendiente) { const p = S.pendiente; S.pendiente = null; aplicarProyecto(p.proyecto, p.cambiados, p.autor); }
  };
  addEventListener('mousemove', mover); addEventListener('mouseup', soltar);
}
function arrastrarSonido(e, el) {
  e.preventDefault();
  const s = S.P.sonidos.find(x => x.id === el.dataset.id); if (!s) return;
  seleccionar('sonidos', s.id);
  const x0 = e.clientX; S.arrastre = { tipo: 'snd' };
  const mover = ev => { const t = Math.max(0, s.t + (ev.clientX - x0) / S.zoom); el.style.left = t * S.zoom + 'px'; S.arrastre.t = r3(t); };
  const soltar = () => {
    removeEventListener('mousemove', mover); removeEventListener('mouseup', soltar);
    const t = S.arrastre.t; S.arrastre = null;
    if (t != null) op('cambiar', { tipo: 'sonidos', id: s.id, campos: { t } }, `movió ${s.nombre} a ${t.toFixed(2)} s`);
    else irA(s.t);
  };
  addEventListener('mousemove', mover); addEventListener('mouseup', soltar);
}
$('#zoom-linea').addEventListener('input', e => { S.zoom = +e.target.value; pintarLinea(); });
$('#pistas').addEventListener('wheel', e => {
  if (e.ctrlKey) { e.preventDefault(); S.zoom = Math.max(20, Math.min(400, S.zoom * (e.deltaY < 0 ? 1.15 : 0.87))); $('#zoom-linea').value = S.zoom; pintarLinea(); }
  else if (!e.shiftKey && Math.abs(e.deltaY) > Math.abs(e.deltaX)) { e.preventDefault(); $('#pistas').scrollLeft += e.deltaY; }
}, { passive: false });

// ---------------------------------------------------------------- transcripción (edición por texto)
function clavesDe() {
  const set = new Set();
  for (const g of (S.P.subtitulos || {}).grupos || []) {
    if (g.p0 == null) continue;
    const n = s => (s || '').split(/\s+/).filter(Boolean).length;
    const a = g.p0 + n(g.antes);
    for (let i = a; i < a + n(g.clave); i++) set.add(g.medio + ':' + i);
  }
  return set;
}
function pintarTranscripcion() {
  const cont = $('#transcripcion'), claves = clavesDe();
  const props = (S.P.descartes || []).filter(d => d.estado === 'propuesto');
  let h = '';
  for (const [k, m] of Object.entries(S.P.medios || {})) {
    const ws = Linea.palabrasEstado(S.P, k, S.palabras[k]);
    h += `<div class="medio">${esc(k)} · ${ws.length} palabras</div>`;
    if (!ws.length) h += '<div class="tenue">Sin transcripción todavía (Medios → Transcribir).</div>';
    for (const w of ws) {
      const mid = (w.start + w.end) / 2;
      const cls = ['w', w.vivo ? '' : 'cortada', props.some(d => d.medio === k && mid >= d.a && mid <= d.b) ? 'propuesta' : '',
        claves.has(k + ':' + w.i) ? 'clave' : '', S.selPal && S.selPal.m === k && w.i >= S.selPal.a && w.i <= S.selPal.b ? 'sel' : ''].filter(Boolean).join(' ');
      h += `<span class="${cls}" data-m="${esc(k)}" data-i="${w.i}" title="${w.start.toFixed(2)} s">${esc(w.palabra)}</span> `;
    }
  }
  cont.innerHTML = h;
  S.palActual = null;
  const haySel = !!S.selPal;
  $('#b-cortar-sel').disabled = $('#b-restaurar-sel').disabled = $('#b-texto-sel').disabled = !haySel;
}
$('#transcripcion').addEventListener('click', e => {
  const el = e.target.closest('.w'); if (!el) return;
  const m = el.dataset.m, i = +el.dataset.i;
  if (e.shiftKey && S.selPal && S.selPal.m === m) {
    S.selPal = { m, a: Math.min(S.selPal.ancla, i), b: Math.max(S.selPal.ancla, i), ancla: S.selPal.ancla };
  } else {
    S.selPal = { m, a: i, b: i, ancla: i };
    const w = S.palabras[m][i], te = Linea.aEditado(S.ts, m, w.start);
    if (te != null) irA(te + 0.001);
  }
  pintarTranscripcion();
});
$('#transcripcion').addEventListener('dblclick', e => {
  const el = e.target.closest('.w'); if (!el) return;
  const m = el.dataset.m, i = +el.dataset.i, viejo = S.palabras[m][i].palabra;
  const nuevo = prompt('Corregir palabra:', viejo);
  if (nuevo && nuevo.trim() && nuevo.trim() !== viejo) op('palabra', { medio: m, i, texto: nuevo.trim() }, `corrigió «${viejo}» → «${nuevo.trim()}»`);
});
function rangoSel() {
  const { m, a, b } = S.selPal, ws = S.palabras[m];
  const ini = a > 0 ? (ws[a - 1].end + ws[a].start) / 2 : Math.max(0, ws[a].start - 0.1);
  const fin = b + 1 < ws.length ? (ws[b].end + ws[b + 1].start) / 2 : ws[b].end + 0.15;
  return { medio: m, a: r3(ini), b: r3(fin), txt: ws.slice(a, b + 1).map(w => w.palabra).join(' ') };
}
$('#b-cortar-sel').onclick = () => { const r = rangoSel(); op('cortar', r, `cortó “${r.txt}”`); S.selPal = null; };
$('#b-restaurar-sel').onclick = () => { const r = rangoSel(); op('restaurar', r, `restauró “${r.txt}”`); S.selPal = null; };
$('#b-texto-sel').onclick = () => {
  const { m, a, b } = S.selPal, txt = S.palabras[m].slice(a, b + 1).map(w => w.palabra).join(' ');
  op('agregar', { tipo: 'grupos', obj: { medio: m, p0: a, p1: b, antes: '', clave: txt, despues: '', x: Math.round(S.P.ancho / 2), y_clave: Math.round(S.P.alto * 0.6), alin: 'centro', tam_clave: 118 } }, `subtítulo “${txt}”`);
  S.selPal = null;
};
function marcarPalabra(t) {
  const vs = S.vivas;
  let lo = 0, hi = vs.length - 1, hit = null;
  while (lo <= hi) { const mid = (lo + hi) >> 1; if (vs[mid].e0 <= t) { hit = vs[mid]; lo = mid + 1; } else hi = mid - 1; }
  const clave = hit && t <= hit.e1 + 0.15 ? hit.m + ':' + hit.i : null;
  if (clave === S.palActual) return;
  if (S.palActual) { const [m, i] = S.palActual.split(':'); const el = $(`#transcripcion .w[data-m="${CSS.escape(m)}"][data-i="${i}"]`); if (el) el.classList.remove('actual'); }
  S.palActual = clave;
  if (clave) {
    const [m, i] = clave.split(':'); const el = $(`#transcripcion .w[data-m="${CSS.escape(m)}"][data-i="${i}"]`);
    if (el) { el.classList.add('actual'); if (S.play) el.scrollIntoView({ block: 'nearest' }); }
  }
}

// ---------------------------------------------------------------- propuestas de corte (revisión humana)
function pintarPropuestas() {
  const ds = S.P.descartes || [];
  $('#n-prop').textContent = ds.filter(d => d.estado === 'propuesto').length || '';
  const orden = { propuesto: 0, aprobado: 1, rechazado: 2 };
  $('#propuestas').innerHTML = ds.length ? [...ds].sort((a, b) => orden[a.estado] - orden[b.estado] || a.a - b.a).map(d => `
    <div class="prop ${d.estado}" data-id="${esc(d.id)}">
      <div class="t">${esc(d.medio)} · ${d.a.toFixed(2)}–${d.b.toFixed(2)} s (${(d.b - d.a).toFixed(2)} s)${d.confianza != null ? ' · confianza ' + Math.round(d.confianza * 100) + ' %' : ''} · ${d.estado}</div>
      <div class="m">${esc(d.motivo)}</div>
      <div class="fila">${d.estado !== 'aprobado' ? `<button data-acc="aprobar">✓ Cortar</button>` : ''}${d.estado !== 'rechazado' ? `<button data-acc="rechazar">✗ ${d.estado === 'aprobado' ? 'Devolver' : 'Dejar'}</button>` : ''}<button data-acc="ir">Ir</button></div>
    </div>`).join('') : '<div class="tenue">Sin propuestas. Medios → Analizar.</div>';
}
$('#propuestas').addEventListener('click', e => {
  const b = e.target.closest('button[data-acc]'); if (!b) return;
  const id = b.closest('.prop').dataset.id, d = S.P.descartes.find(x => x.id === id);
  if (b.dataset.acc === 'ir') {
    const cerca = S.ts.filter(x => x.medio === d.medio).reduce((best, x) => { const dist = Math.min(Math.abs(x.out - d.a), Math.abs(x.in - d.a)); return !best || dist < best.dist ? { x, dist } : best; }, null);
    if (cerca) irA(Math.abs(cerca.x.out - d.a) < Math.abs(cerca.x.in - d.a) ? cerca.x.e_out - 0.8 : cerca.x.e_in);
    return;
  }
  op(b.dataset.acc, { id }, `${b.dataset.acc === 'aprobar' ? 'aprobó' : 'rechazó'}: ${d.motivo}`);
});
$('#b-aprobar-todas').onclick = () => op('aprobar_todas', {}, 'aprobó todas las propuestas');
$('#b-proponer').onclick = () => trabajo('analizar', { solo: 'cortes' });

// ---------------------------------------------------------------- medios
function pintarMedios() {
  const ms = Object.entries(S.P.medios || {});
  $('#medios').innerHTML = ms.map(([k, m]) => `
    <div class="medio-card" data-id="medio:${esc(k)}">
      <div class="nombre">${esc(k)}</div>
      <div class="tenue">${esc(m.archivo)}</div>
      <div class="estado-pasos">${(m.dur || 0).toFixed(1)} s · ${m.w}x${m.h}${m.hdr ? ' · HDR→SDR' : ''} · proxy ${m.proxy ? '✓' : '…'} · ${(m.palabras || []).length} palabras · visión ${m.caras ? '✓' : '—'}</div>
      <div class="fila">
        <button data-trab="transcribir" data-m="${esc(k)}">Transcribir</button>
        <button data-trab="analizar" data-m="${esc(k)}">Analizar</button>
        <button data-trab="agrupar" data-m="${esc(k)}">Subtítulos</button>
      </div>
    </div>`).join('') || '<div class="tenue">Ningún medio todavía.</div>';
}
$('#medios').addEventListener('click', e => { const b = e.target.closest('[data-trab]'); if (b) trabajo(b.dataset.trab, { medio: b.dataset.m }); });
$('#b-importar').onclick = () => { const r = $('#ruta-medio').value.trim(); if (r) { trabajo('importar', { archivo: r }); $('#ruta-medio').value = ''; } };
const zona = $('#soltar');
['dragenter', 'dragover'].forEach(t => zona.addEventListener(t, e => { e.preventDefault(); zona.classList.add('encima'); }));
['dragleave', 'drop'].forEach(t => zona.addEventListener(t, e => { e.preventDefault(); zona.classList.remove('encima'); }));
zona.addEventListener('drop', async e => {
  const f = e.dataTransfer.files[0]; if (!f) return;
  aviso(`subiendo ${f.name}…`);
  const r = await fetch(`/api/p/${S.nombre}/subir?nombre=${encodeURIComponent(f.name)}`, { method: 'POST', body: f });
  if (!r.ok) aviso('no se pudo subir', 'error');
});

// ---------------------------------------------------------------- banco de sonidos
async function cargarBanco() {
  S.banco = await api('/api/banco');
  $('#banco').innerHTML = S.banco.map(n => `<div class="snd"><button data-oir="${n}">▶</button><span>${n}</span><button data-poner="${n}">＋</button></div>`).join('');
}
$('#banco').addEventListener('click', async e => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.oir) { const c = ctxAudio(); await c.resume(); sonar(await bufer(`/banco/${b.dataset.oir}.wav`), c.currentTime, 0, -6); }
  if (b.dataset.poner) op('agregar', { tipo: 'sonidos', obj: { nombre: b.dataset.poner, t: r3(S.T), db: -8 } }, `sonido ${b.dataset.poner} en ${S.T.toFixed(2)} s`);
});

// ---------------------------------------------------------------- inspector
const campo = (et, html) => `<label class="campo"><span>${et}</span>${html}</label>`;
const num = (k, v, paso = 0.01, extra = '') => `<input type="number" data-k="${k}" value="${v ?? ''}" step="${paso}" ${extra}>`;
const PRESETS = {
  'Fijo 1,0': () => [[0, 1, '']],
  'Empuje 1→1,2': () => [[0, 1, ''], [0.6, 1.2, 'out']],
  'Asentar 1,06→1': () => [[0, 1.06, ''], [0.4, 1, 'out']],
  'Punch-in 1,3': () => [[0, 1.3, ''], [0.35, 1.22, 'out']],
  'Cerrado 1,15': () => [[0, 1.15, '']],
  'Ken Burns': d => [[0, 1, ''], [r3(d.out - d.in - 1 / FPS), 1.06, 'lineal']],
};
function pintarInspector() {
  const ins = $('#inspector'), s = S.sel, x = buscarSel();
  if (!S.P) { ins.innerHTML = ''; return; }
  if (s && s.tipo === 'tramos' && x) {
    const d = S.ts.find(t => t.id === x.id);
    const kf = (x.escala || [[0, 1, '']]).map((e, i) => `<tr><td>${num('', e[0], 0.01, `data-kf="${i}" data-c="0"`)}</td><td>${num('', e[1], 0.01, `data-kf="${i}" data-c="1"`)}</td>
      <td><select data-kf="${i}" data-c="2">${['', 'corte', 'out', 'inout', 'lineal'].map(c => `<option ${c === (e[2] || '') ? 'selected' : ''} value="${c}">${c || '(inicio)'}</option>`).join('')}</select></td>
      <td><button data-kf-borrar="${i}" ${i === 0 ? 'disabled' : ''}>✕</button></td></tr>`).join('');
    ins.innerHTML = `<h3>Tramo ${esc(x.id)}</h3>
      <div class="tenue">En la edición: ${Linea.fmt(d.e_in)} – ${Linea.fmt(d.e_out)} (${(d.e_out - d.e_in).toFixed(2)} s)</div>
      ${campo('Entrada (s)', num('in', x.in))}${campo('Salida (s)', num('out', x.out))}
      ${campo('Transición', `<select data-k="transicion"><option value="">corte seco</option><option value="flash" ${x.transicion === 'flash' ? 'selected' : ''}>flash blanco (2 f)</option></select>`)}
      <hr><b>Cámara</b>
      ${campo('Foco X / Y', `<span class="fila" style="margin:0">${num('fx', (x.foco || [0.5, 0.5])[0])}${num('fy', (x.foco || [0.5, 0.5])[1])}<button id="b-elegir-foco">Elegir en el visor</button></span>`)}
      <table><tr class="tenue"><td>t (s)</td><td>escala</td><td>curva</td><td></td></tr>${kf}</table>
      <div class="fila"><button id="b-kf-mas">＋ punto en el cabezal</button></div>
      <div class="fila presets">${Object.keys(PRESETS).map(p => `<button data-preset="${p}">${p}</button>`).join('')}</div>
      <hr><div class="fila"><button id="b-tr-izq">← Mover</button><button id="b-tr-der">Mover →</button><span class="flex"></span><button class="peligro" id="b-tr-borrar">Borrar tramo</button></div>`;
    return;
  }
  if (s && s.tipo === 'grupos' && x) {
    const g = S.gs.find(y => y.id === x.id) || x;
    ins.innerHTML = `<h3>Subtítulo ${esc(x.id)}</h3>
      <div class="tenue">${g.v0 != null ? `Visible ${Linea.fmt(g.v0)} – ${Linea.fmt(g.v1)}` : ''}${x.p0 != null ? ` · palabras ${x.p0}–${x.p1}` : ''}</div>
      ${campo('Antes', `<input data-k="antes" value="${esc(x.antes)}">`)}
      ${campo('Clave', `<input data-k="clave" value="${esc(x.clave)}">`)}
      ${campo('Después', `<input data-k="despues" value="${esc(x.despues)}">`)}
      <hr>${campo('Centro X (px)', num('x', x.x, 1))}${campo('Clave Y (px)', num('y_clave', x.y_clave, 1))}
      ${campo('Tamaño clave', num('tam_clave', x.tam_clave || 118, 1))}
      ${campo('Alinear', `<select data-k="alin">${['centro', 'izq', 'der'].map(a => `<option ${a === (x.alin || 'centro') ? 'selected' : ''}>${a}</option>`).join('')}</select>`)}
      ${campo('Píldora', `<input type="checkbox" data-k="pildora" ${x.pildora ? 'checked' : ''}>`)}
      ${campo('Halo oscuro', `<input type="checkbox" data-k="halo" ${x.halo ? 'checked' : ''}>`)}
      <div class="ayuda">Arrástralo en el visor para moverlo.</div>
      <hr><div class="fila"><span class="flex"></span><button class="peligro" id="b-g-borrar">Borrar subtítulo</button></div>`;
    return;
  }
  if (s && s.tipo === 'sonidos' && x) {
    ins.innerHTML = `<h3>Sonido ${esc(x.id)}</h3>
      ${campo('Efecto', `<select data-k="nombre">${S.banco.map(n => `<option ${n === x.nombre ? 'selected' : ''}>${n}</option>`).join('')}</select>`)}
      ${campo('Instante (s)', num('t', x.t))}${campo('Volumen (dB)', num('db', x.db ?? 0, 0.5))}
      <div class="fila"><button id="b-oir">▶ Escuchar</button><span class="flex"></span><button class="peligro" id="b-s-borrar">Borrar sonido</button></div>`;
    return;
  }
  const P = S.P, m = P.musica;
  ins.innerHTML = `<h3>${esc(P.nombre)}</h3>
    <div class="tenue">${P.formato} ${P.ancho}x${P.alto} · ${S.dur.toFixed(2)} s · ${S.ts.length} tramos · ${S.gs.length} subtítulos</div>
    <hr><b>Música</b>
    ${m ? `${campo('Archivo', `<input data-mk="archivo" value="${esc(m.archivo)}">`)}${campo('Volumen (dB)', `<input type="number" step="0.5" data-mk="db" value="${m.db}">`)}${campo('Empieza (s)', `<input type="number" step="0.01" data-mk="desde" value="${m.desde || 0}">`)}
      <div class="fila"><button id="b-quitar-musica" class="peligro">Quitar música</button></div>` : '<div class="tenue">Sin música.</div>'}
    <div class="fila">${campo('BPM', '<input type="number" id="bpm" value="109" step="1">')}</div>
    <div class="fila"><button id="b-generar-musica">Generar música original</button><span class="tenue">(sintetizada, sin copyright)</span></div>
    <hr><b>Edición automática</b> <span class="tenue">(la IA propone; tú revisas)</span>
    <div class="fila"><button data-auto="camara">Cámara y flashes</button><button data-auto="colocar">Colocar subtítulos</button></div>
    <hr><b>Máster</b>${campo('Sonoridad (LUFS)', `<input type="number" step="0.5" data-pk="maestro.lufs" value="${(P.maestro || {}).lufs ?? -15}">`)}
    <div id="exportes"></div>`;
}
$('#inspector').addEventListener('change', e => {
  const el = e.target, s = S.sel, x = buscarSel();
  const val = el.type === 'checkbox' ? el.checked : el.type === 'number' ? parseFloat(el.value) : el.value;
  if (el.dataset.mk) return op('fijar', { campo: 'musica', valor: { ...S.P.musica, [el.dataset.mk]: val } }, `música: ${el.dataset.mk} = ${val}`);
  if (el.dataset.pk) return op('fijar', { campo: el.dataset.pk, valor: val }, `${el.dataset.pk} = ${val}`);
  if (!s || !x) return;
  if (s.tipo === 'tramos') {
    if (el.dataset.kf != null) {
      const esc_ = JSON.parse(JSON.stringify(x.escala || [[0, 1, '']]));
      esc_[+el.dataset.kf][+el.dataset.c] = el.dataset.c === '2' ? val : val;
      esc_.sort((a, b) => a[0] - b[0]);
      return op('cambiar', { tipo: 'tramos', id: x.id, campos: { escala: esc_, camara_manual: true } }, `zoom de ${x.id}`);
    }
    const k = el.dataset.k;
    if (k === 'in' || k === 'out') return op('recortar', { id: x.id, [k]: val }, `recortó ${x.id}`);
    if (k === 'fx' || k === 'fy') { const f = [...(x.foco || [0.5, 0.5])]; f[k === 'fx' ? 0 : 1] = val; return op('cambiar', { tipo: 'tramos', id: x.id, campos: { foco: f, foco_manual: true } }, `foco de ${x.id}`); }
    if (k === 'transicion') return op('cambiar', { tipo: 'tramos', id: x.id, campos: { transicion: val || null } }, `transición de ${x.id}: ${val || 'corte seco'}`);
  }
  if (s.tipo === 'grupos' && el.dataset.k) return op('cambiar', { tipo: 'grupos', id: x.id, campos: { [el.dataset.k]: val } }, `subtítulo “${x.clave}”: ${el.dataset.k}`);
  if (s.tipo === 'sonidos' && el.dataset.k) return op('cambiar', { tipo: 'sonidos', id: x.id, campos: { [el.dataset.k]: val } }, `sonido ${x.nombre}: ${el.dataset.k}`);
});
$('#inspector').addEventListener('click', async e => {
  const b = e.target.closest('button'); if (!b) return;
  const x = buscarSel();
  if (b.id === 'b-elegir-foco') { S.eligiendoFoco = true; $('#lienzo').classList.add('eligiendo'); mostrar(S.T); aviso('Haz clic en el visor donde debe apuntar el zoom'); return; }
  if (b.dataset.preset && x) return op('cambiar', { tipo: 'tramos', id: x.id, campos: { escala: PRESETS[b.dataset.preset](x), camara_manual: true } }, `zoom “${b.dataset.preset}” en ${x.id}`);
  if (b.id === 'b-kf-mas' && x) {
    const d = S.ts.find(t => t.id === x.id), tr = r3(Math.max(0, Math.min(S.T - d.e_in, d.e_out - d.e_in)));
    const esc_ = [...(x.escala || [[0, 1, '']]), [tr, r3(Linea.escala(x.escala, tr)), 'out']].sort((a, c) => a[0] - c[0]);
    return op('cambiar', { tipo: 'tramos', id: x.id, campos: { escala: esc_, camara_manual: true } }, `punto de zoom en ${x.id}`);
  }
  if (b.dataset.kfBorrar && x) { const esc_ = x.escala.filter((_, i) => i !== +b.dataset.kfBorrar); return op('cambiar', { tipo: 'tramos', id: x.id, campos: { escala: esc_, camara_manual: true } }, `zoom de ${x.id}`); }
  if (b.id === 'b-tr-izq' || b.id === 'b-tr-der') { const k = S.P.tramos.findIndex(t => t.id === x.id); return op('mover', { id: x.id, a: k + (b.id === 'b-tr-izq' ? -1 : 1) }, `movió ${x.id}`); }
  if (b.id === 'b-tr-borrar' || b.id === 'b-g-borrar' || b.id === 'b-s-borrar') return borrarSel();
  if (b.id === 'b-oir' && x) { const c = ctxAudio(); await c.resume(); sonar(await bufer(`/banco/${x.nombre}.wav`), c.currentTime, 0, x.db); return; }
  if (b.id === 'b-quitar-musica') return op('fijar', { campo: 'musica', valor: null }, 'quitó la música');
  if (b.id === 'b-generar-musica') return trabajo('musica', { bpm: +$('#bpm').value || 109 });
  if (b.dataset.auto) return trabajo(b.dataset.auto, {});
});
function borrarSel() {
  const s = S.sel, x = buscarSel(); if (!s || !x) return;
  if (s.tipo === 'musica') return op('fijar', { campo: 'musica', valor: null }, 'quitó la música');
  op('borrar', { tipo: s.tipo, id: x.id }, `borró ${s.tipo === 'tramos' ? 'el tramo' : s.tipo === 'grupos' ? 'el subtítulo' : 'el sonido'} ${x.id}`);
  seleccionar(null);
}

// ---------------------------------------------------------------- IA, actividad y trabajos
function ponerIA(e) {
  const chat = $('#chat'), d = document.createElement('div');
  if (e.clase === 'inicio') { $('#ia-punto').className = 'punto trabajando'; d.className = 'msg tu'; d.textContent = e.texto; }
  else if (e.clase === 'texto') { d.className = 'msg ia'; d.textContent = e.texto; }
  else if (e.clase === 'herramienta') { d.className = 'msg herr'; d.textContent = '› ' + e.texto; d.title = e.texto; }
  else if (e.clase === 'error' || (e.clase === 'resultado' && e.texto)) { d.className = 'msg error'; d.textContent = e.texto; }
  else if (e.clase === 'fin') { $('#ia-punto').className = 'punto apagado'; return; }
  else return;
  chat.appendChild(d); chat.scrollTop = chat.scrollHeight;
}
function ponerActividad(a) {
  const el = document.createElement('div'), h = new Date(a.t);
  el.className = 'act';
  el.innerHTML = `<span class="h">${h.toLocaleTimeString('es', { hour: '2-digit', minute: '2-digit', second: '2-digit' })}</span><span class="a ${esc(a.autor)}">${esc(a.autor)}</span>${esc(a.nota)}`;
  const act = $('#actividad'); act.appendChild(el); act.scrollTop = act.scrollHeight;
}
function ponerTrabajo(e) {
  const st = $('#estado-trabajo');
  if (e.estado === 'corriendo') st.textContent = `${e.trabajo}${e.linea ? ': ' + e.linea.slice(0, 80) : '…'}`;
  else {
    st.textContent = '';
    aviso(`${e.trabajo}: ${e.estado === 'ok' ? 'listo' : 'falló'}${e.ultima && e.ultima.length ? ' — ' + e.ultima[e.ultima.length - 1] : ''}`, e.estado === 'ok' ? '' : 'error');
    if (e.trabajo === 'exportar' && e.estado === 'ok') {
      const ruta = (e.ultima || []).map(l => (l.match(/(\/\S+\.mp4)/) || [])[1]).filter(Boolean).pop();
      if (ruta) ponerActividad({ t: new Date().toISOString(), autor: 'Estudio', nota: `exportado → ${ruta}` });
    }
  }
}
async function enviarIA(txt) {
  txt = (txt || $('#msg').value).trim(); if (!txt) return;
  const s = S.sel, x = buscarSel();
  const seleccion = s && x ? `${s.tipo}/${x.id || ''}${s.tipo === 'grupos' ? ' “' + x.clave + '”' : ''}` : '';
  $$('#der .pestanas button')[1].click();
  try { await api(`/api/p/${S.nombre}/ia`, { mensaje: txt, t: S.T, seleccion }); $('#msg').value = ''; }
  catch (e) { aviso(e.message, 'error'); }
}
$('#b-enviar').onclick = () => enviarIA();
$('#msg').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) enviarIA(); });
$('#b-parar-ia').onclick = () => api(`/api/p/${S.nombre}/ia/parar`, {});
$('#b-nueva-ia').onclick = async () => { await api(`/api/p/${S.nombre}/ia/nueva`, {}); $('#chat').innerHTML = ''; aviso('Conversación nueva'); };
$$('.atajos button').forEach(b => { b.onclick = () => enviarIA(b.dataset.ia); });

// ---------------------------------------------------------------- barra, pestañas y teclado
$$('.pestanas').forEach(nav => nav.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  const panel = nav.parentElement;
  nav.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  panel.querySelectorAll(':scope > section').forEach(s => s.classList.toggle('on', s.dataset.panel === b.dataset.p));
}));
$('#sel-proyecto').onchange = e => abrirProyecto(e.target.value);
$('#b-nuevo').onclick = async () => {
  const n = prompt('Nombre del proyecto (letras, números, - y _):'); if (!n) return;
  const f = confirm('¿Vertical 9:16 (reel)? Cancelar = horizontal 16:9') ? 'vertical' : 'horizontal';
  try { await api('/api/proyectos', { nombre: n, formato: f }); cargarProyectos(n); } catch (e) { aviso(e.message, 'error'); }
};
$('#b-deshacer').onclick = () => api(`/api/p/${S.nombre}/deshacer`, {}).catch(e => aviso(e.message, 'error'));
$('#b-rehacer').onclick = () => api(`/api/p/${S.nombre}/rehacer`, {}).catch(e => aviso(e.message, 'error'));
$('#b-exportar').onclick = () => { trabajo('exportar', {}); aviso('Exportando por CPU… el progreso sale arriba'); };
$('#b-play').onclick = () => (S.play ? pausar() : reproducir());
$('#b-inicio').onclick = () => irA(0);
$('#b-dividir').onclick = () => op('dividir', { t: r3(S.T) }, `dividió en ${S.T.toFixed(2)} s`);
$('#b-borrar').onclick = borrarSel;
$('#c-segura').onchange = e => $('#zona-segura').classList.toggle('on', e.target.checked);
$('#c-subs').onchange = e => $('#capa-subs').classList.toggle('oculta', !e.target.checked);
addEventListener('keydown', e => {
  if (e.target.closest('input, textarea, select')) return;
  const k = e.key;
  if (k === ' ') { e.preventDefault(); S.play ? pausar() : reproducir(); }
  else if (k === 'ArrowLeft' || k === 'ArrowRight') { e.preventDefault(); irA(S.T + (k === 'ArrowLeft' ? -1 : 1) * (e.shiftKey ? 1 : 1 / FPS)); }
  else if (k === 'Home') irA(0);
  else if (k === 'End') irA(S.dur);
  else if (k === 's' || k === 'S') $('#b-dividir').click();
  else if (k === 'Delete' || k === 'Backspace') { if (S.selPal) $('#b-cortar-sel').click(); else borrarSel(); }
  else if ((e.ctrlKey || e.metaKey) && (k === 'z' || k === 'Z')) { e.preventDefault(); (e.shiftKey ? $('#b-rehacer') : $('#b-deshacer')).click(); }
  else if ((e.ctrlKey || e.metaKey) && k === 'y') { e.preventDefault(); $('#b-rehacer').click(); }
  else if (k === 'Escape') { S.selPal = null; S.eligiendoFoco = false; $('#lienzo').classList.remove('eligiendo'); seleccionar(null); pintarTranscripcion(); }
});

cargarBanco().catch(() => {});
cargarProyectos().catch(e => aviso(e.message, 'error'));
