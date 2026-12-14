const VOZ0 = 0, DUR = 14.7667;
const PAL = [[0.153, 0.393, "¿El"], [0.393, 0.853, "resultado?"], [1.093, 1.453, "Un"], [1.453, 2.033, "CRM"], [2.033, 2.873, "personalizado,"], [3.113, 3.213, "con"], [3.213, 3.733, "inteligencia"], [3.733, 4.233, "artificial"], [4.233, 4.653, "y"], [4.653, 5.053, "preparado"], [5.053, 5.373, "para"], [5.373, 5.833, "convertirse"], [5.833, 6.073, "en"], [6.073, 6.213, "el"], [6.213, 6.433, "centro"], [6.433, 6.673, "de"], [6.673, 7.093, "operaciones"], [7.093, 7.693, "comerciales"], [7.693, 7.813, "de"], [7.813, 7.913, "tu"], [7.913, 8.393, "negocio."], [8.613, 8.853, "Y"], [8.853, 9.033, "esto"], [9.033, 9.253, "es"], [9.253, 9.433, "solo"], [9.433, 9.613, "el"], [9.613, 10.073, "comienzo."], [10.213, 10.493, "Puedes"], [10.493, 11.233, "modificarlo,"], [11.453, 11.733, "agregar"], [11.733, 12.553, "funcionalidades"], [12.553, 12.833, "e"], [12.833, 13.273, "integrar"], [13.273, 13.653, "nuevas"], [13.653, 14.613, "automatizaciones."]];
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
  // ¿El(0) resultado(1) Un(2) CRM(3) personalizado(4) con(5) inteligencia(6) artificial(7) y(8) preparado(9) para(10)
  // convertirse(11) en(12) el(13) centro(14) de(15) operaciones(16) comerciales(17) de(18) tu(19) negocio(20)
  // Y(21) esto(22) es(23) solo(24) el(25) comienzo(26) Puedes(27) modificarlo(28) agregar(29) funcionalidades(30) e(31)
  // integrar(32) nuevas(33) automatizaciones(34)
  const AY_ = AY(M), W = V3(M), { tl } = M;
  const pg = AY_.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  const DIS = 0.9;   // fundido lento: la misma pantalla pasa del CRM original a Agencia Faro
  const par = (k, t0, tD, t1) => {
    if (k > 0) { tl.to(`#a${k}`, { opacity: 1, duration: 0.35 }, t0 - 0.35); tl.to(`#d${k - 1}`, { opacity: 0, duration: 0.35 }, t0 - 0.35);
                 tl.set("#fvA", { display: "" }, t0 - 0.2); tl.set("#fvD", { display: "none" }, t0 - 0.2);
                 tl.to("#rD", { opacity: 0, duration: 0.25 }, t0 - 0.45); tl.to("#rA", { opacity: 1, duration: 0.3 }, t0 - 0.1); }
    else tl.fromTo("#rA", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.1);
    tl.to(`#d${k}`, { opacity: 1, duration: DIS, ease: "sine.inOut" }, tD);
    tl.set("#fvA", { display: "none" }, tD + DIS / 2); tl.set("#fvD", { display: "" }, tD + DIS / 2);
    tl.to("#rA", { opacity: 0, duration: 0.3 }, tD); tl.to("#rD", { opacity: 1, duration: 0.4 }, tD + 0.3);
  };
  // «¿El resultado? Un CRM personalizado»: el inicio de sesión
  par(0, 0, t(3), null);
  // «con inteligencia artificial y preparado para convertirse en el centro de operaciones comerciales»: el tablero del día
  par(1, t(8) - 0.1, t(11) + 0.1, null);
  // «Y esto es solo el comienzo: puedes modificarlo, agregar funcionalidades e integrar nuevas automatizaciones»: el embudo
  par(2, t(21) - 0.05, t(27) - 0.1, null);
  M.curIn("cur", t(28), P(1100, 420));
  M.curTo("cur", t(32) - 0.7, P(816, 190), 1.0);   // Automatizaciones (botón del embudo)
  M.mano("cur", t(32) + 0.3);
});
