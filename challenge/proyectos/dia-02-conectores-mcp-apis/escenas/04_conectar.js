// 04 · Conectar Google Calendar y Gmail: Settings → Connectors → Connect → Google (cuenta + permisos) → Connected · Gmail igual, más corto.
Motor.iniciar("escena", (M) => {
  const pt = M.medir({
    navConn: "#aj .cs-n:nth-child(6)", body: "#aj .cs-body",
    list: "#aj .cs-list",
    gcal: "#aj-gcal-btn",
    gmail: "#aj-gmail-btn",
    acc: ["#gc-acc", 0.3, 0.5],
    card1: "#gc .gg-card",
    p1a: "#gp1 .gg-w", p1b: "#gp1 .gg-small",
    ok1: "#gp1-ok", cardP1: "#gp1 .gg-card", cardP2: "#gp2 .gg-card",
    p2a: "#gp2 .gg-w", p2b: "#gp2 .gg-small",
    ok2: "#gp2-ok",
  });
  const mid = (a, b) => ({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });
  const S = (sel, t, v) => M.tl.set(sel, v, t);
  // navegación dentro de la pestaña: cambia la página y el dominio de la barra
  const ir = (t, sale, entra, domSale, domEntra) => {
    S(sale, t, { opacity: 0 }); S(entra, t, { opacity: 1 });
    M.off(domSale, t); M.on(domEntra, t, "inline-flex");
  };

  // 1 · Settings → Connectors
  M.curIn("cur", 0.4, { x: 1100, y: 640 });
  M.cam("cam", 0.5, 1.4, { x: pt.navConn.x + 260, y: pt.navConn.y + 40 }, 0.9);
  M.curTo("cur", 0.7, pt.navConn, 0.85);
  M.clic("cur", 1.7);
  M.off("#gen", 1.75);
  M.clase("#aj .cs-n:nth-child(1)", 1.75, "cs-n");
  M.clase("#aj .cs-n:nth-child(6)", 1.75, "cs-n on");
  M.off("#d0", 1.75); M.on("#d1", 1.75, "inline-flex");

  // 2 · Connect de Google Calendar
  M.cam("cam", 2.1, 1.5, mid(pt.list, pt.gcal), 0.9);
  M.curTo("cur", 2.3, pt.gcal, 0.8);
  M.mano("cur", 3.05);
  M.clic("cur", 3.3);
  M.clase("#aj-gcal-btn", 3.35, "cs-btn press");
  M.cargar("sf", 3.45, 0.8);
  M.camReset("cam", 3.6, 0.7);
  ir(4.25, "#pA", "#pB", "#d1", "#d2");
  M.mano("cur", 4.25, false);

  // 3 · Google: elegir la cuenta
  M.cam("cam", 4.6, 1.5, mid(pt.card1, pt.acc), 0.8);
  M.curTo("cur", 4.7, pt.acc, 0.8);
  M.clase("#gc-acc", 5.45, "gg-acc hov");
  M.mano("cur", 5.45);
  M.clic("cur", 5.7);
  M.cargar("sf", 5.8, 0.7);
  M.camReset("cam", 5.9, 0.6);
  ir(6.5, "#pB", "#pC", "#d2", "#d2");
  M.mano("cur", 6.5, false);

  // 4 · Permisos de Calendar: la lista completa, legible
  M.curTo("cur", 6.6, { x: pt.ok1.x + 150, y: pt.ok1.y + 70 }, 0.6);
  M.cam("cam", 6.7, 1.3, pt.cardP1, 0.8);              // la pantalla de permisos completa
  M.cam("cam", 8.3, 1.6, mid(pt.p1a, pt.p1b), 0.9);     // zoom a la lista de permisos
  M.cam("cam", 10.4, 1.4, { x: pt.ok1.x - 150, y: pt.ok1.y - 60 }, 0.7);
  M.curTo("cur", 10.5, pt.ok1, 0.6);
  M.mano("cur", 11.1);
  M.clic("cur", 11.35);
  M.clase("#gp1-ok", 11.4, "gg-ok press");
  M.cargar("sf", 11.5, 0.7);
  M.camReset("cam", 11.6, 0.6);
  ir(12.2, "#pC", "#pA", "#d2", "#d1");
  M.mano("cur", 12.2, false);

  // 5 · Calendar → Connected
  M.cam("cam", 12.3, 1.5, mid(pt.list, pt.gcal), 0.8);
  M.off("#aj-gcal-btn", 12.6);
  M.on("#aj-gcal-ok", 12.6, "inline-flex");
  M.pop("#aj-gcal-ok", 12.6, 0.3);
  M.exito(12.6);

  // 6 · Gmail, rápido: Connect → Continue → Connected
  M.curTo("cur", 13.4, pt.gmail, 0.6);
  M.mano("cur", 13.95);
  M.clic("cur", 14.15);
  M.clase("#aj-gmail-btn", 14.2, "cs-btn press");
  M.cargar("sf", 14.3, 0.6);
  M.camReset("cam", 14.4, 0.6);
  ir(14.9, "#pA", "#pD", "#d1", "#d2");
  M.mano("cur", 14.9, false);
  M.curTo("cur", 15, { x: pt.ok2.x + 150, y: pt.ok2.y + 70 }, 0.5);
  M.cam("cam", 15.1, 1.3, pt.cardP2, 0.8);
  M.cam("cam", 16.9, 1.4, { x: pt.ok2.x - 150, y: pt.ok2.y - 60 }, 0.6);
  M.curTo("cur", 17, pt.ok2, 0.5);
  M.mano("cur", 17.5);
  M.clic("cur", 17.7);
  M.clase("#gp2-ok", 17.75, "gg-ok press");
  M.cargar("sf", 17.85, 0.6);
  M.camReset("cam", 17.95, 0.5);
  ir(18.45, "#pD", "#pA", "#d2", "#d1");
  M.mano("cur", 18.45, false);
  M.cam("cam", 18.55, 1.3, { x: pt.body.x, y: pt.list.y - 30 }, 0.8);   // final: menú de Settings + lista completos
  M.off("#aj-gmail-btn", 18.8);
  M.on("#aj-gmail-ok", 18.8, "inline-flex");
  M.pop("#aj-gmail-ok", 18.8, 0.3);
  M.exito(18.8);
  M.fout("#cur", 19.2, 0.3);
  // calma final (19.5 → 22) con los dos conectores en "Connected"
});
