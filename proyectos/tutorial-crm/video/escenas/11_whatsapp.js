const VOZ0 = 0.0, DUR = 7.7667;
const PAL = [[1.34, 1.64, "Después,"], [1.9, 2.2, "conectamos"], [2.2, 2.6, "WhatsApp"], [2.6, 3.16, "mediante"], [3.16, 3.64, "Chatwood"], [3.64, 3.96, "y"], [3.96, 4.46, "configuramos"], [4.46, 4.72, "el"], [4.72, 5.1, "proveedor"], [5.1, 5.34, "de"], [5.34, 5.56, "IA"], [5.56, 5.86, "para"], [5.86, 6.3, "activar"], [6.3, 6.46, "las"], [6.46, 6.88, "respuestas"], [6.88, 7.64, "automáticas."]];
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
  // (pausa) Después(0) conectamos(1) WhatsApp(2) mediante(3) Chatwoot(4) y(5) configuramos(6) el(7) proveedor(8) de(9) IA(10)
  // para(11) activar(12) las(13) respuestas(14) automáticas(15)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  tl.set("#ph", { x: 520 }, 0);
  // el QR real de Chatwoot (Evolution)
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.cam("cam", 0.15, 1.6, P(720, 250), 1.0);
  A.caja("#q1", 0.6, t(4) - 0.1);
  // el teléfono escanea
  tl.to("#ph", { x: 0, duration: 0.6, ease: "power3.out" }, 0.55); M.sonido(0.55, "whoosh", { db: -12 });
  tl.to("#w3", { opacity: 1, duration: 0.25 }, 0.6);
  tl.fromTo("#w3-vista", { scale: 1.25, x: 40, y: 30, rotation: -4 }, { scale: 1, x: 0, y: 0, rotation: 0, duration: 1.3, ease: "power2.out" }, 0.7);
  tl.fromTo("#w3-marco", { scale: 1.12 }, { scale: 1, duration: 0.45, yoyo: true, repeat: 2, ease: "sine.inOut" }, t(1));
  tl.to("#w3-ok", { opacity: 1, duration: 0.2 }, t(4) - 0.15);
  tl.fromTo("#w3-ok svg", { scale: 0.4 }, { scale: 1, duration: 0.4, ease: "back.out(2)" }, t(4) - 0.15);
  M.exito(t(4) - 0.1);
  // «mediante Chatwoot»: la línea queda conectada
  A.capa("#c4", t(4) + 0.05, "#c3");
  M.cam("cam", t(4) + 0.05, 1.55, P(800, 200), 0.5);
  A.caja("#q2", t(4) + 0.25);
  tl.to("#w4", { opacity: 1, duration: 0.25 }, t(4) + 0.35); tl.set("#w3", { opacity: 0 }, t(4) + 0.6);
  // «configuramos el proveedor de IA»: su clave va en el .env
  tl.fromTo("#envc", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, t(6) - 0.1);
  M.sonido(t(6) - 0.05, "pop", { db: -10 });
  M.parpadeo("#ek", t(8), t(12) - 0.2, 1);
  tl.to("#envc", { opacity: 0, y: 20, duration: 0.25 }, t(12) - 0.25);
  // «para activar las respuestas automáticas»: escribe un cliente y la IA responde (teléfono y bandeja a la vez)
  A.capa("#c5", t(12) - 0.15, "#c4", 0.2);
  M.cam("cam", t(12) - 0.15, 1.3, P(880, 280), 0.6);
  tl.set("#w5", { opacity: 1 }, t(12) - 0.15); tl.set("#w4", { opacity: 0 }, t(12));
  const msg = (k, tt, tapa) => { M.on(`#m${k}`, tt); M.sonido(tt, "envio", { db: -8 }); tl.to(`#tp${tapa}`, { opacity: 0, duration: 0.2 }, tt + 0.1); };
  msg(1, t(12) + 0.05, 0);
  M.on("#w5-typ", t(12) + 0.35, "block"); M.off("#w5-typ", t(14) - 0.05);
  msg(2, t(14) - 0.05, 1);
  A.caja("#q3", t(15));
});
