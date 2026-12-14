Motor.iniciar("escena", (M) => {
  // Ya(321) conforme, le pedimos a Claude(326) que conecte(328) el WhatsApp(330) del estudio(332), por código QR(335) o con
  // la API(339) oficial de Meta(342), y que active(345) el modelo de IA(349) con nuestra clave(352). Siempre(353) sobre una
  // base limpia(357), sin el estudio de ejemplo(362)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  tl.set("#x1", { display: "none" }, 0);
  // el pedido (corto y rápido): se envía antes de «código QR»
  const t0 = t(321);
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const f1 = M.type("#tw-p", t0, (t(332) - t0) / largo);
  const e1 = f1 + 0.08;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(353));
  M.on("#r1", e1 + 0.1); M.clase("#r1-d", e1 + 0.3, "dot ok"); M.on("#r1-r", e1 + 0.3);
  // el panel: WhatsApp y conexiones → las dos formas
  const tS = t(333) - 0.15;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#a-sf", menubar: "#mb-s" }, 0.3);
  W.resalte("#hq", t(334), t(337) - 0.05);
  W.resalte("#hm", t(337), t(344));
  tl.set("#c0-s", { y: -MR.con_y }, 0);
  // IA › Proveedores y claves (por la barra de direcciones)
  const nv = M.navegar("sf", t(343), "localhost:3000/panel/ia/proveedores-y-claves", { dominio: "localhost:3000/panel/ia/proveedores-y-claves", velocidad: 0.018, espera: 0.1, carga: 0.25 });
  tl.set("#c1-s", { y: -MR.claves_y }, 0);
  A.capa("#c1", nv.cambio, "#c0");
  W.resalte("#hk", nv.cambio + 0.25, t(353));
  // de vuelta en VS Code: «siempre sobre una base limpia»
  const tV = t(353) - 0.1;
  M.fout("#cur", tV - 0.1, 0.1);
  // (sin fromTo en la vuelta: dejaría VS Code invisible desde el principio)
  M.cambiarApp(tV, { app: "#a-sf", menubar: "#mb-s" }, { menubar: "#mb-v" }, 0.3);
  tl.fromTo("#a-vs", { scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.3, immediateRender: false }, tV);
  M.off("#t-spin", tV); M.respuesta("#x1", tV);
  M.camL("cam", tV + 0.3, 1.38, 443, 640, 0.9);
  tl.to("#x1-b", { backgroundColor: "rgba(10,122,255,.16)", duration: 0.3 }, t(356));
});
