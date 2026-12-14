// 06 · Momento wow: VS Code (fin de la 05) → Reveal in Finder → Finder → Safari con la propuesta real de Casa Marea →
// recorrido por secciones (cada parada encuadrada para que no se corte ninguna línea) → comparación editorial
// "Pedido rápido" / "Pedido completo" con recortes grandes de las dos capturas, fila por fila.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const $ = (s) => document.querySelector(s);

  // ---------- medición ----------
  const pv = M.medir({ fila: ["#x-pc", 0.3, 0.5], ctx: "#ctx", reveal: ["#ctx-i2", 0.3, 0.5] }, {
    antes: () => {
      const w = $("#x-pc").getBoundingClientRect().width / SC;
      M.posicionarJunto("#ctx", "#x-pc", w * 0.3, 11);       // el menú se abre con la esquina en la punta del cursor
    },
  });
  const pf = M.medir({ ic: ["#fd-pc svg", 0.5, 0.5] });
  const IDS = ["head", "diag", "alcA", "alcB", "crono", "invA", "invB", "pasos"];
  const SCROLL = { head: 0, diag: 459, alcA: 793, alcB: 892, crono: 1388, invA: 1810, invB: 2154, pasos: 2870 };
  const mapa = {};
  IDS.forEach((k) => { mapa[k + "T"] = [`#st-${k}`, 0.5, 0]; mapa[k + "B"] = [`#st-${k}`, 0.5, 1]; });
  const ps = M.medir(mapa);
  // encuadre exacto de cada parada: zoom = alto de pantalla / alto del bloque, centro del bloque con el scroll aplicado
  const parada = (k, t, d) => {
    const S = SCROLL[k], top = ps[k + "T"].y, bot = ps[k + "B"].y;
    tl.to("#cm", { y: -S, duration: d, ease: "power2.inOut" }, t);
    M.cam("cam", t, 864 / (bot - top), { x: ps[k + "T"].x, y: (top + bot) / 2 - S }, d);
  };
  const foco = (sel, t0, t1) => { M.fin(sel, t0, 0.35); M.fout(sel, t1, 0.3); };

  M.ocultar(["#mb-f", "#mb-s", "#a-fd", "#a-sf"], 0);

  // ---------- 0 · la propuesta recién creada → clic derecho → Reveal in Finder ----------
  M.cam("cam", 0.4, 1.6, { x: pv.fila.x + 120, y: pv.fila.y + 90 }, 0.8);
  M.curIn("cur", 0.5, { x: 700, y: 600 });
  M.curTo("cur", 0.7, pv.fila, 0.75);
  const tRc = 1.65;
  M.clicDerecho("cur", tRc);
  M.seleccionar("#x-pc", tRc + 0.05, "ex-r n1 sel");
  M.menu("#ctx", tRc + 0.05);
  M.cam("cam", tRc + 0.1, 1.6, { x: pv.ctx.x - 60, y: pv.ctx.y - 70 }, 0.6);
  M.curTo("cur", tRc + 0.45, pv.reveal, 0.5);
  M.resaltar("#ctx-i2", tRc + 0.95);
  M.clic("cur", tRc + 1.15);
  M.cerrar("#ctx", tRc + 1.25, 0);

  // ---------- Finder en propuestas/ → doble clic → Safari (la página ya pintada; la barra de carga corre encima) ----------
  const tFd = tRc + 1.45;
  M.cambiarApp(tFd, { menubar: "#mb-c", app: "#a-vs" }, { menubar: "#mb-f", app: "#a-fd" });
  M.seleccionar("#fd-pc", tFd, "fd-item sel");
  M.cam("cam", tFd, 1.5, { x: 0, y: 0 }, 0);   // corte a Finder acercado y anclado arriba a la izquierda: menú, barra lateral, "propuestas" y el archivo
  M.curTo("cur", tFd + 0.35, pf.ic, 0.7);
  M.dobleClic("cur", tFd + 1.3);
  const tSf = tFd + 1.9;
  M.cambiarApp(tSf, { menubar: "#mb-f", app: "#a-fd" }, { menubar: "#mb-s", app: "#a-sf" });
  M.camReset("cam", tSf, 0.5);
  M.cargar("sf", tSf, 0.8);
  M.curTo("cur", tSf + 0.2, { x: 1330, y: 720 }, 0.7);
  M.fout("#cur", tSf + 0.9, 0.3);

  // ---------- 1–6 · recorrido de la propuesta ----------
  let t = tSf + 1.3;                     // ≈ 6,2 s
  parada("head", t, 1.0);                // marca de Nodo · Casa Marea · Para: Valentina Ríos · 30 de octubre de 2026
  t += 4.4;
  parada("diag", t, 1.4);                // 2. Diagnóstico con sus palabras
  foco("#fx-quote", t + 2.4, t + 5.2);   // "Es la plata que más me duele."
  t += 5.4;
  parada("alcA", t, 1.2);                // 3. Alcance · Incluye
  t += 3.6;
  parada("alcB", t, 1.0);                // Botón "Reservar"… / No incluye: el motor de reservas
  foco("#fx-boton", t + 1.2, t + 4.6);
  foco("#fx-motor", t + 2.3, t + 4.6);
  t += 4.8;
  parada("crono", t, 1.2);               // 4. Cronograma: semanas 1–3
  foco("#fx-box", t + 2.0, t + 5.2);     // antes del 15 de diciembre
  t += 5.4;
  parada("invA", t, 1.2);                // 5. Inversión · pago único
  foco("#fx-tot", t + 1.6, t + 4.4);     // Total $2.975.000
  M.exito(t + 1.6);
  t += 4.6;
  parada("invB", t, 0.9);                // Mensualidad
  foco("#fx-men", t + 1.2, t + 4.0);     // Total mensual $3.570.000
  t += 4.2;
  parada("pasos", t, 1.5);               // 7. Siguientes pasos
  foco("#fx-paso", t + 2.0, t + 4.8);    // Revisión de la propuesta con su socio
  t += 5.0;

  // ---------- 7 · comparación editorial: la cámara acompaña cada fila y al final se abre a las cuatro ----------
  const tC = t;                          // ≈ 43,7 s
  const FILAS = [
    ["f1", ["#mA"], "#rA-lab", ["#nA"], "#gA-lab"],
    ["f2", ["#mB"], "#rB-lab", ["#nB1", "#nB2"], "#gB-lab"],
    ["f3", ["#mC"], "#rC-lab", ["#nC1", "#nC2"], "#gC-lab"],
    ["f4", ["#mD"], "#rD-lab", ["#nD1", "#nD2", "#nD3"], "#gD-lab"],
  ];
  const mc = { hT: ["#cmp-h", 0.5, 0] };
  FILAS.forEach(([f]) => {
    mc[f + "L"] = [`#${f}-l > *`, 0, 0]; mc[f + "Lb"] = [`#${f}-l > *`, 0, 1];
    mc[f + "R"] = [`#${f}-r > *`, 1, 0]; mc[f + "Rb"] = [`#${f}-r > *`, 1, 1];
  });
  const pc = M.medir(mc);
  // encuadre del par izquierda ↔ derecha (la primera fila incluye los títulos de columna); px de 1080p → /SC para M.cam
  const encuadre = (f, i) => {
    const x0 = pc[f + "L"].x, x1 = pc[f + "R"].x;
    const y0 = i === 0 ? pc.hT.y : Math.min(pc[f + "L"].y, pc[f + "R"].y) - 22;   // 22: la etiqueta asoma sobre la tarjeta
    const y1 = Math.max(pc[f + "Lb"].y, pc[f + "Rb"].y);
    const s = Math.min(1.75, 1800 / (x1 - x0), 960 / (y1 - y0));
    return { s, p: { x: (x0 + x1) / 2 / SC, y: (y0 + y1) / 2 / SC } };
  };
  const marca = (sels, lab, t0) => {
    tl.fromTo(sels, { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "power2.out" }, t0);
    M.pop(lab, t0 + 0.3, 0.3);
  };
  // orden de la narración: precios → servicios → hotel genérico → el dato. Las cuatro filas están desde el principio al 55 %
  // (nunca hay cuadro vacío); la cámara va a cada par, la fila se enciende y entran sus marcas.
  FILAS.forEach(([f, am, amL, ok, okL], i) => {
    const t0 = tC + i * 5.0;
    const e = encuadre(f, i);
    if (i === 0) {
      M.cam("cam2", tC, e.s, e.p, 0);    // la comparación entra ya encuadrada en la primera fila
      M.fin("#cmp", tC, 0.45);
      M.sonido(tC, "whoosh", { db: -6 });
      tl.set(`#${f}`, { opacity: 1 }, tC);
    } else {
      M.cam("cam2", t0 - 0.3, e.s, e.p, 0.9);
      tl.to(`#${FILAS[i - 1][0]}`, { opacity: 0.55, duration: 0.4 }, t0 - 0.2);
      tl.to(`#${f}`, { opacity: 1, duration: 0.4 }, t0 - 0.1);
    }
    marca(am, amL, t0 + 1.1);            // tuvo que suponer
    marca(ok, okL, t0 + 2.4);            // de dónde salió el dato real
  });
  tl.to(FILAS.map(([f]) => `#${f}`), { opacity: 1, duration: 0.5 }, tC + 20.0);
  M.camReset("cam2", tC + 20.0, 1.3);    // plano general con las cuatro filas, quieto hasta el final
});
