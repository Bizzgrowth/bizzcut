// Transcripción y modelo del cotizador para la prueba de Pinturas Medina (no hay clave de modelo en este equipo).
// · /v1/audio/transcriptions: lo que dice la nota de voz del maestro (texto fijo).
// · /v1/chat/completions: el borrador que arma la IA con la lista de precios de Pinturas Medina: SOLO códigos y
//   cantidades (precios, IVA 19 %, totales, orden y PDF los calcula el CRM real con los precios cargados).
// Escucha solo en la IP del anfitrión para Docker. Uso: node servicios_medina.mjs [ip]
import { createServer } from 'node:http';
const IP = process.argv[2] || '172.17.0.1';

const TRANSCRIPCION =
  'Sala de cuatro por cinco, muros y techo, hay que resanar una pared que tiene fisuras. La altura es de dos cuarenta, tiene una puerta y una ventana grande. Es donde la señora Marcela Rojas, en Cedritos.';
const P = (codigo, cantidad, nota = '') => ({ codigo, cantidad, nota });
function borrador(segundo) {
  return {
    cliente: { nombre: 'Marcela Rojas', telefono: '' },
    obra: { titulo: 'Pintura de sala', ubicacion: 'Cedritos' },
    medidas_entendidas: segundo
      ? ['Techo: 4,0 × 5,0 = 20,00 m²', 'Muros: (4,0 + 5,0) × 2 × 2,40 = 43,20 m² − puerta 1,89 m² − ventana 2,40 m² = 38,91 m² → 39 m²', 'Pared a resanar: 5,0 × 2,40 = 12,00 m²']
      : ['Techo: 4,0 × 5,0 = 20,00 m²', 'Muros: (4,0 + 5,0) × 2 × 2,40 = 43,20 m² − puerta 0,90 × 2,10 = 41,31 m² → 42 m²', 'Pared a resanar: 5,0 × 2,40 = 12,00 m²'],
    partidas: segundo
      ? [P('PS01', 1), P('PS02', 59), P('PS03', 12, 'pared de 5 m con fisuras'), P('PT01', 20), P('PM02', 39, 'lavable premium'), P('GE01', 1)]
      : [P('PS01', 1), P('PS02', 62), P('PS03', 12, 'pared de 5 m con fisuras'), P('PT01', 20), P('PM01', 42), P('GE01', 1)],
    pendientes_de_precio: [],
    supuestos: ['Altura de 2,40 m; puerta de 0,90 × 2,10 m.', 'Se resana la pared de 5 m: fisuras superficiales, sin humedad.', 'Dos manos en muros y techo, colores de carta.'],
    preguntas: segundo ? [] : ['¿Los muros van en vinilo tipo 1 o en lavable premium?', '¿Cuánto mide la ventana, para descontarla?'],
    respuesta: segundo ? 'Listo: muros en lavable premium y descontada la ventana. Ya no quedan preguntas.' : 'Entendí: sala de 4 × 5 m en Cedritos, muros y techo a 2,40 m, resane de una pared con fisuras. Armé el borrador con tu lista de precios; me faltan dos datos para cerrarlo.',
  };
}
createServer((req, res) => {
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
