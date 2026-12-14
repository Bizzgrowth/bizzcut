// v2_12 · Crear la skill. Tiempos desde 0 (sincronizados con beats/v2_12.txt). Todo medido con M.medir.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam", CUR = "cur";
  const $ = (s) => document.querySelector(s);

  // ---------- pasos del transcript (se muestran en orden; la terminal se desplaza si no cabe) ----------
  const PASOS = [
    { id: "enviar", mostrar: [["#u1", "block"], ["#spl", "flex"]], ocultar: ["#p0", "#p1", "#p2", "#p3", "#p4", "#in-ph"] },
    { id: "x1", mostrar: [["#x1", "flex"]] },
    { id: "r1", mostrar: [["#r1", "block"], ["#r1-r", "block"]] },
    { id: "r2", mostrar: [["#r2", "block"], ["#r2-r", "block"]] },
    { id: "r3", mostrar: [["#r3", "block"], ["#r3-r", "block"]] },
    { id: "r4", mostrar: [["#r4", "block"], ["#r4-r", "block"]] },
    { id: "x2", mostrar: [["#x2", "flex"]] },
    { id: "w1", mostrar: [["#w1", "block"], ["#w1-r", "block"]] },
    { id: "w2", mostrar: [["#w2", "block"], ["#w2-r", "block"]] },
    { id: "x3", mostrar: [["#x3", "flex"]], ocultar: ["#spl"] },
  ];

  // ---------- medición (todo con las escenas visibles, dentro de medir) ----------
  const m = {};
  M.medir({ term: ["#v-term", 0, 0] }, {
    antes: (P) => {
      // 0 · la caja del prompt vacía y escrita tramo a tramo (la terminal baja si el prompt crece)
      m.inL = P("#in", 0, 0.5).x; m.inR = P("#in", 1, 0.5).x;
      m.termTop = P("#v-term", 0.5, 0).y; m.termBot = P("#v-term", 0.5, 1).y - 6;
      m.sh0 = Math.max(0, P("#flow", 0.5, 1).y - m.termBot);
      m.inY = P("#in", 0.5, 0.3).y;
      $("#in-ph").style.display = "none";
      m.shT = [0, 1, 2, 3, 4].map((k) => {
        document.querySelectorAll(`#p${k} .c`).forEach((c) => { c.style.display = "inline"; });
        return Math.max(0, P("#flow", 0.5, 1).y - m.termBot);
      });
      document.querySelectorAll("#in .tw .c").forEach((c) => { c.style.display = ""; });
      $("#in-ph").style.display = "";
      // 1 · desplazamiento de la terminal en cada paso
      const tocados = [];
      m.shift = {};
      PASOS.forEach((p) => {
        p.mostrar.forEach(([s, d]) => { $(s).style.display = d; tocados.push(s); });
        (p.ocultar || []).forEach((s) => { $(s).style.display = "none"; tocados.push(s); });
        m.shift[p.id] = Math.max(0, P("#flow", 0.5, 1).y - m.termBot);
      });
      m.flowBot = P("#flow", 0.5, 1).y;
      tocados.forEach((s) => { $(s).style.display = ""; });
      // 2 · explorador con la carpeta nueva abierta
      ["#x-sk", "#x-pl", "#x-sm"].forEach((s) => { $(s).style.display = "flex"; });
      m.dir = P("#x-sk span:last-child", 0.35, 0.5);
      m.sm = P("#x-sm span", 0.4, 0.5);
      ["#x-sk", "#x-pl", "#x-sm"].forEach((s) => { $(s).style.display = ""; });
      m.close = P("#v-panel .p-r .ci:last-child");
      // 3 · SKILL.md abierto a pantalla completa (panel cerrado)
      $("#v-panel").style.display = "none"; $("#edS").style.display = "block"; $("#edT").style.display = "none";
      const filas = [...document.querySelectorAll("#es .cl")];
      const n = (pref) => filas.findIndex((f) => f.textContent.replace(/^\d+/, "").startsWith(pref)) + 1;
      m.L = P("#es-L1", 0, 0).x;
      m.edTop = P("#edS", 0.5, 0).y;
      m.top1 = P("#es-L1", 0, 0).y;
      m.fm = (P("#es-L1", 0, 0).y + P("#es-L5", 0, 1).y) / 2;
      m.n = { p1: n("## Paso 1"), p4: n("## Paso 4"), p5: n("## Paso 5"), c0: n("```"), };
      m.yL = (k) => P(`#es-L${k}`, 0, 0).y;
      m.y = { p1: m.yL(m.n.p1), p4: m.yL(m.n.p4), p5: m.yL(m.n.p5) };
      $("#v-panel").style.display = ""; $("#edS").style.display = ""; $("#edT").style.display = "";
    },
  });

  // zoom de terminal: el más grande que deja ver la línea completa
  const ST = Math.min(1.3, (1920 - 56) / ((m.inR - m.inL + 8) * M.SC));
  const camTerm = (t, d = 0.9) => M.camL(CAM, t, ST, m.inL - 4, 864, d);

  // ---------- 0 · Folio en Chrome (lo que se acaba de ver) ----------
  M.ocultar(["#mbV", "#aV", `#${CUR}`], 0);
  M.cam(CAM, 0.1, 1.1, { x: 640, y: 300 }, 3.3);

  // ---------- 1 · "Vamos a crear nuestra primera skill" → VS Code con Claude Code ----------
  M.cambiarApp(3.6, { menubar: "#mbC", app: "#aC" }, { menubar: "#mbV", app: "#aV" });
  M.camReset(CAM, 3.6, 0.4);
  // "se la vamos a pedir a Claude" → zoom a la caja de Claude Code y clic para escribir
  camTerm(6.2, 1.0);
  M.curIn(CUR, 6.6, { x: m.inL + 700, y: m.termTop + 60 });
  M.curTo(CUR, 6.8, { x: m.inL + 260, y: m.inY - m.sh0 }, 0.8);
  M.clic(CUR, 7.75);
  M.fout(`#${CUR}`, 8.3, 0.3);

  // ---------- 2 · el prompt, al ritmo de su voz ----------
  const tramos = [[9.6, 11.55], [11.7, 17.35], [17.5, 21.9], [22.2, 28.85], [29.05, 33.2]];
  M.off("#in-ph", 9.6);
  tl.set("#flow", { y: -m.sh0 }, 0);
  tramos.forEach(([a, b], k) => {
    const n = document.querySelectorAll(`#p${k} .c`).length;
    M.type(`#p${k}`, a, (b - a) / n);
    tl.set("#flow", { y: -m.shT[k] }, a);   // una línea de aire antes de que el texto la necesite
  });

  // ---------- 3 · Enter → Claude lee los 4 archivos y crea la skill ----------
  const T = { enviar: 34.65, x1: 36.55, r1: 36.95, r2: 37.3, r3: 37.65, r4: 38.0, x2: 38.3, w1: 38.65, w2: 39.35, x3: 40.0 };
  M.enter(T.enviar);
  PASOS.forEach((p) => {
    const t = T[p.id];
    p.mostrar.forEach(([s, d], i) => (i === 0 && p.id !== "enviar" ? M.respuesta(s, t, d) : M.on(s, t, d)));
    (p.ocultar || []).forEach((s) => M.off(s, t));
    tl.set("#flow", { y: -m.shift[p.id] }, t);
  });
  M.spin("sp", T.enviar + 0.05, T.x3);
  M.off("#sp-a", 37.0); M.on("#sp-b", 37.0, "inline");
  // "nos creó una carpeta": plano general para ver aparecer .claude/skills/facturar
  M.camReset(CAM, 38.35, 0.7);
  M.on("#x-sk", T.w1 + 0.1, "flex");
  M.archivo("#x-sk", T.w1 + 0.1);
  M.clase("#x-sk", T.w1 + 0.1, "ar-f dir nuevo");

  // ---------- 4 · "prestes atención a esto": se abre la carpeta y SKILL.md ----------
  M.cam(CAM, 40.4, 1.5, { x: m.dir.x + 330, y: m.dir.y + 150 }, 0.8);
  M.curIn(CUR, 40.5, { x: m.dir.x + 420, y: m.dir.y + 260 });
  M.curTo(CUR, 40.6, m.dir, 0.7);
  M.clic(CUR, 41.4);
  M.off("#x-sk-cr", 41.45); M.on("#x-sk-cd", 41.45, "inline");
  M.seleccionar("#x-sk", 41.45, "ar-f dir sel");
  M.on("#x-pl", 41.45, "flex"); M.on("#x-sm", 41.45, "flex");
  M.curTo(CUR, 41.6, m.sm, 0.45);
  M.clic(CUR, 42.15);
  M.clase("#x-sk", 42.2, "ar-f dir");
  M.seleccionar("#x-sm", 42.2, "ar-f sel");
  M.clase("#x-tar", 42.2, "ar-f");
  M.clase("#tbT", 42.2, "v-tab"); M.on("#tbS", 42.2, "flex"); M.clase("#tbS", 42.2, "v-tab on");
  M.off("#edT", 42.2); M.on("#edS", 42.2);
  // se cierra el panel (la sesión sigue) para leer la skill a lo grande
  M.camReset(CAM, 42.35, 0.55);
  M.curTo(CUR, 42.4, m.close, 0.6);
  M.clic(CUR, 43.1);
  M.off("#v-panel", 43.15);
  M.fout(`#${CUR}`, 43.4, 0.3);

  // ---------- 5 · "instrucciones específicas": name + description, grande ----------
  const LE = (s) => m.L + 36 / (M.SC * s);   // el borde del editor queda justo en el borde del cuadro
  M.camL(CAM, 43.25, 1.6, LE(1.6), m.fm, 0.85);

  // ---------- 6 · "qué ejecutar o cómo ejecutar": los pasos ----------
  const SS = 1.55;
  const scroll = (t, y, d = 0.8) => tl.to("#sk-scroll", { y: -(y - m.top1 - 4), duration: d, ease: "power2.inOut" }, t);
  M.camL(CAM, 47.0, SS, LE(SS), 0, 0.8);
  scroll(47.0, m.y.p1);
  M.clase(`#es-L${m.n.p1}`, 47.7, "cl hl");
  scroll(49.8, m.y.p4);
  M.clase(`#es-L${m.n.p1}`, 49.8, "cl");
  M.clase(`#es-L${m.n.p4}`, 50.5, "cl hl");
  // "documentar el proceso de tu empresa": sigue bajando por el procedimiento
  scroll(52.9, m.y.p5, 1.0);
  M.clase(`#es-L${m.n.p4}`, 52.9, "cl");
  M.clase(`#es-L${m.n.p5}`, 53.8, "cl hl");
  M.camL(CAM, 53.0, 1.4, LE(1.4), 0, 1.0);
});
