const VOZ0 = 0, DUR = 7.7667;
const PAL = [[1.34, 1.64, "Después,"], [1.9, 2.2, "conectamos"], [2.2, 2.6, "WhatsApp"], [2.6, 3.16, "mediante"], [3.16, 3.64, "Chatwood"], [3.64, 3.96, "y"], [3.96, 4.46, "configuramos"], [4.46, 4.72, "el"], [4.72, 5.1, "proveedor"], [5.1, 5.34, "de"], [5.34, 5.56, "IA"], [5.56, 5.86, "para"], [5.86, 6.3, "activar"], [6.3, 6.46, "las"], [6.46, 6.88, "respuestas"], [6.88, 7.64, "automáticas."]];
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
  // (pausa) Después(0) conectamos(1) WhatsApp(2) mediante(3) Chatwoot(4) y(5) configuramos(6) el(7) proveedor(8) de(9) IA(10)
  // para(11) activar(12) las(13) respuestas(14) automáticas(15)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.3, 3.8);
  // el QR real, grande; entra el iPhone en primer plano y lo escanea
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.35);
  M.sonido(0.4, "whoosh", { db: -14 });
  tl.set("#w3", { opacity: 1 }, 0);
  tl.fromTo("#w3-vista", { scale: 1.2, x: 30, y: 24, rotation: -3 }, { scale: 1, x: 0, y: 0, rotation: 0, duration: 1.6, ease: "power2.out" }, 0.5);
  tl.fromTo("#w3-marco", { scale: 1.1 }, { scale: 1, duration: 0.45, yoyo: true, repeat: 2, ease: "sine.inOut" }, t(1) - 0.2);
  tl.to("#w3-ok", { opacity: 1, duration: 0.2 }, t(4) - 0.2);
  tl.fromTo("#w3-ok svg", { scale: 0.4 }, { scale: 1, duration: 0.4, ease: "back.out(2)" }, t(4) - 0.2);
  M.exito(t(4) - 0.15);
  // «mediante Chatwoot»: la línea queda conectada en el Mac
  A.capa("#c2", t(4) + 0.05, "#c1");
  // «y configuramos el proveedor de IA»: se vuelve a la conversación; en el teléfono, el chat con Agencia Faro
  const vol = P(509, 360);
  M.curIn("cur", t(4) + 0.2, P(900, 640));
  M.curTo("cur", t(4) + 0.25, vol, 0.5);
  M.clic("cur", t(6) - 0.1);
  A.capa("#c3", t(6), "#c2");
  tl.set("#w5", { opacity: 1 }, t(6)); tl.set("#w3", { opacity: 0 }, t(6) + 0.05);
  M.curTo("cur", t(6) + 0.2, P(1250, 560), 0.8);
  // «para activar las respuestas automáticas»: Mariana responde y Luz contesta sola (teléfono y Mac a la vez)
  M.on("#m2", t(8), "block"); M.sonido(t(8), "envio", { db: -8 });
  M.on("#w5-typ", t(8) + 0.4, "block"); M.off("#w5-typ", t(14) - 0.1);
  M.on("#m3", t(14) - 0.1, "block"); M.sonido(t(14) - 0.1, "envio", { db: -8 });
  tl.to("#tp", { opacity: 0, duration: 0.25 }, t(14) - 0.05);
});
