const SERVICIOS = [
  ['SERMRE', 'Masaje relajante', 'Masajes', 'Masaje de cuerpo completo con aceites tibios y presión suave para soltar el estrés. 60 minutos.', 150000, 4, 540000, 60, false, 0, ['masaje relajante', 'masaje', 'relajante', 'masaje de relajacion'], 'Una vez al mes, o cada 15 días en temporadas de estrés'],
  ['SERMDE', 'Masaje descontracturante', 'Masajes', 'Masaje de presión firme en espalda, cuello y hombros para aliviar contracturas. 60 minutos.', 170000, 4, 610000, 60, false, 0, ['descontracturante', 'contractura', 'masaje terapeutico', 'espalda'], 'Cada 2 a 3 semanas mientras haya tensión'],
  ['SERMPI', 'Masaje con piedras calientes', 'Masajes', 'Masaje relajante con piedras volcánicas tibias que relajan la musculatura en profundidad. 75 minutos.', 190000, null, null, 75, false, 0, ['piedras calientes', 'piedras', 'hot stones'], 'Sesión única o mensual'],
  ['SERDRL', 'Drenaje linfático manual', 'Masajes', 'Técnica suave y rítmica que ayuda a reducir la retención de líquidos. 60 minutos.', 140000, 6, 760000, 60, false, 0, ['drenaje', 'drenaje linfatico', 'retencion de liquidos'], 'Paquete de 6 a 10 sesiones, 2 por semana'],
  ['SERFLI', 'Limpieza facial profunda', 'Faciales', 'Limpieza con vapor, extracción, exfoliación y mascarilla según tu tipo de piel. 75 minutos.', 160000, 4, 560000, 75, false, 1, ['limpieza facial', 'limpieza', 'puntos negros', 'facial'], 'Una vez al mes'],
  ['SERFHI', 'Facial hidratante', 'Faciales', 'Hidratación profunda con sérum de ácido hialurónico y masaje facial. 60 minutos.', 135000, 5, 600000, 60, false, 1, ['facial hidratante', 'hidratacion', 'acido hialuronico', 'piel seca'], 'Cada 3 a 4 semanas'],
  ['SERFAN', 'Facial antiedad', 'Faciales', 'Radiofrecuencia facial para estimular colágeno y mejorar la firmeza. 60 minutos.', 210000, 4, 760000, 60, false, 1, ['antiedad', 'radiofrecuencia', 'arrugas', 'firmeza'], '4 sesiones, una cada 15 días'],
  ['SERMAN', 'Manicure tradicional', 'Manos y pies', 'Limado, cutícula, hidratación y esmaltado tradicional. 45 minutos.', 35000, null, null, 45, false, 2, ['manicure', 'unas', 'manos'], 'Cada 1 a 2 semanas'],
  ['SERMSE', 'Manicure semipermanente', 'Manos y pies', 'Manicure con esmalte semipermanente de larga duración. 60 minutos.', 55000, null, null, 60, false, 2, ['semipermanente', 'gel', 'manicure en gel'], 'Cada 2 a 3 semanas'],
  ['SERPED', 'Pedicure spa', 'Manos y pies', 'Baño de pies con sales, exfoliación, cutícula, masaje y esmaltado. 60 minutos.', 60000, null, null, 60, false, 2, ['pedicure', 'pies', 'pedicura'], 'Cada 3 a 4 semanas'],
  ['SERCEX', 'Exfoliación corporal con sales', 'Corporales', 'Exfoliación de cuerpo completo con sales marinas y aceite de almendras. 45 minutos.', 110000, null, null, 45, false, 0, ['exfoliacion', 'exfoliacion corporal', 'sales'], 'Una vez al mes'],
  ['SERCCH', 'Envoltura de chocolate', 'Corporales', 'Envoltura corporal hidratante de cacao con masaje de cuero cabelludo. 60 minutos.', 140000, null, null, 60, false, 0, ['chocolate', 'envoltura', 'chocolaterapia'], 'Sesión única'],
  ['SERRIT', 'Ritual Serena: masaje + facial', 'Rituales', 'Masaje relajante de 60 minutos y facial hidratante, con té de la casa. 2 horas.', 290000, null, null, 120, false, 0, ['ritual', 'ritual serena', 'masaje y facial', 'combo'], 'Ideal para regalar'],
  ['SERPAR', 'Día de spa en pareja', 'Rituales', 'Masaje relajante para dos en cabina doble, exfoliación de pies y copa de vino. 2 horas.', 520000, null, null, 120, false, 0, ['pareja', 'spa en pareja', 'para dos', 'aniversario'], 'Ideal para aniversarios y regalos'],
];

const CUIDADOS = {
  Masajes: 'Llega 10 minutos antes, evita comidas pesadas 2 horas antes y toma bastante agua después del masaje.',
  Faciales: 'Ven sin maquillaje. Evita exfoliantes y sol directo 3 días antes y después; usa protector solar.',
  'Manos y pies': 'Ven con las uñas sin esmalte o avísanos para retirarlo. El semipermanente dura de 2 a 3 semanas.',
  Corporales: 'No te depiles ni tomes sol 24 horas antes; después hidrata la piel y evita el sol 2 días.',
  Rituales: 'Llega 15 minutos antes para tu té de bienvenida y evita comidas pesadas 2 horas antes.',
};

const PROFESIONALES = [
  // [nombre, color, horario: [diaSemana, desde, hasta][]]
  ['Valeria Montoya · Masoterapeuta', '#475569', [[1, '09:00', '19:00'], [2, '09:00', '19:00'], [3, '09:00', '19:00'], [4, '09:00', '19:00'], [5, '09:00', '19:00'], [6, '08:00', '14:00']]],
  ['Daniela Cárdenas · Cosmetóloga', '#9A5B13', [[1, '10:00', '19:00'], [2, '10:00', '19:00'], [3, '10:00', '19:00'], [4, '10:00', '19:00'], [5, '10:00', '19:00'], [6, '08:00', '14:00']]],
  ['Juliana Pérez · Manicurista', '#6B7F99', [[1, '09:00', '18:00'], [2, '09:00', '18:00'], [3, '09:00', '18:00'], [4, '09:00', '18:00'], [5, '09:00', '18:00'], [6, '08:00', '14:00']]],
];

// [nombres, primerApellido, segundoApellido, documento, teléfono, canal, nota]
const CLIENTAS = [
  ['Laura', 'Mejía', 'Arango', '1030405001', '3900002201', 'instagram', 'Paquete de 4 masajes relajantes; prefiere sábados en la mañana.'],
  ['Andrés', 'Castaño', 'Ruiz', '1030405002', '3900002202', 'whatsapp', 'Masaje descontracturante cada 15 días. Trabaja sentado todo el día.'],
  ['Paula', 'Restrepo', 'Vélez', '1030405003', '3900002203', 'whatsapp', 'Paquete de faciales hidratantes; piel seca.'],
  ['Natalia', 'Suárez', 'Botero', '1030405004', '3900002204', 'referido', 'Llegó recomendada por Paula Restrepo.'],
  ['Carolina', 'Gaviria', 'Mora', '1030405005', '3900002205', 'instagram', 'Manicure semipermanente cada tres semanas.'],
  ['Mónica', 'Salazar', 'Duque', '1030405006', '3900002206', 'whatsapp', 'Drenaje linfático, paquete de 6.'],
  ['Felipe', 'Ocampo', 'Rendón', '1030405007', '3900002207', 'instagram', 'Regaló un día de spa en pareja por su aniversario.'],
  ['Juliana', 'Ramírez', 'Correa', '1030405008', '3900002208', 'facebook', 'Limpieza facial mensual.'],
  ['Sara', 'Londoño', 'Zapata', '1030405009', '3900002209', 'instagram', 'Le encanta el masaje con piedras calientes.'],
  ['Alejandra', 'Pineda', 'Toro', '1030405010', '3900002210', 'whatsapp', 'Pedicure spa y manicure tradicional.'],
  ['Diana', 'Cifuentes', 'Lara', '1030405011', '3900002211', 'referido', 'Facial antiedad, va en la segunda sesión.'],
  ['Marcela', 'Giraldo', 'Hoyos', '1030405012', '3900002212', 'whatsapp', 'Última visita en septiembre (ritual Serena). Candidata a volver.'],
  ['Catalina', 'Uribe', 'Franco', '1030405013', '3900002213', 'instagram', 'Paquete de masajes cortado en la sesión 2 (octubre).'],
  ['Daniel', 'Herrera', 'Montes', '1030405014', '3900002214', 'whatsapp', 'Masaje relajante ocasional.'],
  ['Valentina', 'Cardona', 'Ríos', '1030405015', '3900002215', 'instagram', 'Exfoliación corporal antes de vacaciones.'],
];

// Pipeline (orden de etapas)
const ETAPAS = [
  { nombre: 'Consulta', color: '#8C7B9E' },
  { nombre: 'Seña pendiente', color: '#B5835A' },
  { nombre: 'Reserva confirmada', color: '#4F6F5E' },
  { nombre: 'Atendida', color: '#5B7C99' },
  { nombre: 'Paquete en curso', color: '#8FA89A' },
  { nombre: 'No reservó', color: '#8A8F98', resultado: 'perdido' },
];
// [nombre, teléfono, canal, nota, utmOrigen, campaña, etapa]
const LEADS = [
  ['Isabel Quintero Paz', '3900002301', 'instagram', 'Preguntó por el día de spa en pareja a las 22:40.', 'instagram', 'navidad-serena', 0],
  ['Tatiana Rojas Lozano', '3900002302', 'whatsapp', 'Quiere un masaje relajante antes de Navidad.', 'organico', null, 0],
  ['Melissa Arias Peña', '3900002303', 'instagram', 'Preguntó precio del ritual Serena para regalar.', 'instagram', 'navidad-serena', 0],
  ['Camilo Duarte Vega', '3900002304', 'whatsapp', 'Consulta por masaje descontracturante para la espalda.', 'facebook', null, 0],
  ['Lina Marín Ospina', '3900002305', 'whatsapp', 'Apartó sábado para piedras calientes; seña pendiente.', 'instagram', 'navidad-serena', 1],
  ['Verónica Soto Prieto', '3900002306', 'instagram', 'Facial antiedad; seña pendiente.', 'instagram', null, 1],
  ['Ana María Bustos Gil', '3900002307', 'facebook', 'Envió comprobante de la seña; recepción lo valida.', 'facebook', null, 1],
  ['Gabriela Torres Niño', '3900002308', 'whatsapp', 'Seña pagada; limpieza facial el martes.', 'organico', null, 2],
  ['Luisa Fernanda Rey', '3900002309', 'referido', 'Seña pagada; drenaje el jueves.', 'referido', null, 2],
  ['Juana Valencia Mesa', '3900002310', 'whatsapp', 'Atendida: masaje relajante.', 'organico', null, 3],
  ['Sofía Acosta Becerra', '3900002311', 'instagram', 'Atendida; se le ofreció el paquete de 4 masajes.', 'instagram', null, 3],
  ['Mariana Cuervo Sierra', '3900002312', 'whatsapp', 'Compró paquete de faciales hidratantes; va en el 2.', 'organico', null, 4],
  ['Daniela Rueda Patiño', '3900002313', 'instagram', 'Paquete de drenaje, sesión 3 de 6.', 'instagram', 'navidad-serena', 4],
  ['Renata Bernal Ochoa', '3900002314', 'facebook', 'No respondió después de recibir el precio.', 'facebook', null, 5],
];

// Semana: [díasDesdeLunes, hora, clienta, profesional, código servicio, estado]  (negativo = semana pasada)
const CITAS = [
  // semana pasada (atendidas)
  [-7, '09:00', 0, 0, 'SERMRE', 'asistio'], [-7, '11:00', 2, 1, 'SERFHI', 'asistio'], [-6, '10:00', 4, 2, 'SERMSE', 'asistio'],
  [-6, '15:00', 1, 0, 'SERMDE', 'asistio'], [-5, '10:30', 10, 1, 'SERFAN', 'asistio'], [-5, '16:00', 5, 0, 'SERDRL', 'asistio'],
  [-4, '11:00', 8, 0, 'SERMPI', 'no_asistio'], [-3, '10:00', 9, 2, 'SERPED', 'asistio'], [-3, '14:30', 7, 1, 'SERFLI', 'asistio'],
  [-2, '09:00', 14, 0, 'SERCEX', 'asistio'],
  // esta semana
  [0, '09:00', 0, 0, 'SERMRE', 'confirmada_local'], [0, '10:30', 4, 2, 'SERMSE', 'confirmada_local'], [0, '11:00', 1, 0, 'SERMDE', 'confirmada_local'],
  [0, '15:00', 9, 2, 'SERPED', 'confirmada_local'], [0, '17:00', 13, 0, 'SERMRE', 'propuesta'],
  [1, '10:00', 7, 1, 'SERFLI', 'confirmada_local'], [1, '11:00', 5, 0, 'SERDRL', 'confirmada_local'], [1, '14:00', 10, 1, 'SERFAN', 'confirmada_local'],
  [1, '16:00', 3, 2, 'SERMAN', 'propuesta'],
  [2, '10:30', 2, 1, 'SERFHI', 'confirmada_local'], [2, '11:00', 8, 0, 'SERMPI', 'confirmada_local'], [2, '15:00', 11, 0, 'SERRIT', 'propuesta'],
  [3, '10:00', 5, 0, 'SERDRL', 'confirmada_local'], [3, '12:00', 14, 0, 'SERCEX', 'confirmada_local'], [3, '15:30', 12, 0, 'SERMRE', 'propuesta'],
  [4, '09:00', 6, 0, 'SERPAR', 'confirmada_local'], [4, '11:00', 3, 1, 'SERFLI', 'confirmada_local'], [4, '14:30', 4, 2, 'SERMSE', 'propuesta'],
  [4, '16:00', 7, 2, 'SERPED', 'confirmada_local'],
  [5, '08:00', 1, 0, 'SERMDE', 'confirmada_local'], [5, '10:00', 8, 0, 'SERMPI', 'confirmada_local'], [5, '13:00', 2, 1, 'SERFHI', 'confirmada_local'],
  [4, '17:00', 9, 2, 'SERPED', 'propuesta'], [5, '12:30', 0, 0, 'SERMRE', 'confirmada_local'],
];
