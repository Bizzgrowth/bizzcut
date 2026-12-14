// Servicios externos que el repo espera y NO trae, con datos ficticios para la grabación (no se toca el repo):
//  · :3102  Bitácora de obra (la lee la pantalla «Obras» del panel: /api/obras/1/tablero y /fotos/<archivo>)
//  · :4299  Transcripción (whisper, /v1/audio/transcriptions) y modelo (/v1/chat/completions) del cotizador por nota
//           de voz: no hay clave de DeepSeek en este equipo, así que el «modelo» devuelve el borrador que la IA arma con
//           la lista de precios (solo códigos y cantidades; precios, IVA, totales, orden y PDF los calcula el CRM real).
// Escucha solo en la IP del anfitrión para Docker (host-gateway). Uso: node servicios_demo.mjs [ip]
import { createServer } from 'node:http';
import { readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const IP = process.argv[2] || '172.17.0.1';
const FOTOS = join(dirname(fileURLToPath(import.meta.url)), 'fotos');

// ---------------------------------------------------------------- bitácora
const dia = (d) => {
  const f = new Date(Date.now() - 5 * 3600e3 + d * 86400e3); // Quito, UTC-5
  return f.toISOString().slice(0, 10);
};
const hora = (d, h, m) => `${dia(d)}T${String(h + 5).padStart(2, '0')}:${String(m).padStart(2, '0')}:00Z`;
const foto = (a) => ({ url: `/fotos/${a}`, archivo: a });

function tablero() {
  const partes = [
    {
      id: 41, fecha: dia(0), creado_en: hora(0, 16, 8), remitente: 'maestro',
      transcripcion: null,
      resumen: 'Se terminó el tarrajeo del segundo piso, pero la falta de cemento obligó a detener los trabajos a media tarde; mañana se inician las instalaciones eléctricas del segundo piso.',
      datos: {
        actividades: [
          { descripcion: 'Tarrajeo de muros del segundo piso terminado', etapa: 'Mampostería y tarrajeo' },
          { descripcion: 'Instalaciones eléctricas del segundo piso previstas para mañana', etapa: 'Instalaciones' },
        ],
        avance_etapas: [{ clave: 'mamposteria', porcentaje: 92 }],
        personal: { total: 6, detalle: [{ rol: 'albañil', cantidad: 3 }, { rol: 'ayudante', cantidad: 2 }, { rol: 'maestro', cantidad: 1 }] },
        materiales_usados: [{ material: 'Cemento', cantidad: '18 sacos' }, { material: 'Arena fina', cantidad: '2 m³' }],
        materiales_faltantes: [{ material: 'Cemento', detalle: 'Quedan 2 sacos; se necesitan 20 para terminar el tarrajeo exterior.' }],
      },
      fotos: [foto('tarrajeo.jpg'), foto('bloques.jpg'), foto('silo.jpg')],
    },
    {
      id: 40, fecha: dia(-1), creado_en: hora(-1, 17, 2), remitente: 'maestro', transcripcion: null,
      resumen: 'Tarrajeo del segundo piso al 80 %.',
      datos: { actividades: [{ descripcion: 'Tarrajeo de muros del segundo piso, lado norte', etapa: 'Mampostería y tarrajeo' }], personal: { total: 6 } },
      fotos: [foto('fachada.jpg')],
    },
    {
      id: 39, fecha: dia(-2), creado_en: hora(-2, 16, 40), remitente: 'maestro', transcripcion: null,
      resumen: 'Tablero eléctrico del primer piso armado.',
      datos: { actividades: [{ descripcion: 'Tablero eléctrico del primer piso armado y probado', etapa: 'Instalaciones' }], personal: { total: 5 } },
      fotos: [foto('tablero.jpg')],
    },
    {
      id: 38, fecha: dia(-3), creado_en: hora(-3, 16, 15), remitente: 'maestro', transcripcion: null,
      resumen: 'Tomacorrientes del primer piso.',
      datos: { actividades: [{ descripcion: 'Cajas y tomacorrientes del primer piso colocados', etapa: 'Instalaciones' }], personal: { total: 4 } },
      fotos: [foto('tomacorriente.jpg')],
    },
    {
      id: 37, fecha: dia(-5), creado_en: hora(-5, 17, 30), remitente: 'maestro', transcripcion: null,
      resumen: 'Impermeabilización de la losa.',
      datos: { actividades: [{ descripcion: 'Impermeabilización de la losa del segundo piso', etapa: 'Estructura' }], personal: { total: 5 } },
      fotos: [foto('losa.jpg')],
    },
    {
      id: 36, fecha: dia(-7), creado_en: hora(-7, 16, 50), remitente: 'maestro', transcripcion: null,
      resumen: 'Cubierta.',
      datos: { actividades: [{ descripcion: 'Estructura de la cubierta terminada', etapa: 'Estructura' }], personal: { total: 6 } },
      fotos: [foto('cubierta.jpg')],
    },
    {
      id: 35, fecha: dia(-9), creado_en: hora(-9, 16, 5), remitente: 'maestro', transcripcion: null,
      resumen: 'Encofrado de vigas.',
      datos: { actividades: [{ descripcion: 'Encofrado de vigas del segundo piso', etapa: 'Estructura' }], personal: { total: 6 } },
      fotos: [foto('encofrado.jpg')],
    },
    {
      id: 34, fecha: dia(-11), creado_en: hora(-11, 11, 20), remitente: 'residente', transcripcion: null,
      resumen: 'Visita del residente.',
      datos: { actividades: [{ descripcion: 'Visita de control del residente: estructura aprobada' }], personal: { total: 6 } },
      fotos: [foto('visita.jpg')],
    },
  ];
  return {
    obra: {
      nombre: 'Casa Los Pinos – 2 pisos', cliente: 'Familia Rivera', ubicacion: 'Calle Los Pinos 245, Urb. Santa Rosa',
      maestro: 'Julio Quispe', residente: 'Ing. Andrea Salazar', fecha_fin: '2027-02-26',
    },
    avanceGlobal: 70,
    avanceEsperadoGlobal: 71,
    etapas: [
      { clave: 'cimentacion', nombre: 'Cimentación', inicio_plan: '2026-09-07', fin_plan: '2026-09-30', avance: 100, esperado: 100, estado: 'terminada' },
      { clave: 'estructura', nombre: 'Estructura', inicio_plan: '2026-10-01', fin_plan: '2026-11-15', avance: 100, esperado: 100, estado: 'terminada' },
      { clave: 'mamposteria', nombre: 'Mampostería y tarrajeo', inicio_plan: '2026-11-10', fin_plan: '2026-12-20', avance: 92, esperado: 88, estado: 'en_curso' },
      { clave: 'instalaciones', nombre: 'Instalaciones', inicio_plan: '2026-11-25', fin_plan: '2027-01-10', avance: 45, esperado: 69, estado: 'atrasada' },
      { clave: 'acabados', nombre: 'Acabados', inicio_plan: '2027-01-05', fin_plan: '2027-02-20', avance: 0, esperado: 0, estado: 'por_empezar' },
    ],
    partes,
    alertas: [
      { id: 7, parte_id: 41, titulo: 'Falta cemento', detalle: 'Quedan 2 sacos y se necesitan 20 para terminar el tarrajeo exterior. Se detuvo el trabajo a media tarde.', estado: 'abierta', severidad: 'alta', creado_en: hora(0, 16, 8) },
    ],
  };
}

// ---------------------------------------------------------------- cotizador (transcripción y borrador)
const TRANSCRIPCION =
  'Baño de la señora Gabriela López, en Cumbayá. Mide dos por dos y medio, con altura de dos veinte. Se cambia todo el piso y el azulejo de las paredes hasta el techo, el inodoro y la ducha. En la ducha hay que impermeabilizar y poner rejilla nueva. También quiere plafón nuevo.';

const P = (codigo, cantidad, nota = '') => ({ codigo, cantidad, nota });
const BASE = [
  P('G01', 1), P('G02', 5), P('G03', 18), P('G04', 1), P('A01', 5), P('A03', 2), P('P01', 6), P('P02', 6),
  P('P03', 20), P('P04', 20), P('H05', 1), P('H06', 1), P('S02', 1), P('S07', 1), P('G06', 1),
];
const MEDIDAS = ['Piso: 2,0 × 2,5 = 5,00 m²', 'Muros: (2,0 + 2,5) × 2 × 2,20 − puerta 0,80 × 2,20 = 18,04 m²', 'Ducha: 0,9 × 1,2 = 1,08 m² (impermeabilización con remate en muro)'];
function borrador(segundo) {
  const b = {
    cliente: { nombre: 'Gabriela López', telefono: '' },
    obra: { titulo: 'Remodelación de baño', ubicacion: 'Cumbayá' },
    medidas_entendidas: MEDIDAS,
    partidas: segundo ? [...BASE.slice(0, 12), P('S01', 1, 'gama media'), P('S02', 1), P('S06', 1, 'monomando'), P('S07', 1), P('T01', 5), P('G06', 1)] : BASE,
    pendientes_de_precio: [],
    supuestos: ['Se conserva el lavamanos y su grifería.', 'Porcelanato y cerámica de gama media.', 'Desperdicio del 10 % incluido en el suministro.'],
    preguntas: segundo ? [] : ['¿Quién pone el WC y la regadera, ustedes o la clienta?', '¿Cuántos metros cuadrados tiene el plafón?'],
    respuesta: segundo ? 'Listo, agregué el WC y la regadera de gama media y el plafón de 5 m². Ya no quedan preguntas.' : 'Armé el borrador del baño de la Sra. López. Me faltan dos datos para cerrarlo.',
  };
  return b;
}

createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  const json = (o, s = 200) => { res.writeHead(s, { 'content-type': 'application/json; charset=utf-8' }); res.end(JSON.stringify(o)); };
  if (req.socket.localPort === 3102) {
    if (/^\/api\/obras\/1\/tablero\/?$/.test(u.pathname)) return json(tablero());
    const m = /^\/fotos\/([\w.-]+\.jpg)$/.exec(u.pathname);
    if (m && existsSync(join(FOTOS, m[1]))) { res.writeHead(200, { 'content-type': 'image/jpeg' }); return res.end(readFileSync(join(FOTOS, m[1]))); }
    if (u.pathname === '/') { res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' }); return res.end('<h1>Bitácora de obra</h1>'); }
    return json({ error: 'no' }, 404);
  }
  let cuerpo = '';
  req.on('data', (c) => (cuerpo += c));
  req.on('end', () => {
    if (u.pathname.endsWith('/audio/transcriptions')) return json({ text: TRANSCRIPCION });
    if (u.pathname.endsWith('/chat/completions')) {
      const segundo = cuerpo.includes('BORRADOR ACTUAL');
      return json({ id: 'demo', object: 'chat.completion', choices: [{ index: 0, finish_reason: 'stop', message: { role: 'assistant', content: JSON.stringify(borrador(segundo)) } }] });
    }
    json({ error: 'no' }, 404);
  });
}).listen(3102, IP).on('listening', () => console.log(`bitácora ${IP}:3102`));

createServer((req, res) => {
  // mismo manejador: se distingue por el puerto local
  let cuerpo = '';
  const u = new URL(req.url, 'http://x');
  const json = (o, s = 200) => { res.writeHead(s, { 'content-type': 'application/json; charset=utf-8' }); res.end(JSON.stringify(o)); };
  req.on('data', (c) => (cuerpo += c));
  req.on('end', () => {
    if (u.pathname.endsWith('/audio/transcriptions')) return json({ text: TRANSCRIPCION });
    if (u.pathname.endsWith('/chat/completions')) {
      const segundo = cuerpo.includes('BORRADOR ACTUAL');
      return json({ id: 'demo', object: 'chat.completion', choices: [{ index: 0, finish_reason: 'stop', message: { role: 'assistant', content: JSON.stringify(borrador(segundo)) } }] });
    }
    json({ error: 'no' }, 404);
  });
}).listen(4299, IP).on('listening', () => console.log(`cotizador ${IP}:4299`));
