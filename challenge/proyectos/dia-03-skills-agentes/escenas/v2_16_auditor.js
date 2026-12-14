// v2_16 · ¿Quién revisa? → crear el agente auditor. Tiempos desde 0, sincronizados con beats/v2_16.txt.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "c1", CUR = "cur", SC = M.SC;

  // ---------- medición ----------
  const p = M.medir({
    inL: ["#in", 0, 0], inR: ["#in", 1, 0],
    tabs: ["#tb-reg", 0, 0],
    ed1: ["#ea-L1", 0, 0],
    au: ["#v-au span", 0.5, 0.5],
    l9: ["#ea-L9 span:last-child", 1, 0], l10: ["#ea-L10 span:last-child", 1, 0], pnl: ["#v-panel .p-h", 0, 1],
  }, { mostrar: ["#ed-au", "#v-ag", "#v-au"] });
  const sIn = (1920 - 36 - 14) / ((p.inR.x - p.inL.x) * SC);      // la caja del prompt entera a lo ancho
  // la línea 10 ("Solo lees…") entera a lo ancho; el borde inferior del encuadre cae justo bajo la cabecera del panel
  const sEd = Math.min(2.2, (1920 - 36 - 24) / ((Math.max(p.l9.x, p.l10.x) - p.ed1.x) * SC));
  const ycEd = p.pnl.y + 7 - 540 / (SC * sEd);   // 7 px lógicos: ni la caja del título arriba ni texto cortado abajo

  // ================= 0–10.55 · gráfica: ¿quién revisa antes de enviar? =================
  M.ocultar("#gclw, #gag", 0);
  // 1.0 "nos falta algo": aparece el hueco en el camino factura → cliente
  tl.fromTo("#gslot", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, 0.95);
  M.sonido(0.98, "pop");
  // 2.56 "¿quién va a revisar…"
  tl.fromTo("#gq", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, 2.5);
  M.sonido(2.53, "pop");
  // 4.16 "esas facturas": la pila de facturas
  tl.to("#gp1", { x: -22, y: -20, rotation: -4, duration: 0.6, ease: M.E }, 3.95);
  tl.to("#gp2", { x: -44, y: -40, rotation: -8, duration: 0.6, ease: M.E }, 4.1);
  // 6.0 "antes de que nosotros las enviemos"
  M.up("#genv", 5.95);
  tl.to("#genv svg", { x: 10, y: -4, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut" }, 6.3);
  // 7.3 "Ahí es donde vamos a crear…" → 9.11 "agente": Clawd cae en el hueco
  tl.to("#gq", { opacity: 0, scale: 0.6, duration: 0.3, ease: "power2.in" }, 7.35);
  M.clase("#gslot", 8.5, "g-slot lleno");
  tl.fromTo("#gslot", { scale: 1 }, { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1 }, 8.5);
  M.on("#gag", 8.55); tl.set("#gag", { opacity: 1 }, 8.55);
  tl.set("#gclw", { opacity: 1 }, 8.6);
  M.aterriza("#gclw", "#gcl", 8.6, -420);
  M.up("#glab", 9.2);
  tl.fromTo("#glupa", { opacity: 0, scale: 0.6, rotation: -20 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }, 9.45);
  M.blink("gcl", 10.05);
  // corte directo a VS Code en "Vamos a pedir a [Claude]"
  tl.set("#lg", { opacity: 0 }, 10.55);

  // ================= 10.55 · VS Code: se escribe el prompt al ritmo de su voz =================
  M.ocultar(`#${CUR}`, 0);
  M.camL(CAM, 10.75, sIn, p.inL.x, 864, 0.85);
  const tramos = [
    [11.72, 13.55], [14.05, 17.2], [17.8, 19.9], [20.6, 21.9], [22.35, 24.95],
    [26.15, 29.2], [29.95, 31.2], [32.08, 33.55], [33.6, 34.75],
  ];
  // eventos de la terminal: se registran para ocultar las filas que el borde superior del panel cortaría
  const evs = [];
  const reg = (t, sel, disp) => (typeof sel === "string" ? [...document.querySelectorAll(sel)] : [sel]).forEach((el) => evs.push({ t, el, disp }));
  tramos.forEach(([a, b], k) => {
    const cs = [...document.querySelectorAll(`#p${k} .c`)], step = (b - a) / cs.length;
    M.type(`#p${k}`, a, step);
    cs.forEach((c, i) => reg(a + i * step + ((i * 7) % 5) * 0.006, c, "inline"));
  });
  const tEnter = 34.95;
  M.enter(tEnter);
  M.off("#in-t", tEnter); reg(tEnter, "#in-t", "none");
  M.respuesta("#u1", tEnter); reg(tEnter, "#u1", "block");
  M.on("#spw", tEnter + 0.05); reg(tEnter + 0.05, "#spw", "block");
  M.spin("sp", tEnter + 0.05, 37.4);

  // Claude revisa el proyecto y escribe el agente
  M.respuesta("#x1", 35.35, "flex"); reg(35.35, "#x1", "flex");
  M.lineas(["#x2"], 35.65, 0.5, "flex"); reg(35.65, "#x2", "flex");
  M.lineas(["#w1"], 35.95); reg(35.95, "#w1", "block");
  M.lineas(["#w1-r"], 36.1); reg(36.1, "#w1-r", "block");
  // VS Code ve la carpeta nueva
  M.on("#v-ag, #v-au", 36.1, "flex");
  M.clase("#v-ag", 36.1, "ar-f dir nuevo");
  M.clase("#v-au", 36.1, "ar-f nuevo");
  M.archivo("#v-au", 36.1, 0.2);

  // zoom fuera → clic en auditor.md → se abre
  M.camReset(CAM, 35.9, 0.6);
  M.curIn(CUR, 36.0, { x: p.au.x + 300, y: p.au.y + 190 });
  M.curTo(CUR, 36.1, p.au, 0.55);
  M.clic(CUR, 36.75);
  const tOpen = 36.8;
  M.clase("#v-ag", tOpen, "ar-f dir");
  M.seleccionar("#v-au", tOpen, "ar-f sel");
  M.clase("#tb-reg", tOpen, "v-tab");
  M.on("#tb-au", tOpen, "flex");
  M.off("#ed-reg", tOpen); M.on("#ed-au", tOpen);
  M.fout(`#${CUR}`, 37.0, 0.3);
  // resumen de Claude (abajo, fuera del encuadre)
  M.off("#spw", 37.4); reg(37.4, "#spw", "none");
  M.respuesta("#x3", 37.4, "flex"); reg(37.4, "#x3", "flex");

  // zoom sostenido: name / description / tools: Read, Glob, Grep … "Solo lees; no creas, editas ni borras nada."
  M.camL(CAM, 36.95, sEd, p.ed1.x, ycEd, 0.9);

  // ---------- filas cortadas por el borde superior del panel: se ocultan (una terminal no muestra media fila: una franja del fondo tapa la fila cortada) ----------
  evs.sort((a, b) => a.t - b.t);
  const term = document.querySelector("#v-term"), hijos = [...document.querySelector("#flow").children], tocados = new Set();
  const rgT = document.createRange();
  let hPrev = 0;
  const revisa = (t) => {
    const top = term.getBoundingClientRect().top;
    let corte = top;
    hijos.forEach((h) => {
      const r = h.getBoundingClientRect();
      if (!(r.height > 0 && r.top < top && r.bottom > top)) return;
      const w = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) {
        rgT.selectNodeContents(n);
        for (const q of rgT.getClientRects()) if (q.top < top && q.bottom > top) corte = Math.max(corte, q.bottom);
      }
    });
    const hh = Math.round((corte - top) / 1.25 * 10) / 10;   // px de CSS de la terminal
    if (hh !== hPrev) { tl.set("#tmask", { height: hh }, t); hPrev = hh; }
  };
  revisa(0);
  for (let i = 0; i < evs.length;) {
    const t = evs[i].t;
    while (i < evs.length && evs[i].t - t < 0.001) { evs[i].el.style.display = evs[i].disp; tocados.add(evs[i].el); i++; }
    revisa(t);
  }
  tocados.forEach((el) => { el.style.display = ""; });
});
