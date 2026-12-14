const VOZ0 = 0, DUR = 9.0;
const PAL = [[-38.233, -37.953, "Lo"], [-37.953, -37.893, "que"], [-37.893, -37.673, "vas"], [-37.673, -37.533, "a"], [-37.533, -37.373, "ver"], [-37.373, -37.113, "sirve"], [-37.113, -36.713, "para"], [-36.713, -36.173, "cualquier"], [-36.173, -35.773, "estudio"], [-35.773, -35.573, "que"], [-35.573, -35.353, "vive"], [-35.353, -34.813, "respondiendo"], [-34.813, -34.553, "la"], [-34.553, -34.253, "misma"], [-34.253, -33.773, "pregunta:"], [-33.513, -33.193, "«¿cómo"], [-33.193, -33.013, "va"], [-33.013, -32.793, "mi"], [-32.793, -32.513, "caso?»."], [-32.193, -31.913, "Vamos"], [-31.913, -31.713, "a"], [-31.713, -31.413, "instalar"], [-31.413, -30.833, "Bizzgrowth"], [-30.833, -30.313, "Abogados"], [-30.313, -29.993, "y"], [-29.993, -29.993, "a"], [-29.993, -29.513, "adaptarlo"], [-29.513, -29.253, "a"], [-29.253, -29.073, "otro"], [-29.073, -28.753, "tipo"], [-28.753, -28.533, "de"], [-28.533, -28.293, "estudio,"], [-27.993, -27.733, "todo"], [-27.733, -27.433, "con"], [-27.433, -27.173, "Claude"], [-27.173, -26.893, "Code."], [-26.513, -26.253, "Entramos"], [-26.253, -26.073, "a"], [-26.073, -25.833, "nuestro"], [-25.833, -25.453, "GitHub"], [-25.453, -25.153, "y"], [-25.153, -24.833, "copiamos"], [-24.833, -24.653, "la"], [-24.653, -24.353, "dirección"], [-24.353, -24.133, "del"], [-24.133, -23.493, "repositorio."], [-23.353, -23.133, "Lo"], [-23.133, -22.633, "clonamos"], [-22.633, -22.373, "y"], [-22.373, -22.053, "abrimos"], [-22.053, -21.853, "la"], [-21.853, -21.413, "carpeta"], [-21.413, -21.113, "en"], [-21.113, -20.913, "VS"], [-20.913, -20.593, "Code."], [-20.393, -20.233, "A"], [-20.233, -19.933, "Claude"], [-19.933, -19.753, "Code"], [-19.753, -19.533, "le"], [-19.533, -19.013, "pedimos:"], [-18.573, -18.453, "«Instala"], [-18.453, -18.233, "este"], [-18.233, -17.893, "proyecto"], [-17.893, -17.613, "con"], [-17.613, -17.293, "Docker,"], [-17.013, -16.933, "con"], [-16.933, -16.693, "el"], [-16.693, -16.493, "estudio"], [-16.493, -16.273, "de"], [-16.273, -15.913, "ejemplo,"], [-15.713, -15.513, "su"], [-15.513, -14.953, "asistente"], [-14.953, -14.753, "y"], [-14.753, -14.593, "el"], [-14.593, -14.213, "simulador"], [-14.213, -14.013, "de"], [-14.013, -13.713, "WhatsApp."], [-13.393, -13.113, "Luego"], [-13.113, -12.813, "dime"], [-12.813, -12.413, "cómo"], [-12.413, -11.913, "entro»."], [-11.793, -11.473, "Claude"], [-11.473, -11.213, "lee"], [-11.213, -10.953, "el"], [-10.953, -10.573, "proyecto,"], [-10.133, -9.953, "instala"], [-9.953, -9.753, "lo"], [-9.753, -9.673, "que"], [-9.673, -9.493, "hace"], [-9.493, -9.133, "falta"], [-9.133, -8.933, "y"], [-8.933, -8.673, "deja"], [-8.673, -8.213, "corriendo"], [-8.213, -7.933, "el"], [-7.933, -7.313, "CRM,"], [-7.193, -6.913, "la"], [-6.913, -6.473, "asistente"], [-6.473, -6.273, "y"], [-6.273, -6.153, "la"], [-6.153, -5.773, "bandeja"], [-5.773, -5.573, "del"], [-5.573, -5.233, "equipo."], [-4.993, -4.853, "Si"], [-4.853, -4.613, "algo"], [-4.613, -4.373, "falla"], [-4.373, -4.233, "en"], [-4.233, -4.113, "el"], [-4.113, -3.813, "camino,"], [-3.633, -3.393, "lo"], [-3.393, -2.953, "resuelve."], [-2.793, -2.633, "Al"], [-2.633, -2.333, "final"], [-2.333, -2.113, "nos"], [-2.113, -1.793, "entrega"], [-1.793, -1.593, "la"], [-1.593, -1.193, "dirección"], [-1.193, -0.993, "y"], [-0.993, -0.713, "las"], [-0.713, -0.113, "contraseñas."], [0.107, 0.227, "En"], [0.227, 0.447, "el"], [0.447, 0.707, "panel"], [0.707, 1.187, "aparece"], [1.187, 1.527, "Vega"], [1.527, 1.707, "y"], [1.707, 2.067, "Andrade,"], [2.327, 2.507, "el"], [2.507, 2.747, "estudio"], [2.747, 2.967, "de"], [2.967, 3.267, "ejemplo:"], [3.527, 3.727, "los"], [3.727, 4.187, "expedientes"], [4.187, 4.407, "por"], [4.407, 4.727, "etapa"], [4.727, 5.287, "procesal,"], [5.527, 5.687, "la"], [5.687, 5.907, "agenda"], [5.907, 6.107, "con"], [6.107, 6.367, "las"], [6.367, 6.727, "consultas"], [6.727, 6.867, "y"], [6.867, 7.347, "audiencias,"], [7.347, 7.547, "y"], [7.547, 7.767, "los"], [7.767, 8.207, "honorarios"], [8.207, 8.487, "por"], [8.487, 8.807, "cobrar."], [9.167, 9.467, "Ahora,"], [9.727, 9.847, "la"], [9.847, 10.247, "pregunta"], [10.247, 10.467, "de"], [10.467, 10.687, "verdad:"], [10.987, 11.207, "¿y"], [11.207, 11.287, "si"], [11.287, 11.447, "mi"], [11.447, 11.747, "estudio"], [11.747, 12.007, "no"], [12.007, 12.167, "es"], [12.167, 12.287, "de"], [12.287, 12.767, "abogados?"], [13.007, 13.327, "Este"], [13.327, 13.587, "mismo"], [13.587, 13.987, "sistema"], [13.987, 14.227, "le"], [14.227, 14.507, "sirve,"], [14.667, 14.787, "por"], [14.787, 15.147, "ejemplo,"], [15.327, 15.447, "a"], [15.447, 15.587, "un"], [15.587, 15.867, "estudio"], [15.867, 16.427, "contable."], [16.667, 17.147, "Supongamos"], [17.147, 17.287, "que"], [17.287, 17.467, "se"], [17.467, 17.687, "llama"], [17.687, 18.327, "Restrepo"], [18.327, 18.887, "Contadores."], [18.887, 19.307, "Le"], [19.307, 19.707, "pedimos"], [19.707, 19.927, "a"], [19.927, 20.227, "Claude:"], [20.347, 20.627, "«Cambia"], [20.627, 20.807, "la"], [20.807, 21.087, "marca"], [21.087, 21.367, "a"], [21.367, 21.787, "Restrepo"], [21.787, 22.387, "Contadores,"], [22.627, 22.767, "con"], [22.767, 23.007, "este"], [23.007, 23.307, "logo"], [23.307, 23.687, "y"], [23.687, 23.907, "estos"], [23.907, 24.407, "colores."], [24.647, 24.747, "Lo"], [24.747, 24.887, "que"], [24.887, 25.147, "dice"], [25.147, 26.007, "expedientes,"], [26.267, 26.507, "llámalo"], [26.507, 27.127, "procesos,"], [27.247, 27.347, "y"], [27.347, 27.467, "lo"], [27.467, 27.607, "que"], [27.607, 27.767, "dice"], [27.767, 28.407, "audiencias,"], [28.607, 29.327, "vencimientos»."], [29.647, 29.887, "Después"], [29.887, 30.147, "las"], [30.147, 30.627, "etapas,"], [30.727, 30.767, "que"], [30.767, 30.947, "en"], [30.947, 31.547, "contabilidad"], [31.547, 31.787, "son"], [31.787, 32.247, "otras:"], [32.467, 32.947, "documentos"], [32.947, 33.607, "recibidos,"], [33.747, 33.947, "en"], [33.947, 34.527, "revisión,"], [34.707, 35.107, "declaración"], [35.107, 35.867, "presentada,"], [36.007, 36.267, "pago"], [36.267, 36.867, "confirmado."], [37.127, 37.447, "Claude"], [37.447, 37.767, "las"], [37.767, 38.127, "crea"], [38.127, 38.447, "tal"], [38.447, 38.647, "cual"], [38.647, 38.827, "se"], [38.827, 39.047, "las"], [39.047, 39.387, "dices."], [39.627, 39.827, "También"], [39.827, 40.047, "le"], [40.047, 40.327, "contamos"], [40.327, 40.547, "los"], [40.547, 40.987, "servicios"], [40.987, 41.187, "y"], [41.187, 41.367, "lo"], [41.367, 41.567, "que"], [41.567, 41.927, "cobramos"], [41.927, 42.107, "por"], [42.107, 42.327, "la"], [42.327, 42.507, "primera"], [42.507, 43.187, "asesoría,"], [43.327, 43.527, "y"], [43.527, 43.667, "quién"], [43.667, 44.147, "atiende"], [44.147, 44.387, "y"], [44.387, 44.547, "en"], [44.547, 44.667, "qué"], [44.667, 45.127, "horarios."], [45.387, 45.547, "Con"], [45.547, 45.767, "la"], [45.767, 46.247, "asistente"], [46.247, 46.447, "hay"], [46.447, 46.527, "que"], [46.527, 46.807, "ser"], [46.807, 47.227, "claros."], [47.227, 47.587, "Le"], [47.587, 47.887, "pedimos"], [47.887, 48.127, "a"], [48.127, 48.267, "Claude"], [48.267, 48.427, "que"], [48.427, 48.647, "le"], [48.647, 48.967, "enseñe"], [48.967, 49.167, "qué"], [49.167, 49.747, "documentos"], [49.747, 50.047, "pedir"], [50.047, 50.367, "según"], [50.367, 50.607, "el"], [50.607, 51.067, "trámite…"], [51.067, 51.367, "y"], [51.367, 51.627, "que"], [51.627, 51.947, "nunca"], [51.947, 52.287, "opine"], [52.287, 52.507, "sobre"], [52.507, 52.707, "un"], [52.707, 52.947, "caso:"], [53.187, 53.307, "si"], [53.307, 53.587, "le"], [53.587, 53.867, "preguntan"], [53.867, 54.067, "algo"], [54.067, 54.287, "de"], [54.287, 54.547, "fondo,"], [54.667, 54.947, "pasa"], [54.947, 55.147, "la"], [55.147, 55.627, "conversación"], [55.627, 55.727, "a"], [55.727, 55.927, "un"], [55.927, 56.327, "contador."], [56.547, 56.747, "La"], [56.747, 57.147, "probamos"], [57.147, 57.347, "como"], [57.347, 57.507, "lo"], [57.507, 57.607, "haría"], [57.607, 57.827, "un"], [57.827, 58.347, "cliente:"], [58.467, 58.627, "«Hola,"], [58.747, 59.027, "¿cómo"], [59.027, 59.167, "va"], [59.167, 59.347, "mi"], [59.347, 59.827, "declaración"], [59.827, 60.027, "de"], [60.027, 60.327, "renta?»."], [60.487, 60.667, "Si"], [60.667, 60.787, "el"], [60.787, 60.987, "número"], [60.987, 61.247, "está"], [61.247, 61.887, "registrado,"], [62.107, 62.367, "responde"], [62.367, 62.547, "con"], [62.547, 62.727, "la"], [62.727, 62.947, "etapa"], [62.947, 63.207, "del"], [63.207, 63.587, "proceso"], [63.587, 63.867, "y"], [63.867, 64.047, "la"], [64.047, 64.387, "próxima"], [64.387, 64.847, "fecha,"], [64.887, 65.147, "sin"], [65.147, 65.447, "dar"], [65.447, 65.767, "detalles"], [65.767, 66.387, "sensibles."], [66.667, 66.927, "Ya"], [66.927, 67.427, "conforme,"], [67.527, 67.647, "le"], [67.647, 67.927, "pedimos"], [67.927, 68.087, "a"], [68.087, 68.307, "Claude"], [68.307, 68.587, "que"], [68.587, 68.807, "conecte"], [68.807, 68.927, "el"], [68.927, 69.247, "WhatsApp"], [69.247, 69.507, "del"], [69.507, 69.887, "estudio,"], [69.887, 70.267, "por"], [70.267, 70.607, "código"], [70.607, 71.027, "QR"], [71.027, 71.307, "o"], [71.307, 71.547, "con"], [71.547, 71.787, "la"], [71.787, 72.087, "API"], [72.087, 72.467, "oficial"], [72.467, 72.707, "de"], [72.707, 72.927, "Meta,"], [72.927, 73.167, "y"], [73.167, 73.567, "que"], [73.567, 73.667, "active"], [73.667, 73.867, "el"], [73.867, 74.127, "modelo"], [74.127, 74.447, "de"], [74.447, 74.667, "IA"], [74.667, 74.907, "con"], [74.907, 75.207, "nuestra"], [75.207, 75.607, "clave."], [75.607, 76.187, "Siempre"], [76.187, 76.427, "sobre"], [76.427, 76.607, "una"], [76.607, 76.847, "base"], [76.847, 77.327, "limpia,"], [77.487, 77.647, "sin"], [77.647, 77.907, "el"], [77.907, 78.107, "estudio"], [78.107, 78.327, "de"], [78.327, 78.627, "ejemplo."], [79.007, 79.147, "Y"], [79.147, 79.427, "ahora"], [79.427, 79.587, "tu"], [79.587, 79.967, "estudio"], [79.967, 80.447, "filtra"], [80.447, 81.127, "consultas,"], [81.387, 81.487, "cobra"], [81.487, 81.767, "la"], [81.767, 81.967, "primera"], [81.967, 82.507, "asesoría"], [82.507, 82.747, "y"], [82.747, 83.347, "responde"], [83.347, 83.647, "cómo"], [83.647, 83.947, "va"], [83.947, 84.267, "cada"], [84.267, 84.767, "proceso,"], [85.047, 85.207, "con"], [85.207, 85.367, "tu"], [85.367, 85.707, "nombre"], [85.707, 86.107, "y"], [86.107, 86.287, "tu"], [86.287, 86.547, "marca."]];
const MR = {"vega": {"email": [844, 296, 527, 67], "clave": [844, 423, 472, 67], "boton": [791, 527, 600, 70], "menu": {"exp": [70, 249, 101, 22], "con": [70, 331, 80, 22], "hon": [70, 451, 160, 22]}}, "menu_r": {"servicios": [70, 561, 77, 24], "agenda": [70, 316, 82, 24], "pagos": [70, 438, 160, 24], "procesos": [70, 233, 78, 24], "ia": [70, 683, 170, 24], "conexiones": [70, 805, 200, 24]}, "tab_horario": [843, 154, 259, 57], "serv_ases": [416, 1075, 214, 22], "serv_cab": [401, 432, 244, 52], "st1": [444, 600, 122, 49], "st4": [1404, 600, 122, 49], "comp_nunca": [751, 2200, 131, 21], "comp_pasar": [751, 3008, 162, 21], "comp_cuando": [751, 4361, 297, 21], "comp_pasar_alto": 219, "comp_y1": 1970, "comp_y2": 2708, "con_meta": [427, 583, 1079, 357], "con_qr": [427, 956, 1079, 214], "con_y": 517, "claves": [723, 790, 783, 410], "claves_y": 480, "serv_y": 475, "entrar_marca": [190, 380], "sim": {"texto": [502, 728, 956, 46], "enviar": [1469, 725, 52, 52], "frases": {"\u00abEn revisi\u00f3n\u00bb": [[556, 242, 115, 25]], "jueves 17 de diciembre a las 10:00 a. m.": [[881, 242, 246, 25], [1128, 242, 5, 25], [502, 268, 96, 25]]}, "cab_caja": [450, 50, 420, 69], "cam": [980.5, 489.04]}};
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
// Ayudas comunes (se anteponen a cada escena dentro de Motor.iniciar).
const AY = (M) => {
  const { tl } = M;
  // punto de una captura (coordenadas lógicas de la captura) → coordenadas lógicas de la pantalla
  const pagina = (sid) => M.medir({ p: [`#${sid}-page`, 0, 0] }).p;
  const capa = (a, t, de = null, d = 0) => {
    if (d) { tl.to(a, { opacity: 1, duration: d }, t); if (de) tl.to(de, { opacity: 0, duration: d }, t); }
    else { tl.set(a, { opacity: 1 }, t); if (de) tl.set(de, { opacity: 0 }, t); }
  };
  const caja = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.25 }, t1);
  };
  // título de sección: aparece desde 0, se va en t1
  const titulo = (id, t1) => {
    tl.fromTo(`#${id}-k`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.05);
    tl.fromTo(`#${id}-t`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 0.15);
    tl.to(`#${id}`, { opacity: 0, duration: 0.35, ease: "power1.in" }, t1);
    tl.set(`#${id}`, { display: "none" }, t1 + 0.36);
    M.sonido(0.1, "whoosh", { db: -10 });
  };
  return { pagina, capa, caja, titulo };
};

// v3 · ayudas: resaltado sutil, rótulo discreto, scroll suave de una captura (como la rueda del trackpad)
const V3 = (M) => {
  const { tl } = M;
  const resalte = (id, t0, t1) => {
    tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.45, ease: "power1.in" }, t1);
  };
  const rotulo = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.4 }, t1);
  };
  // scroll de la página: y lógico (positivo hacia abajo), con suavizado de inercia
  const scroll = (sel, t0, y, d) => tl.to(sel, { y: -y, duration: d, ease: "sine.inOut" }, t0);
  // zoom moderado y lento, centrado en un punto lógico de la pantalla (máx. ×1,5)
  const zoom = (t0, s, p, d = 1.4) => M.cam("cam", t0, Math.min(1.5, s), p, d);
  const plano = (t0, d = 1.4) => M.camReset("cam", t0, d);
  return { resalte, rotulo, scroll, zoom, plano };
};

// Barra de direcciones de Safari sin teclear: al hacer clic en el menú del panel, la dirección cambia con la página.
function URLS(M, sid) {
  const { tl } = M;
  let cur = document.querySelector(`#${sid}-dom`);
  return (t, txt) => {
    const n = cur.cloneNode(false);
    n.removeAttribute("id"); n.textContent = txt; n.style.display = "none";
    cur.parentNode.insertBefore(n, cur.nextSibling);
    tl.set(cur, { display: "none" }, t); tl.set(n, { display: "block" }, t);
    cur = n;
  };
}

Motor.iniciar("escena", (M) => {
  // En(119) el panel(121) aparece(122) Vega(123) y Andrade(125) el estudio de ejemplo(129) los(130) expedientes(131) por etapa
  // procesal(134) la(135) agenda(136) con las consultas(139) y audiencias(141) y(142) los honorarios(144) por cobrar(146)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const ME = MR.vega;
  const url = URLS(M, "sf");
  M.ocultar("#cur", 0);
  // la entrada ya cargada (las direcciones las acaba de dar Claude); Safari autocompletó el usuario
  tl.set("#ini", { opacity: 0 }, 0); tl.set("#c1", { opacity: 1 }, 0);
  const bt = ME.boton;
  M.curIn("cur", 0, P(bt[0] + bt[2] * 0.62, bt[1] + bt[3] * 0.5 + 40));
  M.curTo("cur", 0.02, P(bt[0] + bt[2] * 0.5, bt[1] + bt[3] / 2), 0.25);
  const tIn = 0.3;
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.25);
  A.capa("#c2", tIn + 0.2, ["#c0", "#c1"]); url(tIn + 0.2, "localhost:3000/panel");
  // «aparece Vega y Andrade, el estudio de ejemplo»
  W.resalte("#hm", t(123) - 0.1, t(129) + 0.1);
  const item = (k) => P(ME.menu[k][0] + 30, ME.menu[k][1] + ME.menu[k][3] / 2);
  M.curTo("cur", t(126), item("exp"), 0.8);
  // «los expedientes por etapa procesal»
  M.clic("cur", t(131) - 0.2);
  A.capa("#c3", t(131) - 0.05, "#c2"); url(t(131) - 0.05, "localhost:3000/panel/pipeline-asesoras");
  W.resalte("#he", t(132), t(135));
  // «la agenda con las consultas y audiencias»
  M.curTo("cur", t(134) - 0.2, item("con"), 0.6);
  M.clic("cur", t(136) - 0.15);
  A.capa("#c4", t(136), "#c3"); url(t(136), "localhost:3000/panel/agenda");
  W.resalte("#ha", t(140) - 0.1, t(142) + 0.1);
  // «y los honorarios por cobrar»
  M.curTo("cur", t(141), item("hon"), 0.6);
  M.clic("cur", t(144) - 0.2);
  A.capa("#c5", t(144) - 0.05, "#c4"); url(t(144) - 0.05, "localhost:3000/panel/pagos");
  W.resalte("#hp", t(145), DUR + 1);
});
