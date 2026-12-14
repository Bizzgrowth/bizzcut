// Operaciones sobre un proyecto del Estudio. Única implementación: la usan el servidor (para la interfaz y el CLI)
// y nadie más escribe proyecto.json. Cada operación recibe una copia del proyecto, la modifica y devuelve los ids tocados.
const L = require('./web/linea.js');
const fs = require('fs'), path = require('path');
const BANCO = path.join(__dirname, '..', 'kit', 'sonido', 'banco');
function validarSonido(x) {
  if (x.nombre && !fs.existsSync(path.join(BANCO, x.nombre + '.wav')))
    throw new Error(`no existe el sonido «${x.nombre}» en kit/sonido/banco (mira la pestaña Sonidos)`);
  if (typeof x.t !== 'number' || x.t < 0) throw new Error('sonido: t debe ser un número ≥ 0');
}

const EPS = 0.02;
const TIPOS = ['tramos', 'grupos', 'sonidos', 'descartes'];
const PREF = { tramos: 't', grupos: 'g', sonidos: 's', descartes: 'd' };

const nuevoId = (p, tipo) => {
  const usados = new Set(lista(p, tipo).map(x => x.id));
  let n = lista(p, tipo).length + 1;
  while (usados.has(PREF[tipo] + n)) n++;
  return PREF[tipo] + n;
};
function lista(p, tipo) {
  if (tipo === 'grupos') { p.subtitulos = p.subtitulos || { grupos: [] }; p.subtitulos.grupos = p.subtitulos.grupos || []; return p.subtitulos.grupos; }
  p[tipo] = p[tipo] || [];
  return p[tipo];
}
const buscar = (p, tipo, id) => {
  const x = lista(p, tipo).find(x => x.id === id);
  if (!x) throw new Error(`no existe ${tipo}/${id}`);
  return x;
};
const r3 = v => Math.round(v * 1000) / 1000;

/** Escala de un tramo al que se le quitan dt segundos del principio. */
function desplazarEscala(esc, dt) {
  if (!esc || !esc.length || dt <= 0) return esc;
  const s0 = L.escala(esc, dt);
  return [[0, r3(s0), '']].concat(esc.filter(e => e[0] > dt + 1e-6).map(([t, s, c]) => [r3(t - dt), s, c]));
}
function cortarEscala(esc, largo) {
  if (!esc) return esc;
  return esc.filter((e, i) => i === 0 || e[0] < largo - 1e-6);
}

const OPS = {
  /** Quita [a, b] (s de la fuente) de la edición: parte, recorta o elimina los tramos que lo tocan. */
  cortar(p, { medio, a, b }) {
    if (!(b > a)) throw new Error('cortar: b debe ser mayor que a');
    medio = medio || Object.keys(p.medios || {})[0];
    const out = [], tocados = [];
    for (const t of p.tramos) {
      if (t.medio !== medio || t.out <= a + EPS || t.in >= b - EPS) { out.push(t); continue; }
      tocados.push(t.id);
      if (t.in >= a - EPS && t.out <= b + EPS) continue;                            // entero dentro: fuera
      if (t.in < a && t.out > b) {                                                   // lo contiene: se parte en dos
        const izq = { ...t, out: r3(a), escala: cortarEscala(t.escala, a - t.in) };
        const der = { ...t, id: nuevoId({ tramos: [...p.tramos, ...out] }, 'tramos'), in: r3(b), transicion: null,
          escala: [[0, r3(L.escala(t.escala, b - t.in)), '']] };
        out.push(izq, der); tocados.push(der.id); continue;
      }
      if (t.in < a) out.push({ ...t, out: r3(a), escala: cortarEscala(t.escala, a - t.in) });
      else out.push({ ...t, in: r3(b), escala: desplazarEscala(t.escala, b - t.in) });
    }
    p.tramos = out;
    return tocados;
  },

  /** Devuelve [a, b] (s de la fuente) a la edición, uniéndolo al tramo vecino si lo hay. */
  restaurar(p, { medio, a, b }) {
    medio = medio || Object.keys(p.medios || {})[0];
    OPS.cortar(p, { medio, a, b });                       // primero lo deja libre del todo, sin duplicar
    const ts = p.tramos;
    const prev = ts.findIndex(t => t.medio === medio && Math.abs(t.out - a) < 0.05);
    const sig = ts.findIndex(t => t.medio === medio && Math.abs(t.in - b) < 0.05);
    if (prev >= 0) {
      ts[prev].out = r3(b);
      if (sig >= 0 && sig === prev + 1) { ts[prev].out = ts[sig].out; ts.splice(sig, 1); }
      return [ts[prev].id];
    }
    if (sig >= 0) { ts[sig].escala = desplazarEscala(ts[sig].escala, 0); ts[sig].in = r3(a); return [ts[sig].id]; }
    const nuevo = { id: nuevoId(p, 'tramos'), medio, in: r3(a), out: r3(b), escala: [[0, 1, '']], foco: [0.5, 0.45], transicion: null };
    let pos = ts.findIndex(t => t.medio === medio && t.in > a);
    if (pos < 0) pos = ts.length;
    ts.splice(pos, 0, nuevo);
    return [nuevo.id];
  },

  /** Parte el tramo que suena en el instante editado t. */
  dividir(p, { t }) {
    const ts = L.tramos(p), d = L.tramoEn(ts, t);
    if (!d) throw new Error('dividir: no hay tramo en ese instante');
    const tr = t - d.e_in;
    if (tr < 2 / 30 || d.e_out - t < 2 / 30) throw new Error('dividir: demasiado cerca del borde del tramo');
    const t0 = p.tramos[d.k];
    const der = { ...t0, id: nuevoId(p, 'tramos'), in: r3(t0.in + tr), transicion: null, escala: desplazarEscala(t0.escala, tr) };
    t0.out = r3(t0.in + tr); t0.escala = cortarEscala(t0.escala, tr);
    p.tramos.splice(d.k + 1, 0, der);
    return [t0.id, der.id];
  },

  /** Recorta la entrada y/o la salida de un tramo (s de la fuente). */
  recortar(p, { id, in: i, out: o }) {
    const t = buscar(p, 'tramos', id);
    const dur = ((p.medios || {})[t.medio] || {}).dur || 1e9;
    if (i != null) { const ni = Math.max(0, Math.min(i, t.out - 2 / 30)); t.escala = desplazarEscala(t.escala, ni - t.in); t.in = r3(ni); }
    if (o != null) t.out = r3(Math.min(dur, Math.max(o, t.in + 2 / 30)));
    return [id];
  },

  mover(p, { id, a }) {
    const k = p.tramos.findIndex(t => t.id === id);
    if (k < 0) throw new Error(`no existe tramos/${id}`);
    const [t] = p.tramos.splice(k, 1);
    p.tramos.splice(Math.max(0, Math.min(a, p.tramos.length)), 0, t);
    return [id];
  },

  /** Cambia campos de un elemento (null borra el campo). */
  cambiar(p, { tipo, id, campos }) {
    const x = buscar(p, tipo, id);
    for (const [k, v] of Object.entries(campos || {})) { if (k === 'id') continue; if (v === null) delete x[k]; else x[k] = v; }
    if (tipo === 'tramos') { x.in = r3(x.in); x.out = r3(x.out); }
    if (tipo === 'sonidos') validarSonido(x);
    return [id];
  },

  agregar(p, { tipo, obj, pos }) {
    if (!TIPOS.includes(tipo)) throw new Error(`tipo desconocido: ${tipo}`);
    if (tipo === 'sonidos') validarSonido(obj);
    const x = { ...obj, id: obj.id && !lista(p, tipo).some(y => y.id === obj.id) ? obj.id : nuevoId(p, tipo) };
    const l = lista(p, tipo);
    if (pos != null) l.splice(pos, 0, x); else l.push(x);
    if (tipo === 'sonidos') l.sort((u, v) => u.t - v.t);
    return [x.id];
  },

  borrar(p, { tipo, id }) {
    const l = lista(p, tipo), k = l.findIndex(x => x.id === id);
    if (k < 0) throw new Error(`no existe ${tipo}/${id}`);
    l.splice(k, 1);
    return [id];
  },

  /** Propuesta de corte de la IA → se aplica (revisión humana: nada se corta solo). */
  aprobar(p, { id }) {
    const d = buscar(p, 'descartes', id);
    const tocados = OPS.cortar(p, { medio: d.medio, a: d.a, b: d.b });
    d.estado = 'aprobado';
    return [id, ...tocados];
  },
  rechazar(p, { id }) {
    const d = buscar(p, 'descartes', id);
    if (d.estado === 'aprobado') OPS.restaurar(p, { medio: d.medio, a: d.a, b: d.b });
    d.estado = 'rechazado';
    return [id];
  },
  aprobar_todas(p, { min_confianza = 0 } = {}) {
    const t = [];
    for (const d of lista(p, 'descartes')) if (d.estado === 'propuesto' && (d.confianza ?? 1) >= min_confianza) t.push(...OPS.aprobar(p, { id: d.id }));
    return t;
  },

  /** Corrige el texto de una palabra mal oída (los tiempos no cambian). Si es parte de un subtítulo, lo actualiza. */
  palabra(p, { medio, i, texto }) {
    medio = medio || Object.keys(p.medios || {})[0];
    const ws = (p.medios[medio] || {}).palabras || [];
    if (!ws[i]) throw new Error(`no existe la palabra ${i} en ${medio}`);
    const viejo = ws[i].palabra;
    ws[i].palabra = texto;
    const tocados = [`medio:${medio}`];
    for (const g of lista(p, 'grupos')) {
      if (g.medio !== medio || g.p0 == null || i < g.p0 || i > g.p1) continue;
      let j = g.p0;
      for (const k of ['antes', 'clave', 'despues']) {
        const toks = (g[k] || '').split(/\s+/).filter(Boolean);
        const pos = i - j;
        if (pos >= 0 && pos < toks.length && toks[pos] === viejo) { toks[pos] = texto; g[k] = toks.join(' '); tocados.push(g.id); }
        j += toks.length;
      }
    }
    return tocados;
  },

  /** Campos de primer nivel: musica, maestro, formato, nombre, subtitulos.estilo… (null borra). */
  fijar(p, { campo, valor }) {
    const partes = campo.split('.');
    let o = p;
    for (const k of partes.slice(0, -1)) o = o[k] = o[k] || {};
    const k = partes[partes.length - 1];
    if (valor === null) delete o[k]; else o[k] = valor;
    return [campo];
  },

  reemplazar(p, { proyecto }) {
    for (const k of Object.keys(p)) delete p[k];
    Object.assign(p, proyecto);
    return ['*'];
  },

  /** Varias operaciones como un solo paso (un solo deshacer). */
  lote(p, { ops }) {
    const t = [];
    for (const o of ops) t.push(...aplicar1(p, o.op, o.args || {}));
    return t;
  },
};

function aplicar1(p, op, args) {
  if (!OPS[op]) throw new Error(`operación desconocida: ${op}. Disponibles: ${Object.keys(OPS).join(', ')}`);
  p.tramos = p.tramos || [];
  return OPS[op](p, args);
}

/** Aplica sobre una copia; devuelve { proyecto, cambiados }. Lanza si la operación no es válida. */
function aplicar(proyecto, op, args) {
  const p = JSON.parse(JSON.stringify(proyecto));
  const cambiados = [...new Set(aplicar1(p, op, args || {}))];
  return { proyecto: p, cambiados };
}

module.exports = { aplicar, OPS: Object.keys(OPS) };
