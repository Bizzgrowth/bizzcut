// v2_14 · Probar la skill. Tiempos desde 0 (sincronizados con beats/v2_14.txt). Todo medido con M.medir.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const tool = (id) => [[`#${id}`, "block"], [`#${id}-r`, "block"]];

  // ---------- pasos del transcript ----------
  const T = { enviar: 8.35, y1: 9.2, k1: 9.6, q1: 10.4, q2: 10.8, q3: 11.2, q4: 11.6, q5: 12.0, y2: 22.6, wf: 23.6, ur: 23.95, bo: 24.3, y3: 24.65 };
  const PASOS = [
    { id: "enviar", mostrar: [["#u2", "block"], ["#spl", "flex"]], ocultar: ["#p0", "#p1", "#p2"] },
    { id: "y1", mostrar: [["#y1", "flex"]] },
    { id: "k1", mostrar: tool("k1") },
    { id: "q1", mostrar: tool("q1") }, { id: "q2", mostrar: tool("q2") }, { id: "q3", mostrar: tool("q3") },
    { id: "q4", mostrar: tool("q4") }, { id: "q5", mostrar: tool("q5") },
    { id: "y2", mostrar: [["#y2", "flex"]] },
    { id: "wf", mostrar: tool("wf") }, { id: "ur", mostrar: tool("ur") }, { id: "bo", mostrar: tool("bo") },
    { id: "y3", mostrar: [["#y3", "flex"]], ocultar: ["#spl"] },
  ];

  // ---------- medición ----------
  const m = { y: {} };
  M.medir({ term: ["#v-term", 0, 0] }, {
    antes: (P) => {
      m.inL = P("#in", 0, 0.5).x; m.inR = P("#in", 1, 0.5).x;
      m.termBot = P("#v-term", 0.5, 1).y - 6;
      m.sh0 = Math.max(0, P("#flow", 0.5, 1).y - m.termBot);
      m.shT = [0, 1, 2].map((k) => {
        document.querySelectorAll(`#p${k} .c`).forEach((c) => { c.style.display = "inline"; });
        return Math.max(0, P("#flow", 0.5, 1).y - m.termBot);
      });
      document.querySelectorAll("#in .tw .c").forEach((c) => { c.style.display = ""; });
      const tocados = [];
      m.shift = {};
      PASOS.forEach((p) => {
        p.mostrar.forEach(([s, d]) => { $(s).style.display = d; tocados.push(s); });
        (p.ocultar || []).forEach((s) => { $(s).style.display = "none"; tocados.push(s); });
        m.shift[p.id] = Math.max(0, P("#flow", 0.5, 1).y - m.termBot);
        // posiciones (sin desplazar) de lo que se encuadra
        if (p.id === "y2") {
          m.y.y1 = P("#y1", 0, 0).y; m.y.k1r = P("#k1-r", 0, 1).y; m.y.q1 = P("#q1", 0, 0).y; m.y.q5r = P("#q5-r", 0, 1).y;
          m.y2b = P("#y2", 0, 1).y; m.sh_y2 = m.shift.y2;
        }
      });
      m.y.y3 = P("#y3", 0, 0).y; m.y.ret = P("#t-ret", 0, 0).y; m.y.tot = P("#t-tot", 0, 1).y; m.y.y3f = P("#y3-f", 0, 1).y;
      m.tabR = P("#y3 table", 1, 0.5).x;
      tocados.forEach((s) => { $(s).style.display = ""; });
      $("#x-f17").style.display = "flex"; m.f17 = P("#x-f17 span", 0.5, 0.5); $("#x-f17").style.display = "";
      // factura en Chrome
      m.fxNum = P("#fx-num", 1, 0.5); m.fxTop = P("#fx", 0.5, 0); m.fxL = P("#fx", 0, 0.5).x; m.fxR = P("#fx", 1, 0.5).x;
      m.fxMeta = P("#fx .fx-meta", 0.5, 1); m.fxIt1 = P("#fx-it1", 0.5, 1);
      m.tots = P("#fx-tots", 0.5, 0.5); m.totsT = P("#fx-tots", 0.5, 0).y; m.totsB = P("#fx-tot", 0.5, 1).y; m.totsL = P("#fx-tots", 0, 0.5).x;
    },
  });
  const ST = Math.min(1.3, (1920 - 56) / ((m.inR - m.inL + 8) * M.SC));
  const camTerm = (t, d = 0.9) => M.camL(CAM, t, ST, m.inL - 4, 864, d);
  // encuadre de un tramo [a, b] (ya desplazado) en la terminal, con zoom s
  const camT = (t, s, a, b, sh, d = 0.8) => M.camL(CAM, t, s, m.inL - 4, (a + b) / 2 - sh, d);

  // ---------- 0 · la misma sesión: la skill ya está en el explorador → zoom a Claude Code ----------
  M.ocultar(["#mbC", "#aC"], 0);
  tl.set("#flow", { y: -m.sh0 }, 0);
  camTerm(1.0, 1.0);

  // ---------- 1 · el pedido, al ritmo de su voz ----------
  const tramos = [[2.95, 3.55], [3.62, 6.75], [6.85, 7.95]];
  tramos.forEach(([a, b], k) => {
    const n = document.querySelectorAll(`#p${k} .c`).length;
    M.type(`#p${k}`, a, (b - a) / n);
    tl.set("#flow", { y: -m.shT[k] }, a);
  });

  // ---------- 2 · Enter → la skill se carga sola y consulta los archivos ----------
  M.enter(T.enviar);
  PASOS.forEach((p) => {
    const t = T[p.id];
    p.mostrar.forEach(([s, d], i) => (i === 0 && p.id !== "enviar" ? M.respuesta(s, t, d) : M.on(s, t, d)));
    (p.ocultar || []).forEach((s) => M.off(s, t));
    tl.set("#flow", { y: -m.shift[p.id] }, t);
  });
  M.spin("sp", T.enviar + 0.05, T.y3);
  M.off("#sp-a", 10.4); M.on("#sp-b", 10.4, "inline");

  // "identificó qué skill debía utilizar" → Skill(facturar), grande y sostenido
  camT(14.35, 1.7, m.y.y1, m.y.k1r, m.sh_y2, 0.9);
  // "consultó los archivos, recuperó los datos del cliente, calculó los valores"
  camT(17.95, 1.6, m.y.q1, m.y2b, m.sh_y2, 0.9);

  // ---------- 3 · "calculó los valores y generó la factura": aparece en el explorador ----------
  M.camReset(CAM, 23.25, 0.5);
  M.on("#x-f17", T.wf + 0.1, "flex");
  M.archivo("#x-f17", T.wf + 0.1);
  M.clase("#x-f17", T.wf + 0.1, "ar-f nuevo");

  // ---------- 4 · resumen: retención y total ----------
  const shF = m.shift.y3;
  camT(24.7, 1.6, m.y.y3, m.y.y3f, shF, 0.7);

  // ---------- 5 · la factura en Chrome (la abrió el open): mismo formato de siempre ----------
  M.cambiarApp(27.05, { menubar: "#mbV", app: "#aV" }, { menubar: "#mbC", app: "#aC" });
  M.camReset(CAM, 27.05, 0.3);
  // número, cliente y fechas (lejos de la esquina de abajo a la derecha)
  M.cam(CAM, 27.4, 1.45, { x: (m.fxL + m.fxR) / 2 + 40, y: m.fxTop.y + 210 }, 1.0);
  // ítems y totales: el total queda arriba a la izquierda del recuadro de Dayanne
  const SF = 1.55;   // factura completa a lo ancho; el bloque de totales arriba de la esquina de Dayanne
  M.cam(CAM, 29.4, SF, { x: (m.fxL + m.fxR) / 2, y: m.totsT + 290 / (M.SC * SF) }, 1.0);
});
