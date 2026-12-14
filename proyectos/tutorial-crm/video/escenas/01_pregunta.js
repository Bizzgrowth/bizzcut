const VOZ0 = 0.0, DUR = 9.1667;
const PAL = [[0.0, 0.18, "Y"], [0.18, 0.34, "si"], [0.34, 0.76, "pudieras"], [0.76, 1.08, "tener"], [1.08, 1.22, "tu"], [1.22, 1.8, "propio"], [1.8, 2.4, "CRM"], [2.4, 2.62, "con"], [2.62, 3.16, "inteligencia"], [3.16, 3.74, "artificial,"], [4.14, 4.24, "con"], [4.24, 4.48, "tu"], [4.48, 4.82, "marca,"], [5.0, 5.22, "tus"], [5.22, 5.68, "colores"], [5.68, 5.9, "y"], [5.9, 6.42, "funcionando"], [6.42, 6.62, "en"], [6.62, 6.84, "tu"], [6.84, 7.52, "computador"], [7.52, 7.9, "sin"], [7.9, 8.54, "construirlo"], [8.54, 8.76, "desde"], [8.76, 9.2, "cero,"]];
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
  // Y(0) si(1) pudieras(2) tener(3) tu(4) propio(5) CRM(6) con(7) inteligencia(8) artificial(9) con(10) tu(11) marca(12) tus(13)
  // colores(14) y(15) funcionando(16) en(17) tu(18) computador(19) sin(20) construirlo(21) desde(22) cero(23)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const adr = M.medir({ a: ["#sf-addr", 0.5, 0.5], al: ["#sf-addr", 0, 0], ar: ["#sf-addr", 1, 1] });
  M.ocultar("#cur", 0);
  // plano 1 · «tu propio CRM con inteligencia artificial»: los leads de Faro, con datos
  const p2 = t(10) - 0.1, p3 = t(17) - 0.15;
  M.camL("cam", 0, 1.04, 0, 432 / 1.04, 0.01);
  M.camL("cam", 0.02, 1.17, 0, 432 / 1.17, p2 - 0.05);
  // plano 2 · «con tu marca, tus colores»: el panel de marca del inicio de sesión de Faro, entero (corte)
  A.capa("#c2", p2, "#c1");
  M.camL("cam", p2, 1.92, 36 / (1.25 * 1.92), P(0, 362).y, 0.01);
  M.camL("cam", p2 + 0.02, 2.0, 36 / (1.25 * 2.0), P(0, 362).y, p3 - p2 - 0.05);
  A.caja("#b1", t(12) - 0.05, p3 - 0.1);
  // plano 3 · «funcionando en tu computador, sin construirlo desde cero»: la barra con localhost (corte)
  tl.set("#bar", { left: adr.al.x - 6, top: adr.al.y - 5, width: adr.ar.x - adr.al.x + 12, height: adr.ar.y - adr.al.y + 10 }, 0);
  const cx = adr.a.x;
  // borde izquierdo después del menú «Ayuda», borde inferior antes del formulario: ningún texto partido
  const izq3 = Math.max(625, cx - 150);
  M.camL("cam", p3, 4.5, izq3 + 36 / (1.25 * 4.5), 864 / 4.5 / 2, 0.01);
  M.camL("cam", p3 + 0.02, 4.6, izq3 + 36 / (1.25 * 4.6), 864 / 4.6 / 2, DUR - p3 - 0.05);
  A.caja("#bar", t(19));
});
