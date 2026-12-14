const VOZ0 = 0, DUR = 20.5;
const PAL = [[-17.733, -17.453, "Lo"], [-17.453, -17.393, "que"], [-17.393, -17.173, "vas"], [-17.173, -17.033, "a"], [-17.033, -16.873, "ver"], [-16.873, -16.613, "sirve"], [-16.613, -16.213, "para"], [-16.213, -15.673, "cualquier"], [-15.673, -15.273, "estudio"], [-15.273, -15.073, "que"], [-15.073, -14.853, "vive"], [-14.853, -14.313, "respondiendo"], [-14.313, -14.053, "la"], [-14.053, -13.753, "misma"], [-13.753, -13.273, "pregunta:"], [-13.013, -12.693, "«¿cómo"], [-12.693, -12.513, "va"], [-12.513, -12.293, "mi"], [-12.293, -12.013, "caso?»."], [-11.693, -11.413, "Vamos"], [-11.413, -11.213, "a"], [-11.213, -10.913, "instalar"], [-10.913, -10.333, "Bizzgrowth"], [-10.333, -9.813, "Abogados"], [-9.813, -9.493, "y"], [-9.493, -9.493, "a"], [-9.493, -9.013, "adaptarlo"], [-9.013, -8.753, "a"], [-8.753, -8.573, "otro"], [-8.573, -8.253, "tipo"], [-8.253, -8.033, "de"], [-8.033, -7.793, "estudio,"], [-7.493, -7.233, "todo"], [-7.233, -6.933, "con"], [-6.933, -6.673, "Claude"], [-6.673, -6.393, "Code."], [-6.013, -5.753, "Entramos"], [-5.753, -5.573, "a"], [-5.573, -5.333, "nuestro"], [-5.333, -4.953, "GitHub"], [-4.953, -4.653, "y"], [-4.653, -4.333, "copiamos"], [-4.333, -4.153, "la"], [-4.153, -3.853, "dirección"], [-3.853, -3.633, "del"], [-3.633, -2.993, "repositorio."], [-2.853, -2.633, "Lo"], [-2.633, -2.133, "clonamos"], [-2.133, -1.873, "y"], [-1.873, -1.553, "abrimos"], [-1.553, -1.353, "la"], [-1.353, -0.913, "carpeta"], [-0.913, -0.613, "en"], [-0.613, -0.413, "VS"], [-0.413, -0.093, "Code."], [0.107, 0.267, "A"], [0.267, 0.567, "Claude"], [0.567, 0.747, "Code"], [0.747, 0.967, "le"], [0.967, 1.487, "pedimos:"], [1.927, 2.047, "«Instala"], [2.047, 2.267, "este"], [2.267, 2.607, "proyecto"], [2.607, 2.887, "con"], [2.887, 3.207, "Docker,"], [3.487, 3.567, "con"], [3.567, 3.807, "el"], [3.807, 4.007, "estudio"], [4.007, 4.227, "de"], [4.227, 4.587, "ejemplo,"], [4.787, 4.987, "su"], [4.987, 5.547, "asistente"], [5.547, 5.747, "y"], [5.747, 5.907, "el"], [5.907, 6.287, "simulador"], [6.287, 6.487, "de"], [6.487, 6.787, "WhatsApp."], [7.107, 7.387, "Luego"], [7.387, 7.687, "dime"], [7.687, 8.087, "cómo"], [8.087, 8.587, "entro»."], [8.707, 9.027, "Claude"], [9.027, 9.287, "lee"], [9.287, 9.547, "el"], [9.547, 9.927, "proyecto,"], [10.367, 10.547, "instala"], [10.547, 10.747, "lo"], [10.747, 10.827, "que"], [10.827, 11.007, "hace"], [11.007, 11.367, "falta"], [11.367, 11.567, "y"], [11.567, 11.827, "deja"], [11.827, 12.287, "corriendo"], [12.287, 12.567, "el"], [12.567, 13.187, "CRM,"], [13.307, 13.587, "la"], [13.587, 14.027, "asistente"], [14.027, 14.227, "y"], [14.227, 14.347, "la"], [14.347, 14.727, "bandeja"], [14.727, 14.927, "del"], [14.927, 15.267, "equipo."], [15.507, 15.647, "Si"], [15.647, 15.887, "algo"], [15.887, 16.127, "falla"], [16.127, 16.267, "en"], [16.267, 16.387, "el"], [16.387, 16.687, "camino,"], [16.867, 17.107, "lo"], [17.107, 17.547, "resuelve."], [17.707, 17.867, "Al"], [17.867, 18.167, "final"], [18.167, 18.387, "nos"], [18.387, 18.707, "entrega"], [18.707, 18.907, "la"], [18.907, 19.307, "dirección"], [19.307, 19.507, "y"], [19.507, 19.787, "las"], [19.787, 20.387, "contraseñas."], [20.607, 20.727, "En"], [20.727, 20.947, "el"], [20.947, 21.207, "panel"], [21.207, 21.687, "aparece"], [21.687, 22.027, "Vega"], [22.027, 22.207, "y"], [22.207, 22.567, "Andrade,"], [22.827, 23.007, "el"], [23.007, 23.247, "estudio"], [23.247, 23.467, "de"], [23.467, 23.767, "ejemplo:"], [24.027, 24.227, "los"], [24.227, 24.687, "expedientes"], [24.687, 24.907, "por"], [24.907, 25.227, "etapa"], [25.227, 25.787, "procesal,"], [26.027, 26.187, "la"], [26.187, 26.407, "agenda"], [26.407, 26.607, "con"], [26.607, 26.867, "las"], [26.867, 27.227, "consultas"], [27.227, 27.367, "y"], [27.367, 27.847, "audiencias,"], [27.847, 28.047, "y"], [28.047, 28.267, "los"], [28.267, 28.707, "honorarios"], [28.707, 28.987, "por"], [28.987, 29.307, "cobrar."], [29.667, 29.967, "Ahora,"], [30.227, 30.347, "la"], [30.347, 30.747, "pregunta"], [30.747, 30.967, "de"], [30.967, 31.187, "verdad:"], [31.487, 31.707, "¿y"], [31.707, 31.787, "si"], [31.787, 31.947, "mi"], [31.947, 32.247, "estudio"], [32.247, 32.507, "no"], [32.507, 32.667, "es"], [32.667, 32.787, "de"], [32.787, 33.267, "abogados?"], [33.507, 33.827, "Este"], [33.827, 34.087, "mismo"], [34.087, 34.487, "sistema"], [34.487, 34.727, "le"], [34.727, 35.007, "sirve,"], [35.167, 35.287, "por"], [35.287, 35.647, "ejemplo,"], [35.827, 35.947, "a"], [35.947, 36.087, "un"], [36.087, 36.367, "estudio"], [36.367, 36.927, "contable."], [37.167, 37.647, "Supongamos"], [37.647, 37.787, "que"], [37.787, 37.967, "se"], [37.967, 38.187, "llama"], [38.187, 38.827, "Restrepo"], [38.827, 39.387, "Contadores."], [39.387, 39.807, "Le"], [39.807, 40.207, "pedimos"], [40.207, 40.427, "a"], [40.427, 40.727, "Claude:"], [40.847, 41.127, "«Cambia"], [41.127, 41.307, "la"], [41.307, 41.587, "marca"], [41.587, 41.867, "a"], [41.867, 42.287, "Restrepo"], [42.287, 42.887, "Contadores,"], [43.127, 43.267, "con"], [43.267, 43.507, "este"], [43.507, 43.807, "logo"], [43.807, 44.187, "y"], [44.187, 44.407, "estos"], [44.407, 44.907, "colores."], [45.147, 45.247, "Lo"], [45.247, 45.387, "que"], [45.387, 45.647, "dice"], [45.647, 46.507, "expedientes,"], [46.767, 47.007, "llámalo"], [47.007, 47.627, "procesos,"], [47.747, 47.847, "y"], [47.847, 47.967, "lo"], [47.967, 48.107, "que"], [48.107, 48.267, "dice"], [48.267, 48.907, "audiencias,"], [49.107, 49.827, "vencimientos»."], [50.147, 50.387, "Después"], [50.387, 50.647, "las"], [50.647, 51.127, "etapas,"], [51.227, 51.267, "que"], [51.267, 51.447, "en"], [51.447, 52.047, "contabilidad"], [52.047, 52.287, "son"], [52.287, 52.747, "otras:"], [52.967, 53.447, "documentos"], [53.447, 54.107, "recibidos,"], [54.247, 54.447, "en"], [54.447, 55.027, "revisión,"], [55.207, 55.607, "declaración"], [55.607, 56.367, "presentada,"], [56.507, 56.767, "pago"], [56.767, 57.367, "confirmado."], [57.627, 57.947, "Claude"], [57.947, 58.267, "las"], [58.267, 58.627, "crea"], [58.627, 58.947, "tal"], [58.947, 59.147, "cual"], [59.147, 59.327, "se"], [59.327, 59.547, "las"], [59.547, 59.887, "dices."], [60.127, 60.327, "También"], [60.327, 60.547, "le"], [60.547, 60.827, "contamos"], [60.827, 61.047, "los"], [61.047, 61.487, "servicios"], [61.487, 61.687, "y"], [61.687, 61.867, "lo"], [61.867, 62.067, "que"], [62.067, 62.427, "cobramos"], [62.427, 62.607, "por"], [62.607, 62.827, "la"], [62.827, 63.007, "primera"], [63.007, 63.687, "asesoría,"], [63.827, 64.027, "y"], [64.027, 64.167, "quién"], [64.167, 64.647, "atiende"], [64.647, 64.887, "y"], [64.887, 65.047, "en"], [65.047, 65.167, "qué"], [65.167, 65.627, "horarios."], [65.887, 66.047, "Con"], [66.047, 66.267, "la"], [66.267, 66.747, "asistente"], [66.747, 66.947, "hay"], [66.947, 67.027, "que"], [67.027, 67.307, "ser"], [67.307, 67.727, "claros."], [67.727, 68.087, "Le"], [68.087, 68.387, "pedimos"], [68.387, 68.627, "a"], [68.627, 68.767, "Claude"], [68.767, 68.927, "que"], [68.927, 69.147, "le"], [69.147, 69.467, "enseñe"], [69.467, 69.667, "qué"], [69.667, 70.247, "documentos"], [70.247, 70.547, "pedir"], [70.547, 70.867, "según"], [70.867, 71.107, "el"], [71.107, 71.567, "trámite…"], [71.567, 71.867, "y"], [71.867, 72.127, "que"], [72.127, 72.447, "nunca"], [72.447, 72.787, "opine"], [72.787, 73.007, "sobre"], [73.007, 73.207, "un"], [73.207, 73.447, "caso:"], [73.687, 73.807, "si"], [73.807, 74.087, "le"], [74.087, 74.367, "preguntan"], [74.367, 74.567, "algo"], [74.567, 74.787, "de"], [74.787, 75.047, "fondo,"], [75.167, 75.447, "pasa"], [75.447, 75.647, "la"], [75.647, 76.127, "conversación"], [76.127, 76.227, "a"], [76.227, 76.427, "un"], [76.427, 76.827, "contador."], [77.047, 77.247, "La"], [77.247, 77.647, "probamos"], [77.647, 77.847, "como"], [77.847, 78.007, "lo"], [78.007, 78.107, "haría"], [78.107, 78.327, "un"], [78.327, 78.847, "cliente:"], [78.967, 79.127, "«Hola,"], [79.247, 79.527, "¿cómo"], [79.527, 79.667, "va"], [79.667, 79.847, "mi"], [79.847, 80.327, "declaración"], [80.327, 80.527, "de"], [80.527, 80.827, "renta?»."], [80.987, 81.167, "Si"], [81.167, 81.287, "el"], [81.287, 81.487, "número"], [81.487, 81.747, "está"], [81.747, 82.387, "registrado,"], [82.607, 82.867, "responde"], [82.867, 83.047, "con"], [83.047, 83.227, "la"], [83.227, 83.447, "etapa"], [83.447, 83.707, "del"], [83.707, 84.087, "proceso"], [84.087, 84.367, "y"], [84.367, 84.547, "la"], [84.547, 84.887, "próxima"], [84.887, 85.347, "fecha,"], [85.387, 85.647, "sin"], [85.647, 85.947, "dar"], [85.947, 86.267, "detalles"], [86.267, 86.887, "sensibles."], [87.167, 87.427, "Ya"], [87.427, 87.927, "conforme,"], [88.027, 88.147, "le"], [88.147, 88.427, "pedimos"], [88.427, 88.587, "a"], [88.587, 88.807, "Claude"], [88.807, 89.087, "que"], [89.087, 89.307, "conecte"], [89.307, 89.427, "el"], [89.427, 89.747, "WhatsApp"], [89.747, 90.007, "del"], [90.007, 90.387, "estudio,"], [90.387, 90.767, "por"], [90.767, 91.107, "código"], [91.107, 91.527, "QR"], [91.527, 91.807, "o"], [91.807, 92.047, "con"], [92.047, 92.287, "la"], [92.287, 92.587, "API"], [92.587, 92.967, "oficial"], [92.967, 93.207, "de"], [93.207, 93.427, "Meta,"], [93.427, 93.667, "y"], [93.667, 94.067, "que"], [94.067, 94.167, "active"], [94.167, 94.367, "el"], [94.367, 94.627, "modelo"], [94.627, 94.947, "de"], [94.947, 95.167, "IA"], [95.167, 95.407, "con"], [95.407, 95.707, "nuestra"], [95.707, 96.107, "clave."], [96.107, 96.687, "Siempre"], [96.687, 96.927, "sobre"], [96.927, 97.107, "una"], [97.107, 97.347, "base"], [97.347, 97.827, "limpia,"], [97.987, 98.147, "sin"], [98.147, 98.407, "el"], [98.407, 98.607, "estudio"], [98.607, 98.827, "de"], [98.827, 99.127, "ejemplo."], [99.507, 99.647, "Y"], [99.647, 99.927, "ahora"], [99.927, 100.087, "tu"], [100.087, 100.467, "estudio"], [100.467, 100.947, "filtra"], [100.947, 101.627, "consultas,"], [101.887, 101.987, "cobra"], [101.987, 102.267, "la"], [102.267, 102.467, "primera"], [102.467, 103.007, "asesoría"], [103.007, 103.247, "y"], [103.247, 103.847, "responde"], [103.847, 104.147, "cómo"], [104.147, 104.447, "va"], [104.447, 104.767, "cada"], [104.767, 105.267, "proceso,"], [105.547, 105.707, "con"], [105.707, 105.867, "tu"], [105.867, 106.207, "nombre"], [106.207, 106.607, "y"], [106.607, 106.787, "tu"], [106.787, 107.047, "marca."]];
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

Motor.iniciar("escena", (M) => {
  // A(55) Claude Code le pedimos(59) «Instala(60) … WhatsApp(76) Luego dime cómo entro(80)» Claude(81) lee(82) el proyecto(84)
  // instala(85) lo que hace falta(89) y deja(91) corriendo el CRM(94) la asistente(96) y la bandeja del equipo(101)
  // Si(102) algo falla(104) en el camino(107) lo resuelve(109) Al(110) final nos entrega(113) la dirección(115) y las contraseñas(118)
  const { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  // abre la terminal integrada y arranca claude
  M.curIn("cur", 0.05, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.1, m.tg, 0.45);
  const tOpen = 0.6;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  tl.set("#v-panel", { height: "318px" }, tOpen + 0.05);
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.35, 0.06);
  M.enter(fc + 0.1); M.off("#zk", fc + 0.1);
  const tBan = fc + 0.12;
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // el pedido, al ritmo de la voz
  const t0 = Math.max(tBan + 0.3, t(60) - 0.15);
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t0, (tf(80) - 0.1 - t0) / largo);
  const tE = fp + 0.2;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  tl.to("#v-panel", { height: "560px", duration: 0.5, ease: "power2.inOut" }, tE + 0.1);   // la terminal crece con la sesión
  M.spin("sp", tE, t(113));
  const paso = (id, tt, d = 0.4) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); };
  // «Claude lee el proyecto»
  paso("r1", Math.max(tE + 0.3, t(82)));
  paso("r2", Math.max(tE + 0.9, t(84)));
  // «instala lo que hace falta»
  M.respuesta("#x1", t(85));
  M.on("#b1", t(88));
  M.off("#sp-a", t(88)); M.on("#sp-b", t(88), "inline");
  // «y deja corriendo el CRM, la asistente y la bandeja del equipo»: las imágenes se construyen…
  const filas = [...document.querySelectorAll("#b1-r > .tr")];
  tl.set("#b1-r", { display: "block" }, t(91));
  filas.forEach((f, k) => tl.set(f, { display: k < 4 ? "block" : "none" }, 0));
  filas.forEach((f, k) => { if (k < 4) tl.fromTo(f, { opacity: 0 }, { opacity: 1, duration: 0.15 }, [t(92), t(94), t(96), t(99)][k]); });
  // «Si algo falla en el camino»: la red de Docker
  const tErr = t(104) - 0.1;
  filas.forEach((f, k) => { if (k >= 4) tl.set(f, { display: "block" }, tErr); });
  M.clase("#b1-d", tErr, "dot err"); M.error(tErr);
  M.respuesta("#x2", t(105) + 0.2);
  // «lo resuelve»
  M.on("#b2", t(107) + 0.1);
  const tOk = t(109);
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
  paso("b3", t(110), 0.7);
  // «Al final nos entrega la dirección y las contraseñas»
  M.off("#t-spin", t(113) - 0.1);
  M.respuesta("#x3", t(113) - 0.1);
  tl.set(["#x3-a", "#x3-b", "#x3-c", "#x3-d"], { opacity: 0 }, 0);
  tl.to(["#x3-a", "#x3-b", "#x3-c"], { opacity: 1, duration: 0.25, stagger: 0.25 }, t(115) - 0.2);
  tl.to("#x3-d", { opacity: 1, duration: 0.3 }, t(118) - 0.3);
  M.camL("cam", t(115) - 0.3, 1.38, 443, 700, 1.2);
});
