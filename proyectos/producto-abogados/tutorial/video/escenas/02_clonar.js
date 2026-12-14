const VOZ0 = 0, DUR = 2.9333;
const PAL = [[-14.8, -14.52, "Lo"], [-14.52, -14.46, "que"], [-14.46, -14.24, "vas"], [-14.24, -14.1, "a"], [-14.1, -13.94, "ver"], [-13.94, -13.68, "sirve"], [-13.68, -13.28, "para"], [-13.28, -12.74, "cualquier"], [-12.74, -12.34, "estudio"], [-12.34, -12.14, "que"], [-12.14, -11.92, "vive"], [-11.92, -11.38, "respondiendo"], [-11.38, -11.12, "la"], [-11.12, -10.82, "misma"], [-10.82, -10.34, "pregunta:"], [-10.08, -9.76, "«¿cómo"], [-9.76, -9.58, "va"], [-9.58, -9.36, "mi"], [-9.36, -9.08, "caso?»."], [-8.76, -8.48, "Vamos"], [-8.48, -8.28, "a"], [-8.28, -7.98, "instalar"], [-7.98, -7.4, "Bizzgrowth"], [-7.4, -6.88, "Abogados"], [-6.88, -6.56, "y"], [-6.56, -6.56, "a"], [-6.56, -6.08, "adaptarlo"], [-6.08, -5.82, "a"], [-5.82, -5.64, "otro"], [-5.64, -5.32, "tipo"], [-5.32, -5.1, "de"], [-5.1, -4.86, "estudio,"], [-4.56, -4.3, "todo"], [-4.3, -4.0, "con"], [-4.0, -3.74, "Claude"], [-3.74, -3.46, "Code."], [-3.08, -2.82, "Entramos"], [-2.82, -2.64, "a"], [-2.64, -2.4, "nuestro"], [-2.4, -2.02, "GitHub"], [-2.02, -1.72, "y"], [-1.72, -1.4, "copiamos"], [-1.4, -1.22, "la"], [-1.22, -0.92, "dirección"], [-0.92, -0.7, "del"], [-0.7, -0.06, "repositorio."], [0.08, 0.3, "Lo"], [0.3, 0.8, "clonamos"], [0.8, 1.06, "y"], [1.06, 1.38, "abrimos"], [1.38, 1.58, "la"], [1.58, 2.02, "carpeta"], [2.02, 2.32, "en"], [2.32, 2.52, "VS"], [2.52, 2.84, "Code."], [3.04, 3.2, "A"], [3.2, 3.5, "Claude"], [3.5, 3.68, "Code"], [3.68, 3.9, "le"], [3.9, 4.42, "pedimos:"], [4.86, 4.98, "«Instala"], [4.98, 5.2, "este"], [5.2, 5.54, "proyecto"], [5.54, 5.82, "con"], [5.82, 6.14, "Docker,"], [6.42, 6.5, "con"], [6.5, 6.74, "el"], [6.74, 6.94, "estudio"], [6.94, 7.16, "de"], [7.16, 7.52, "ejemplo,"], [7.72, 7.92, "su"], [7.92, 8.48, "asistente"], [8.48, 8.68, "y"], [8.68, 8.84, "el"], [8.84, 9.22, "simulador"], [9.22, 9.42, "de"], [9.42, 9.72, "WhatsApp."], [10.04, 10.32, "Luego"], [10.32, 10.62, "dime"], [10.62, 11.02, "cómo"], [11.02, 11.52, "entro»."], [11.64, 11.96, "Claude"], [11.96, 12.22, "lee"], [12.22, 12.48, "el"], [12.48, 12.86, "proyecto,"], [13.3, 13.48, "instala"], [13.48, 13.68, "lo"], [13.68, 13.76, "que"], [13.76, 13.94, "hace"], [13.94, 14.3, "falta"], [14.3, 14.5, "y"], [14.5, 14.76, "deja"], [14.76, 15.22, "corriendo"], [15.22, 15.5, "el"], [15.5, 16.12, "CRM,"], [16.24, 16.52, "la"], [16.52, 16.96, "asistente"], [16.96, 17.16, "y"], [17.16, 17.28, "la"], [17.28, 17.66, "bandeja"], [17.66, 17.86, "del"], [17.86, 18.2, "equipo."], [18.44, 18.58, "Si"], [18.58, 18.82, "algo"], [18.82, 19.06, "falla"], [19.06, 19.2, "en"], [19.2, 19.32, "el"], [19.32, 19.62, "camino,"], [19.8, 20.04, "lo"], [20.04, 20.48, "resuelve."], [20.64, 20.8, "Al"], [20.8, 21.1, "final"], [21.1, 21.32, "nos"], [21.32, 21.64, "entrega"], [21.64, 21.84, "la"], [21.84, 22.24, "dirección"], [22.24, 22.44, "y"], [22.44, 22.72, "las"], [22.72, 23.32, "contraseñas."], [23.54, 23.66, "En"], [23.66, 23.88, "el"], [23.88, 24.14, "panel"], [24.14, 24.62, "aparece"], [24.62, 24.96, "Vega"], [24.96, 25.14, "y"], [25.14, 25.5, "Andrade,"], [25.76, 25.94, "el"], [25.94, 26.18, "estudio"], [26.18, 26.4, "de"], [26.4, 26.7, "ejemplo:"], [26.96, 27.16, "los"], [27.16, 27.62, "expedientes"], [27.62, 27.84, "por"], [27.84, 28.16, "etapa"], [28.16, 28.72, "procesal,"], [28.96, 29.12, "la"], [29.12, 29.34, "agenda"], [29.34, 29.54, "con"], [29.54, 29.8, "las"], [29.8, 30.16, "consultas"], [30.16, 30.3, "y"], [30.3, 30.78, "audiencias,"], [30.78, 30.98, "y"], [30.98, 31.2, "los"], [31.2, 31.64, "honorarios"], [31.64, 31.92, "por"], [31.92, 32.24, "cobrar."], [32.6, 32.9, "Ahora,"], [33.16, 33.28, "la"], [33.28, 33.68, "pregunta"], [33.68, 33.9, "de"], [33.9, 34.12, "verdad:"], [34.42, 34.64, "¿y"], [34.64, 34.72, "si"], [34.72, 34.88, "mi"], [34.88, 35.18, "estudio"], [35.18, 35.44, "no"], [35.44, 35.6, "es"], [35.6, 35.72, "de"], [35.72, 36.2, "abogados?"], [36.44, 36.76, "Este"], [36.76, 37.02, "mismo"], [37.02, 37.42, "sistema"], [37.42, 37.66, "le"], [37.66, 37.94, "sirve,"], [38.1, 38.22, "por"], [38.22, 38.58, "ejemplo,"], [38.76, 38.88, "a"], [38.88, 39.02, "un"], [39.02, 39.3, "estudio"], [39.3, 39.86, "contable."], [40.1, 40.58, "Supongamos"], [40.58, 40.72, "que"], [40.72, 40.9, "se"], [40.9, 41.12, "llama"], [41.12, 41.76, "Restrepo"], [41.76, 42.32, "Contadores."], [42.32, 42.74, "Le"], [42.74, 43.14, "pedimos"], [43.14, 43.36, "a"], [43.36, 43.66, "Claude:"], [43.78, 44.06, "«Cambia"], [44.06, 44.24, "la"], [44.24, 44.52, "marca"], [44.52, 44.8, "a"], [44.8, 45.22, "Restrepo"], [45.22, 45.82, "Contadores,"], [46.06, 46.2, "con"], [46.2, 46.44, "este"], [46.44, 46.74, "logo"], [46.74, 47.12, "y"], [47.12, 47.34, "estos"], [47.34, 47.84, "colores."], [48.08, 48.18, "Lo"], [48.18, 48.32, "que"], [48.32, 48.58, "dice"], [48.58, 49.44, "expedientes,"], [49.7, 49.94, "llámalo"], [49.94, 50.56, "procesos,"], [50.68, 50.78, "y"], [50.78, 50.9, "lo"], [50.9, 51.04, "que"], [51.04, 51.2, "dice"], [51.2, 51.84, "audiencias,"], [52.04, 52.76, "vencimientos»."], [53.08, 53.32, "Después"], [53.32, 53.58, "las"], [53.58, 54.06, "etapas,"], [54.16, 54.2, "que"], [54.2, 54.38, "en"], [54.38, 54.98, "contabilidad"], [54.98, 55.22, "son"], [55.22, 55.68, "otras:"], [55.9, 56.38, "documentos"], [56.38, 57.04, "recibidos,"], [57.18, 57.38, "en"], [57.38, 57.96, "revisión,"], [58.14, 58.54, "declaración"], [58.54, 59.3, "presentada,"], [59.44, 59.7, "pago"], [59.7, 60.3, "confirmado."], [60.56, 60.88, "Claude"], [60.88, 61.2, "las"], [61.2, 61.56, "crea"], [61.56, 61.88, "tal"], [61.88, 62.08, "cual"], [62.08, 62.26, "se"], [62.26, 62.48, "las"], [62.48, 62.82, "dices."], [63.06, 63.26, "También"], [63.26, 63.48, "le"], [63.48, 63.76, "contamos"], [63.76, 63.98, "los"], [63.98, 64.42, "servicios"], [64.42, 64.62, "y"], [64.62, 64.8, "lo"], [64.8, 65.0, "que"], [65.0, 65.36, "cobramos"], [65.36, 65.54, "por"], [65.54, 65.76, "la"], [65.76, 65.94, "primera"], [65.94, 66.62, "asesoría,"], [66.76, 66.96, "y"], [66.96, 67.1, "quién"], [67.1, 67.58, "atiende"], [67.58, 67.82, "y"], [67.82, 67.98, "en"], [67.98, 68.1, "qué"], [68.1, 68.56, "horarios."], [68.82, 68.98, "Con"], [68.98, 69.2, "la"], [69.2, 69.68, "asistente"], [69.68, 69.88, "hay"], [69.88, 69.96, "que"], [69.96, 70.24, "ser"], [70.24, 70.66, "claros."], [70.66, 71.02, "Le"], [71.02, 71.32, "pedimos"], [71.32, 71.56, "a"], [71.56, 71.7, "Claude"], [71.7, 71.86, "que"], [71.86, 72.08, "le"], [72.08, 72.4, "enseñe"], [72.4, 72.6, "qué"], [72.6, 73.18, "documentos"], [73.18, 73.48, "pedir"], [73.48, 73.8, "según"], [73.8, 74.04, "el"], [74.04, 74.5, "trámite…"], [74.5, 74.8, "y"], [74.8, 75.06, "que"], [75.06, 75.38, "nunca"], [75.38, 75.72, "opine"], [75.72, 75.94, "sobre"], [75.94, 76.14, "un"], [76.14, 76.38, "caso:"], [76.62, 76.74, "si"], [76.74, 77.02, "le"], [77.02, 77.3, "preguntan"], [77.3, 77.5, "algo"], [77.5, 77.72, "de"], [77.72, 77.98, "fondo,"], [78.1, 78.38, "pasa"], [78.38, 78.58, "la"], [78.58, 79.06, "conversación"], [79.06, 79.16, "a"], [79.16, 79.36, "un"], [79.36, 79.76, "contador."], [79.98, 80.18, "La"], [80.18, 80.58, "probamos"], [80.58, 80.78, "como"], [80.78, 80.94, "lo"], [80.94, 81.04, "haría"], [81.04, 81.26, "un"], [81.26, 81.78, "cliente:"], [81.9, 82.06, "«Hola,"], [82.18, 82.46, "¿cómo"], [82.46, 82.6, "va"], [82.6, 82.78, "mi"], [82.78, 83.26, "declaración"], [83.26, 83.46, "de"], [83.46, 83.76, "renta?»."], [83.92, 84.1, "Si"], [84.1, 84.22, "el"], [84.22, 84.42, "número"], [84.42, 84.68, "está"], [84.68, 85.32, "registrado,"], [85.54, 85.8, "responde"], [85.8, 85.98, "con"], [85.98, 86.16, "la"], [86.16, 86.38, "etapa"], [86.38, 86.64, "del"], [86.64, 87.02, "proceso"], [87.02, 87.3, "y"], [87.3, 87.48, "la"], [87.48, 87.82, "próxima"], [87.82, 88.28, "fecha,"], [88.32, 88.58, "sin"], [88.58, 88.88, "dar"], [88.88, 89.2, "detalles"], [89.2, 89.82, "sensibles."], [90.1, 90.36, "Ya"], [90.36, 90.86, "conforme,"], [90.96, 91.08, "le"], [91.08, 91.36, "pedimos"], [91.36, 91.52, "a"], [91.52, 91.74, "Claude"], [91.74, 92.02, "que"], [92.02, 92.24, "conecte"], [92.24, 92.36, "el"], [92.36, 92.68, "WhatsApp"], [92.68, 92.94, "del"], [92.94, 93.32, "estudio,"], [93.32, 93.7, "por"], [93.7, 94.04, "código"], [94.04, 94.46, "QR"], [94.46, 94.74, "o"], [94.74, 94.98, "con"], [94.98, 95.22, "la"], [95.22, 95.52, "API"], [95.52, 95.9, "oficial"], [95.9, 96.14, "de"], [96.14, 96.36, "Meta,"], [96.36, 96.6, "y"], [96.6, 97.0, "que"], [97.0, 97.1, "active"], [97.1, 97.3, "el"], [97.3, 97.56, "modelo"], [97.56, 97.88, "de"], [97.88, 98.1, "IA"], [98.1, 98.34, "con"], [98.34, 98.64, "nuestra"], [98.64, 99.04, "clave."], [99.04, 99.62, "Siempre"], [99.62, 99.86, "sobre"], [99.86, 100.04, "una"], [100.04, 100.28, "base"], [100.28, 100.76, "limpia,"], [100.92, 101.08, "sin"], [101.08, 101.34, "el"], [101.34, 101.54, "estudio"], [101.54, 101.76, "de"], [101.76, 102.06, "ejemplo."], [102.44, 102.58, "Y"], [102.58, 102.86, "ahora"], [102.86, 103.02, "tu"], [103.02, 103.4, "estudio"], [103.4, 103.88, "filtra"], [103.88, 104.56, "consultas,"], [104.82, 104.92, "cobra"], [104.92, 105.2, "la"], [105.2, 105.4, "primera"], [105.4, 105.94, "asesoría"], [105.94, 106.18, "y"], [106.18, 106.78, "responde"], [106.78, 107.08, "cómo"], [107.08, 107.38, "va"], [107.38, 107.7, "cada"], [107.7, 108.2, "proceso,"], [108.48, 108.64, "con"], [108.64, 108.8, "tu"], [108.8, 109.14, "nombre"], [109.14, 109.54, "y"], [109.54, 109.72, "tu"], [109.72, 109.98, "marca."]];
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
  // Lo(46) clonamos(47) y(48) abrimos(49) la(50) carpeta(51) en(52) VS(53) Code(54)
  const { tl } = M;
  M.ocultar("#cur", 0);
  const T = M.terminal("tm-tm", { inicio: 0, mostrar: [] });
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-abogados.git";
  // «Lo clonamos»: Cmd+V de la línea copiada del README («git clone https://….git»), enter
  const fila = T.fila;
  const pega = 0.08, enter = 0.4;
  T.escribir("", 0.0, { velocidad: 0.008, pausa: enter - 0.02 });
  const tx = fila.querySelector(".t-tx");
  [..."git clone " + URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");
  // salida real de git clone del repositorio
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-abogados'...", cls: "" },
    "remote: Enumerating objects: 2511, done.",
    "remote: Counting objects: 100% (2511/2511), done.",
    "remote: Compressing objects: 100% (2427/2427), done.",
    "remote: Total 2511 (delta 57), reused 2511 (delta 57), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2511/2511), 9.46 MiB | 2.48 MiB/s, done.", pausa: 0.1 },
    "Resolving deltas: 100% (57/57), done.",
  ], enter + 0.08, { gap: 0.06 });
  T.prompt(out.fin + 0.05);
  const e2 = T.escribir("cd bizzgrowth-abogados && code .", out.fin + 0.1, { velocidad: 0.024 });
  const tV = Math.min(DUR - 0.45, Math.max(e2 + 0.15, t(53) - 0.15));
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
});
