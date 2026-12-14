const VOZ0 = 1.4, DUR = 19.25;
const PAL = [[0.0, 0.44, "Ahora"], [0.44, 0.76, "haz"], [0.76, 0.96, "lo"], [0.96, 1.26, "tuyo,"], [1.44, 1.68, "pídele"], [1.68, 1.72, "a"], [1.72, 2.12, "Claude,"], [2.36, 2.54, "cámbiale"], [2.54, 2.68, "el"], [2.68, 2.84, "nombre"], [2.84, 2.98, "a"], [2.98, 3.3, "Agencia"], [3.3, 3.62, "Faro"], [3.62, 3.8, "y"], [3.8, 4.04, "ponle"], [4.04, 4.22, "mis"], [4.22, 4.7, "colores."], [4.92, 5.14, "Claude"], [5.14, 5.5, "encuentra"], [5.5, 5.88, "dónde"], [5.88, 6.1, "vive"], [6.1, 6.34, "la"], [6.34, 6.62, "marca,"], [6.9, 7.16, "cambia"], [7.16, 7.32, "el"], [7.32, 7.54, "logo"], [7.54, 7.78, "y"], [7.78, 7.94, "la"], [7.94, 8.26, "paleta"], [8.26, 8.56, "y"], [8.56, 9.1, "reconstruye"], [9.1, 9.3, "el"], [9.3, 9.56, "panel."], [9.92, 10.24, "Segundo"], [10.24, 10.68, "pedido,"], [10.94, 11.24, "ajuste"], [11.24, 11.36, "el"], [11.36, 11.66, "agente"], [11.66, 11.84, "de"], [11.84, 12.04, "IA"], [12.04, 12.3, "para"], [12.3, 12.42, "mi"], [12.42, 12.76, "agencia"], [12.76, 12.92, "de"], [12.92, 13.34, "marketing."], [13.78, 14.26, "Claude"], [14.26, 14.8, "reescribe"], [14.8, 14.98, "la"], [14.98, 15.36, "identidad"], [15.36, 15.48, "de"], [15.48, 15.64, "la"], [15.64, 16.1, "asistente"], [16.1, 16.3, "y"], [16.3, 16.48, "la"], [16.48, 16.88, "publica."]];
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
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.2);
  const L = M.medir({ m: ["#v .v-main", 0, 0] }).m.x + 18;
  const VH = 864, abajo = (s) => VH - 22 - (VH / s) / 2 + 6;
  const cam = (tt, s = 1.6, d = 0.8, sube = 0) => M.camL("cam", tt, s, L, abajo(s) - sube, d);
  M.camL("cam", 0, 1.6, L, abajo(1.6), 0.01);
  // pedido 1
  const escribe = (txt, t0, t1) => {
    tl.set("#tw-p", { innerHTML: "" }, 0);
    M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
    return M.type("#tw-p", t0, (t1 - t0) / txt.length);
  };
  // el mismo campo se usa dos veces: se arma el segundo texto en otro .tw
  const tw2 = document.createElement("span"); tw2.className = "tw"; tw2.id = "tw-p2";
  [..."ajusta el agente de IA para mi agencia de marketing: que se llame Luz"].forEach((ch) => { const c = document.createElement("span"); c.className = "c"; c.textContent = ch; tw2.appendChild(c); });
  document.querySelector("#tw-p").after(tw2);
  const f1 = escribe("cámbiale el nombre a Agencia Faro y ponle mis colores (#0f6e63)", t(7) - 0.1, t(16) + 0.2);
  const e1 = f1 + 0.25;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1); tl.set("#tw-p", { display: "none" }, e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(17));
  // encuentra dónde vive la marca
  M.lineas(["#r1"], t(17)); M.clase("#r1-d", t(17) + 0.4, "dot ok"); M.on("#r1-r", t(17) + 0.4);
  // cambia el logo y la paleta
  M.on("#e1", t(23) - 0.1); M.clase("#e1-d", t(24), "dot ok"); M.on("#e1-r", t(24)); M.sonido(t(24), "archivo");
  cam(t(24), 1.85, 0.7, 20);
  M.on("#e2", t(28) - 0.3); M.clase("#e2-d", t(28) + 0.1, "dot ok"); M.on("#e2-r", t(28) + 0.1); M.sonido(t(28) + 0.1, "archivo");
  // y reconstruye el panel
  M.on("#b1", t(30) - 0.1); M.clase("#b1-d", t(32) + 0.3, "dot ok"); M.on("#b1-r", t(32) + 0.3);
  cam(t(30), 1.6, 0.7);
  M.off("#t-spin", t(32) + 0.4);
  M.respuesta("#x1", t(33) - 0.2);
  // pedido 2
  tl.set("#tw-p2 .c", { display: "none" }, 0);
  M.off("#in-vacio", t(35) - 0.15); M.on("#in-tx", t(35) - 0.15);
  const f2 = M.type("#tw-p2", t(35) - 0.1, (t(44) + 0.4 - t(35)) / 68);
  const e2 = f2 + 0.2;
  M.enter(e2); M.off("#in-tx", e2); M.on("#in-vacio", e2);
  M.on(["#u2", "#t-spin"], e2); M.spin("sp", e2, t(46));
  M.on("#p1", t(46) - 0.1); M.clase("#p1-d", t(48), "dot ok"); M.on("#p1-r", t(48));
  M.on("#p2", t(53) - 0.2); M.clase("#p2-d", t(54), "dot ok"); M.on("#p2-r", t(54));
  M.off("#t-spin", t(54)); M.respuesta("#x2", t(54) + 0.35); M.exito(t(54) + 0.35);
  cam(t(54) + 0.3, 1.8, 0.7, 10);
});
