#!/usr/bin/env node
// CLI del Estudio: así controla la IA el editor (cada cambio pasa por el servidor y se ve en vivo en el navegador).
//
//   node cli.js <proyecto> ver                         resumen: tramos, subtítulos, sonidos, propuestas
//   node cli.js <proyecto> palabras [desde] [hasta]    transcripción con índices, tiempos de fuente y si está cortada
//   node cli.js <proyecto> nota "texto"                cuenta en el panel de actividad lo que vas a hacer
//   node cli.js <proyecto> cortar <a> <b> [medio]      quita [a, b] s de la FUENTE
//   node cli.js <proyecto> restaurar <a> <b> [medio]
//   node cli.js <proyecto> dividir <t>                 parte el tramo en el instante EDITADO t
//   node cli.js <proyecto> aprobar <id|todas> | rechazar <id>
//   node cli.js <proyecto> zoom <tramo> '[[0,1.06,""],[0.4,1,"out"]]'
//   node cli.js <proyecto> foco <tramo> <x> <y>        punto (0–1) hacia el que se hace el zoom
//   node cli.js <proyecto> flash <tramo> on|off
//   node cli.js <proyecto> sonido <nombre> <t> [db]    efecto del banco en el instante editado t
//   node cli.js <proyecto> texto <grupo> '{"clave":"…","y_clave":1180}'
//   node cli.js <proyecto> musica <ruta.wav> [db]      (o "quitar")
//   node cli.js <proyecto> palabra <i> "texto" [medio]  corrige una palabra mal oída (y su subtítulo)
//   node cli.js <proyecto> op <operación> '<json>'     cualquier operación de ops.js
//   node cli.js <proyecto> trabajo <tipo> ['<json>']   importar|transcribir|analizar|agrupar|colocar|camara|exportar|musica|foto
//   node cli.js <proyecto> foto <t>                    fotograma de la edición en t → ruta .jpg (para mirarlo con Read)
//   node cli.js <proyecto> deshacer | rehacer
// Opciones: --nota "por qué" (sale en la actividad), --autor IA|Claude|tú
const L = require('./web/linea.js');

const URL_ = process.env.ESTUDIO_URL || 'http://127.0.0.1:4800';
let argv = process.argv.slice(2);
const opcion = (n, d) => { const i = argv.indexOf('--' + n); if (i < 0) return d; const v = argv[i + 1]; argv.splice(i, 2); return v; };
const NOTA = opcion('nota');
const AUTOR = opcion('autor', 'IA');
const [P, CMD, ...A] = argv;

async function api(ruta, cuerpo) {
  let r;
  try {
    r = await fetch(URL_ + ruta, cuerpo === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(cuerpo) });
  } catch { throw new Error(`el servidor del Estudio no responde en ${URL_}: arráncalo con  node estudio/servidor.js`); }
  const j = await r.json();
  if (!r.ok) throw new Error(j.error || r.statusText);
  return j;
}
const op = (nombre, args, nota) => api(`/api/p/${P}/op`, { op: nombre, args, autor: AUTOR, nota: NOTA || nota });
const num = v => { const x = parseFloat(v); if (Number.isNaN(x)) throw new Error(`número no válido: ${v}`); return x; };
const r2 = v => (v == null ? '—' : v.toFixed(2));

async function ver() {
  const p = await api(`/api/p/${P}`);
  const pal = Object.fromEntries(Object.entries(p.medios || {}).map(([k, m]) => [k, m.palabras || []]));
  const ts = L.tramos(p), gs = L.grupos(p, pal);
  console.log(`${p.nombre} · ${p.formato} ${p.ancho}x${p.alto} · ${L.duracion(p).toFixed(2)} s · v${p._version}`);
  for (const [k, m] of Object.entries(p.medios || {}))
    console.log(`medio ${k}: ${m.archivo} · ${r2(m.dur)} s · ${m.w}x${m.h}${m.hdr ? ' HDR' : ''} · ${(m.palabras || []).length} palabras · proxy ${m.proxy ? 'sí' : 'no'}`);
  console.log('\nTRAMOS (e = tiempo editado, src = fuente)');
  for (const d of ts) {
    const txt = (pal[d.medio] || []).filter(w => (w.start + w.end) / 2 >= d.in && (w.start + w.end) / 2 <= d.out).map(w => w.palabra).join(' ');
    console.log(`  ${d.id.padEnd(4)} e ${r2(d.e_in)}–${r2(d.e_out)}  src ${d.medio} ${r2(d.in)}–${r2(d.out)}  zoom ${JSON.stringify(d.escala || [])}  foco ${JSON.stringify(d.foco)}${d.transicion ? '  [' + d.transicion + ']' : ''}\n        “${txt.slice(0, 110)}”`);
  }
  console.log('\nSUBTÍTULOS (v = visible en la edición)');
  for (const g of gs) console.log(`  ${g.id.padEnd(4)} v ${r2(g.v0)}–${r2(g.v1)}  ${g.antes ? g.antes + ' ' : ''}[${g.clave}]${g.despues ? ' ' + g.despues : ''}  x ${g.x ?? '—'} y_clave ${g.y_clave ?? '—'} ${g.alin || ''}${g.pildora ? ' píldora' : ''}${g.halo ? ' halo' : ''}`);
  console.log('\nSONIDOS');
  for (const s of p.sonidos || []) console.log(`  ${s.id.padEnd(4)} ${r2(s.t)} s  ${s.nombre}  ${s.db ?? 0} dB`);
  if (p.musica) console.log(`\nMÚSICA ${p.musica.archivo} · ${p.musica.db} dB`);
  const pend = (p.descartes || []).filter(d => d.estado === 'propuesto');
  console.log(`\nPROPUESTAS DE CORTE: ${pend.length} pendientes de ${(p.descartes || []).length}`);
  for (const d of pend) console.log(`  ${d.id.padEnd(4)} ${d.medio} ${r2(d.a)}–${r2(d.b)} (${(d.b - d.a).toFixed(2)} s) conf ${d.confianza ?? '—'}  ${d.motivo}`);
}

async function palabras(desde = 0, hasta = 1e9) {
  const p = await api(`/api/p/${P}`);
  for (const [k, m] of Object.entries(p.medios || {})) {
    console.log(`medio ${k}  (i  fuente  [editado]  palabra; ✂ = cortada)`);
    for (const w of L.palabrasEstado(p, k, m.palabras || []))
      if (w.start >= desde && w.start <= hasta) console.log(`  ${String(w.i).padStart(4)}  ${w.start.toFixed(2)}–${w.end.toFixed(2)}  ${w.vivo ? '[' + w.e.toFixed(2) + ']' : '   ✂  '}  ${w.palabra}`);
  }
}

(async () => {
  if (!P || !CMD) { console.log(require('fs').readFileSync(__filename, 'utf8').split('\n').filter(l => l.startsWith('//')).slice(1, 23).map(l => l.slice(3)).join('\n')); return; }
  const p = () => api(`/api/p/${P}`);
  switch (CMD) {
    case 'ver': return ver();
    case 'palabras': return palabras(A[0] ? num(A[0]) : 0, A[1] ? num(A[1]) : 1e9);
    case 'nota': await api(`/api/p/${P}/nota`, { autor: AUTOR, nota: A.join(' ') }); return;
    case 'cortar': console.log(await op('cortar', { a: num(A[0]), b: num(A[1]), medio: A[2] }, `cortó ${A[0]}–${A[1]} s`)); return;
    case 'restaurar': console.log(await op('restaurar', { a: num(A[0]), b: num(A[1]), medio: A[2] }, `restauró ${A[0]}–${A[1]} s`)); return;
    case 'dividir': console.log(await op('dividir', { t: num(A[0]) }, `dividió en ${A[0]} s`)); return;
    case 'aprobar': console.log(A[0] === 'todas' ? await op('aprobar_todas', {}, 'aprobó todas las propuestas') : await op('aprobar', { id: A[0] }, `aprobó ${A[0]}`)); return;
    case 'rechazar': console.log(await op('rechazar', { id: A[0] }, `rechazó ${A[0]}`)); return;
    case 'zoom': console.log(await op('cambiar', { tipo: 'tramos', id: A[0], campos: { escala: JSON.parse(A[1]), camara_manual: true } }, `zoom de ${A[0]}`)); return;
    case 'foco': console.log(await op('cambiar', { tipo: 'tramos', id: A[0], campos: { foco: [num(A[1]), num(A[2])], foco_manual: true } }, `foco de ${A[0]}`)); return;
    case 'flash': console.log(await op('cambiar', { tipo: 'tramos', id: A[0], campos: { transicion: A[1] === 'off' ? null : 'flash' } }, `flash ${A[1]} en ${A[0]}`)); return;
    case 'sonido': console.log(await op('agregar', { tipo: 'sonidos', obj: { nombre: A[0], t: num(A[1]), db: A[2] ? num(A[2]) : -8 } }, `sonido ${A[0]} en ${A[1]} s`)); return;
    case 'texto': console.log(await op('cambiar', { tipo: 'grupos', id: A[0], campos: JSON.parse(A[1]) }, `editó el subtítulo ${A[0]}`)); return;
    case 'musica': console.log(await op('fijar', { campo: 'musica', valor: A[0] === 'quitar' ? null : { archivo: require('path').resolve(A[0]), db: A[1] ? num(A[1]) : -15, desde: 0 } }, A[0] === 'quitar' ? 'quitó la música' : 'puso música')); return;
    case 'palabra': console.log(await op('palabra', { i: parseInt(A[0], 10), texto: A[1], medio: A[2] }, `corrigió la palabra ${A[0]} → «${A[1]}»`)); return;
    case 'op': console.log(await op(A[0], A[1] ? JSON.parse(A[1]) : {}, A[0])); return;
    case 'trabajo': case 'foto': {
      const [tipo, args] = CMD === 'foto' ? ['foto', { t: num(A[0]) }] : [A[0], A[1] ? JSON.parse(A[1]) : {}];
      const r = await api(`/api/p/${P}/trabajo`, { tipo, args, autor: AUTOR, esperar: true });
      console.log(r.log.join('\n'));
      if (r.estado !== 'ok') process.exit(1);
      return;
    }
    case 'deshacer': case 'rehacer': console.log(await api(`/api/p/${P}/${CMD}`, {})); return;
    case 'json': console.log(JSON.stringify(await p(), null, 1)); return;
    default: throw new Error(`comando desconocido: ${CMD}`);
  }
})().catch(e => { console.error('✗ ' + e.message); process.exit(1); });
