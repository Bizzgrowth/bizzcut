// Respuesta de la prueba en «Probar» armada con datos reales: precio y paquete del catálogo de Serena, las franjas libres
// del sábado en la mañana que devuelve la agenda de la IA (la misma consulta del agente) y el mensaje fijo de la seña.
// Uso: node texto_prueba.mjs serena_franjas.json  → JSON {cliente, respuestas:[...], franjas:[...]}
import { readFileSync } from 'node:fs';
const d = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const hora = (iso) => { const [h, m] = iso.slice(11, 16).split(':').map(Number); return `${h > 12 ? h - 12 : h}:${String(m).padStart(2, '0')} ${h < 12 ? 'a. m.' : 'p. m.'}`; };
const man = (d.franjas ?? []).filter((f) => Number(f.inicio.slice(11, 13)) < 12);
if (!man.length) { console.error('sin franjas libres el sábado en la mañana'); process.exit(1); }
const elegidas = man.length <= 3 ? man : [man[0], man[Math.floor(man.length / 2)], man[man.length - 1]];
const lista = elegidas.map((f) => hora(f.inicio));
const y = lista.length === 1 ? lista[0] : `${lista.slice(0, -1).join(', ')} o a las ${lista.at(-1)}`;
const dia = Number(man[0].inicio.slice(8, 10));
const respuestas = [
  `¡Hola! Con gusto. El masaje relajante dura 60 minutos y cuesta $150.000 (el paquete de 4 sale en $540.000). Este sábado ${dia} en la mañana tengo libre a las ${y} ¿Cuál te queda mejor?`,
  'Para apartar tu cita pedimos una seña de $40.000, que se descuenta del valor del servicio. Puedes transferir a la cuenta de ahorros de Serena Spa (cuenta 612-480733-25) y enviarme aquí la foto del comprobante.',
];
console.log(JSON.stringify({ cliente: 'Quiero un masaje relajante el sábado en la mañana', respuestas, franjas: man.map((f) => f.inicio) }));
