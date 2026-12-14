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
