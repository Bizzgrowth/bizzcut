const VOZ0 = 1.4, DUR = 29.47;
const PAL = [[0.0, 0.38, "ahora"], [0.38, 0.78, "conecta"], [0.78, 0.94, "tu"], [0.94, 1.5, "WhatsApp."], [1.9, 2.02, "En"], [2.02, 2.14, "la"], [2.14, 2.54, "bandeja"], [2.54, 2.76, "de"], [2.76, 3.16, "chatbot,"], [3.26, 3.52, "abres"], [3.52, 3.84, "números"], [3.84, 4.14, "por"], [4.14, 4.44, "QR,"], [4.66, 4.8, "le"], [4.8, 5.0, "pones"], [5.0, 5.3, "nombre"], [5.3, 5.56, "a"], [5.56, 5.72, "la"], [5.72, 5.94, "línea"], [5.94, 6.2, "y"], [6.2, 6.4, "el"], [6.4, 6.88, "CRM"], [6.88, 7.04, "te"], [7.04, 7.42, "muestra"], [7.42, 7.78, "un"], [7.78, 8.14, "código"], [8.14, 8.66, "QR."], [9.06, 9.12, "En"], [9.12, 9.24, "tu"], [9.24, 9.64, "celular,"], [9.94, 10.04, "abres"], [10.04, 10.54, "WhatsApp,"], [10.82, 10.88, "vas"], [10.88, 11.04, "a"], [11.04, 11.54, "dispositivos"], [11.54, 12.28, "vinculados,"], [12.6, 12.82, "tocas"], [12.82, 13.18, "vincular"], [13.18, 13.38, "un"], [13.38, 13.92, "dispositivo"], [13.92, 14.2, "y"], [14.2, 14.82, "escaneas."], [14.9, 15.22, "Listo,"], [15.38, 15.46, "la"], [15.46, 15.66, "línea"], [15.66, 15.9, "queda"], [15.9, 16.54, "conectada."], [16.7, 16.84, "Si"], [16.84, 17.02, "quieres"], [17.02, 17.24, "que"], [17.24, 17.4, "la"], [17.4, 17.66, "IA"], [17.66, 18.08, "atienda"], [18.08, 18.32, "esa"], [18.32, 18.66, "línea,"], [19.0, 19.12, "Cloud"], [19.12, 19.48, "la"], [19.48, 19.78, "activa"], [19.78, 20.0, "con"], [20.0, 20.14, "un"], [20.14, 20.44, "comando"], [20.44, 20.68, "del"], [20.68, 20.88, "repo."], [21.28, 21.54, "Desde"], [21.54, 21.92, "ahí,"], [22.08, 22.2, "cuando"], [22.2, 22.38, "un"], [22.38, 22.7, "cliente"], [22.7, 22.96, "te"], [22.96, 23.2, "escribe,"], [23.4, 23.42, "el"], [23.42, 23.66, "agente"], [23.66, 23.94, "le"], [23.94, 24.16, "responde"], [24.16, 24.38, "al"], [24.38, 24.76, "instante"], [24.76, 24.96, "y"], [24.96, 25.06, "tu"], [25.06, 25.3, "equipo"], [25.3, 25.58, "ve"], [25.58, 25.86, "toda"], [25.86, 26.12, "la"], [26.12, 26.42, "conversación"], [26.42, 26.58, "en"], [26.58, 26.68, "la"], [26.68, 27.06, "bandeja."]];
const t = (i) => VOZ0 + PAL[i][0], tf = (i) => VOZ0 + PAL[i][1];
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

Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.2);
  tl.set("#ph", { x: 520 }, 0);
  // ---------- Chatwoot: Números por QR → nombre → QR ----------
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.cam("cam", 1.3, 1.3, P(420, 380), 1.4);
  M.curIn("cur", 1.5, P(400, 520));
  M.curTo("cur", t(7), P(77, 640), 0.8);
  M.clic("cur", t(10) + 0.05);
  A.capa("#c1", t(10) + 0.2, "#c0");
  M.cam("cam", t(10) + 0.2, 1.45, P(650, 260), 0.7);
  M.curTo("cur", t(10) + 0.4, P(609, 213), 0.6);
  M.clic("cur", t(13) - 0.15);
  A.capa("#c2", t(13), "#c1");
  tl.set("#tw-nom .c", { display: "none" }, 0);
  M.type("#tw-nom", t(14), 0.05);
  M.curTo("cur", t(17), P(609, 294), 0.5);
  M.clic("cur", t(19) + 0.1);
  A.capa("#c3", t(19) + 0.45, "#c2");
  M.fout("#cur", t(20), 0.3);
  M.cam("cam", t(23), 1.75, P(700, 245), 0.9);
  A.caja("#q1", t(25), t(41));
  // ---------- teléfono: Ajustes → Dispositivos vinculados → Vincular → escanear ----------
  const PH = (t0) => tl.to("#ph", { x: 0, duration: 0.6, ease: "power3.out" }, t0);
  const fuera = (t0) => tl.to("#ph", { x: 520, duration: 0.45, ease: "power2.in" }, t0);
  const empuja = (de, a, t0) => { tl.fromTo(a, { opacity: 1, x: 390 }, { x: 0, duration: 0.35, ease: "power2.out" }, t0); tl.to(de, { x: -110, duration: 0.35, ease: "power2.out" }, t0); tl.set(de, { opacity: 0 }, t0 + 0.36); };
  PH(t(27) - 0.2); M.sonido(t(27) - 0.2, "whoosh", { db: -12 });
  M.cam("cam", t(27) - 0.2, 1.75, P(820, 245), 0.6);
  M.clase("#w1-dv", t(34) - 0.2, "io-row on"); M.sonido(t(34) - 0.2, "clic", { db: -10 });
  empuja("#w1", "#w2", t(34));
  M.clase("#w2-btn", t(37) - 0.1, "wa-btn on"); M.sonido(t(37) - 0.1, "clic", { db: -10 });
  tl.to("#w3", { opacity: 1, duration: 0.3 }, t(38) + 0.1);
  tl.fromTo("#w3-vista", { scale: 1.25, x: 40, y: 30, rotation: -4 }, { scale: 1, x: 0, y: 0, rotation: 0, duration: 1.4, ease: "power2.out" }, t(38) + 0.1);
  tl.fromTo("#w3-marco", { scale: 1.12 }, { scale: 1, duration: 0.5, yoyo: true, repeat: 2, ease: "sine.inOut" }, t(39));
  tl.to("#w3-ok", { opacity: 1, duration: 0.25 }, t(41) + 0.2);
  tl.fromTo("#w3-ok svg", { scale: 0.4 }, { scale: 1, duration: 0.45, ease: "back.out(2)" }, t(41) + 0.2);
  M.exito(t(41) + 0.25);
  // ---------- «Listo: la línea queda conectada» ----------
  A.capa("#c4", t(42) - 0.1, "#c3");
  M.cam("cam", t(42) - 0.1, 1.6, P(800, 200), 0.6);
  A.caja("#q2", t(43));
  tl.to("#w4", { opacity: 1, duration: 0.3 }, t(43)); tl.set("#w3", { opacity: 0 }, t(43) + 0.3);
  // ---------- Claude activa la IA en esa línea ----------
  fuera(t(47) - 0.4);
  const tV = t(47) - 0.1;
  M.cambiarApp(tV, { app: "#a-sf", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.35);
  const L = M.medir({ m: ["#v .v-main", 0, 0] }).m.x + 18;
  M.camL("cam", tV, 1.6, L, 864 - 22 - (864 / 1.6) / 2 + 6, 0.6);
  M.off("#in-vacio", tV + 0.3); M.on("#in-tx", tV + 0.3);
  tl.set("#tw-p", { innerHTML: "" }, 0);
  const fp = M.type("#tw-p", tV + 0.35, 0.028);
  M.enter(fp + 0.2);
  M.off("#in-tx", fp + 0.2); M.on("#in-vacio", fp + 0.2);
  M.on(["#u1", "#t-spin"], fp + 0.2); M.spin("sp", fp + 0.2, t(55) - 0.1);
  M.off("#t-spin", t(55) - 0.1);
  M.respuesta("#x1", t(55) - 0.1);
  M.on("#b1", t(57)); M.clase("#b1-d", t(61), "dot ok"); M.exito(t(61));
  // ---------- un cliente escribe y la IA responde: teléfono + bandeja a la vez ----------
  const tB = t(63) - 0.35;
  tl.set("#mb-v", { opacity: 0 }, tB); tl.set("#mb-s", { opacity: 1 }, tB);
  tl.to("#a-vs", { opacity: 0, duration: 0.35 }, tB);
  tl.fromTo("#a-sf", { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, tB);
  M.sonido(tB + 0.15, "cambiar_app");
  A.capa("#c5", tB, "#c4");
  M.camReset("cam", tB, 0.6);
  tl.set(["#w1", "#w2", "#w4"], { opacity: 0 }, tB); tl.set("#w5", { opacity: 1 }, tB);
  PH(tB + 0.1);
  const msg = (k, tt, tapa) => { M.on(`#m${k}`, tt); M.sonido(tt, "envio", { db: -8 }); tl.to(`#tp${tapa}`, { opacity: 0, duration: 0.25 }, tt + 0.15); };
  msg(1, t(66), 0);
  M.on("#w5-typ", t(66) + 0.5, "block"); M.off("#w5-typ", t(73) - 0.05);
  msg(2, t(73) - 0.05, 1);
  msg(3, t(73) + 0.9, 2);
  M.on("#w5-typ", t(73) + 1.3, "block"); M.off("#w5-typ", t(77) - 0.1);
  msg(4, t(77) - 0.1, 3);
  // «y tu equipo ve toda la conversación en la bandeja»
  fuera(t(78) + 0.1);
  M.cam("cam", t(78) + 0.2, 1.38, P(880, 330), 0.8);
  A.caja("#q3", t(80));
});
