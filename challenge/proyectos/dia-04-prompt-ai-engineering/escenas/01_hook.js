// 01 · Hook: pedido de una frase → propuesta genérica (pestaña Preview con la captura real) → marcas ámbar →
// pedido completo en la carpeta de Nodo → Write → Reveal in Finder → Safari con la propuesta real → "Pedido rápido / completo".
// Todo medido con M.medir (nada a ojo).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const SC = M.SC;
  const $ = (s) => document.querySelector(s);
  const PANEL_H = 170;                                       // alto del panel cuando se abre la vista previa

  // ---------- medición ----------
  // sesión 1 · caja del prompt y transcript con el panel maximizado
  const p0 = M.medir({ inp: ["#t-in", 0, 0.5] });
  const p1 = M.medir({ u: ["#t-umsg", 0, 0.5], uR: ["#t-umsg", 1, 0.5], wr2: "#t-wr2", a1: ["#a-1", 0, 0.5], ph: "#x-ph .ex-n" },
    { mostrar: ["#t-u", "#g-bs", "#t-bs2", "#g-wr", "#t-wr2", "#g-ans", "#t-spin", "#x-ph"] });
  // sesión 1 · con la pestaña Preview abierta (panel a PANEL_H)
  const abrir = (on) => {
    $("#v .v-ed").style.display = on ? "flex" : "none";
    $("#v-panel").style.flex = on ? `0 0 ${PANEL_H}px` : "1";
  };
  const pv = M.medir({
    top: ["#pv", 0.5, 0], bot: ["#pv", 0.5, 1], qTop: "#q-top", qTopL: ["#q-top", 0, 0.5], qInv: "#q-inv", qInvT: ["#q-inv", 0.5, 0],
  }, { antes: () => abrir(true) });
  abrir(false);
  // sesión 2 · VS Code con notas_reunion.md y Claude Code abajo; después, el explorador con propuestas/ y el menú contextual
  const q0 = M.medir({ term: ["#v2-term", 0.5, 0.5], cm: ["#x2-cm .ex-n", 0.3, 0.5], ctx: "#ctx", reveal: ["#ctx-i2", 0.3, 0.5] }, {
    mostrar: ["#x2-pd", "#x2-cm"],
    antes: () => {
      $("#x2-pd").style.display = "flex"; $("#x2-cm").style.display = "flex";
      const w = $("#x2-cm .ex-n").getBoundingClientRect().width / SC;
      M.posicionarJunto("#ctx", "#x2-cm .ex-n", w * 0.3, 11);   // el menú se abre con la esquina en la punta del cursor
    },
  });
  $("#x2-pd").style.display = "none"; $("#x2-cm").style.display = "none";
  // sesión 2 · estados del transcript (pegado abajo, como cuando la terminal se llena)
  const est = (vis, sels, abajo = true) => {
    const r = M.medir(sels, { antes: () => { vis.forEach(([q, d]) => { $(q).style.display = d; }); if (abajo) $("#v2-term").style.justifyContent = "flex-end"; } });
    vis.forEach(([q]) => { $(q).style.display = q === "#t2-ask" ? "none" : ""; });
    $("#v2-term").style.justifyContent = "";
    return r;
  };
  const SP2 = ["#t2-spin", "block"], K = (n) => [`#k${n}`, "block"], AB = (q) => ({ a: [q, 0, 0], b: [q, 0, 1] });
  const s2in = est([["#t2-ask", "inline"]], { in0: ["#t2-in-l", 0, 0], in1: ["#t2-in-l", 0, 1], panel: ["#v2-panel", 0, 0] }, false);
  const e1 = est([K(1), SP2], AB("#k1"));
  const e2 = est([K(1), K(2), SP2], AB("#k2"));
  const e3 = est([K(1), K(2), K(3), SP2], AB("#k3"));
  const e4 = est([K(1), K(2), K(3), K(4), ["#k4r", "block"], SP2], AB("#k4"));
  const fdp = M.medir({ ic: "#fd-cm svg", side: ["#fd .fd-side, #fd .fd-sb, #fd .fd-body", 0, 0] });
  // Safari · zonas de la captura real
  const sf = M.medir({ page: ["#sf-page", 0, 0], pageB: ["#sf-page", 0, 1], head: "#h-head", diag: "#h-diag", diagT: ["#h-diag", 0.5, 0],
    l70: "#h-70", inv: "#h-inv", invT: ["#h-inv", 0.5, 0], invB: ["#h-inv", 0.5, 1] });

  const L = p0.inp.x;                                        // borde izquierdo del texto de la terminal
  const cw = (p1.uR.x - p1.u.x) / $("#t-umsg").textContent.length;
  const largo = (sel) => $(sel).textContent.replace(/\s+$/, "").length;
  const ajusta = (ancho, max) => Math.min(max, (1920 - 90) / (ancho * SC));
  // vista previa: centro del editor y escalas que dejan la columna de 900 px entera a lo ancho
  const VH = pv.bot.y - pv.top.y, XC = pv.top.x;
  const Z_COL = ajusta(900 + 60, 1.6);                       // ≈1.53: la columna entera con aire
  const enCentro = (yImg) => yImg - VH / 2;                  // scroll que deja una y de la imagen en el centro del editor
  const yInvImg = pv.qInv.y - pv.top.y;                      // centro de "6. Inversión … $28.000.000" en la imagen
  const visZ = (z) => 1080 / (SC * z);                      // alto lógico visible con zoom z
  const S6 = enCentro(pv.qInvT.y - pv.top.y - 28 + visZ(Z_COL) / 2);   // "6. Inversión" con ~40 px de aire arriba
  const yTopImg = pv.qTop.y - pv.top.y;
  // arriba del todo: el encuadre empieza justo bajo las pestañas (ninguna pestaña cortada en el borde)
  const yArriba = pv.top.y + Math.min(visZ(Z_COL) / 2 + 2, VH - visZ(Z_COL) / 2);

  M.ocultar(["#mb-c2", "#a-vs2", "#mb-f", "#a-fd", "#mb-s", "#a-sf", "#ctx", "#cur"], 0);

  // ================= A · el pedido de una frase (0 – 3,5) =================
  // sesión 1: el encuadre abraza el bloque de contenido (banner → caja del prompt) y se abre a medida que crece
  const st1 = (mostrar) => M.medir({ a: ["#t-scr", 0, 0], b: ["#t-inw", 0, 1] }, { mostrar });
  const S0 = st1([]), S1 = st1(["#t-u", "#t-spin"]), S2 = st1(["#t-u", "#g-bs", "#t-bs2", "#t-spin"]);
  const S3 = st1(["#t-u", "#g-bs", "#t-bs2", "#g-wr", "#t-wr2", "#t-spin"]), S4 = st1(["#t-u", "#g-bs", "#t-bs2", "#g-wr", "#t-wr2", "#g-ans"]);
  const cap1 = ajusta(88 * cw, 2.4);                         // líneas de 84 columnas enteras
  const capC = ajusta(60 * cw, 2.8);                         // mientras las líneas son cortas (≤ 56 columnas)
  const panelTop1 = M.medir({ p: ["#v-panel", 0, 0] }).p.y;
  const enc = (S, t, d, cap = cap1) => {
    const z = Math.min(cap, 864 / (S.b.y - S.a.y + 70)), vh = 864 / z;
    let yc = (S.a.y + S.b.y) / 2;
    const top = yc - vh / 2;
    if (top > 0 && top < panelTop1 - 2) yc = panelTop1 - 2 + vh / 2;   // nunca la barra de menú o el título a medias
    M.camL("cam", t, z, L - 6, yc, d);
  };
  enc(S0, 0.4, 1.0, capC);
  const tT = M.type("#t-ask", 1.3, 0.055);
  const tE = tT + 0.35;
  M.enter(tE);
  M.off("#t-ask", tE);
  M.on("#t-u", tE);
  M.on("#t-spin", tE);
  enc(S1, tE + 0.1, 0.6, capC);

  // ================= B · lo hizo: Bash → Write → la vista previa =================
  const tB = tE + 1.0;
  M.lineas(["#g-bs"], tB);
  enc(S2, tB, 0.5, capC);
  M.lineas(["#t-bs2"], tB + 0.45);
  M.clase("#d-bs", tB + 0.45, "dot ok");
  const tW = tB + 1.05;
  M.lineas(["#g-wr"], tW);
  enc(S3, tW, 0.5, capC);
  M.lineas(["#t-wr2"], tW + 0.4);
  M.clase("#d-wr", tW + 0.4, "dot ok");
  M.on("#x-ph", tW + 0.45, "flex");
  M.archivo("#x-ph", tW + 0.45);
  const tR = tW + 1.0;
  M.spin("sp", tE, tR);
  M.off("#t-spin", tR);
  M.respuesta("#g-ans", tR);
  enc(S4, tR, 0.7);

  // clic en el archivo → pestaña Preview (captura real)
  const tX = tR + 1.6;
  M.camReset("cam", tX, 0.7);
  M.curIn("cur", tX + 0.1, { x: 760, y: 560 });
  M.curTo("cur", tX + 0.25, p1.ph, 0.7);
  const tK = tX + 1.1;
  M.clic("cur", tK);
  const tP = tK + 0.05;
  M.seleccionar("#x-ph", tP, "ex-r f sel");
  tl.set("#v .v-ed", { display: "flex" }, tP);
  tl.set("#v-panel", { flex: `0 0 ${PANEL_H}px` }, tP);
  tl.set("#v-term", { justifyContent: "flex-end" }, tP);
  M.fout("#cur", tP + 0.4, 0.3);
  // título y resumen, con la columna entera
  M.cam("cam", tP + 0.15, Z_COL, { x: XC, y: yArriba }, 0.8);
  // recorrido hasta "6. Inversión"
  const tS = tP + 1.5, dS = 2.3;
  tl.to("#pr", { y: -S6, duration: dS, ease: "power2.inOut" }, tS);
  M.cam("cam", tS, Z_COL, { x: XC, y: pv.top.y + VH / 2 }, 0.8);

  // ================= C · lo que tuvo que suponer =================
  const mark = (id, t) => {
    tl.to(`#${id}-bg`, { scaleX: 1, duration: 0.4, ease: "power2.out" }, t);
    M.pop(`#${id}-lab`, t + 0.25, 0.3);
  };
  const Z_MK = Z_COL;                                        // los planos de las marcas: columna entera, ≈ 28 px de etiqueta
  // C1 · el precio
  const tC1 = tS + dS;
  mark("sA", tC1 + 0.2);
  // C2 · el servicio que Nodo no vende (arriba del todo, con el título "…para Hotel")
  const tC2 = tC1 + 2.3;
  tl.to("#pr", { y: 0, duration: 0.9, ease: "power2.inOut" }, tC2);
  M.cam("cam", tC2, Z_MK, { x: XC, y: yArriba }, 0.9);
  mark("sB", tC2 + 1.0);
  // C3 · del hotel, nada: "hotel de 40–120 habitaciones" (vuelve a Inversión, con el precio aún marcado)
  const tC3 = tC2 + 3.1;
  tl.to("#pr", { y: -S6, duration: 0.9, ease: "power2.inOut" }, tC3);
  M.cam("cam", tC3, Z_MK, { x: XC, y: pv.top.y + VH / 2 }, 0.9);
  mark("sC", tC3 + 1.0);

  // ================= D · el pedido completo, en la carpeta de Nodo =================
  const tD = tC3 + 3.4;
  M.cambiarApp(tD, { menubar: "#mb-c1", app: "#a-vs1" }, { menubar: "#mb-c2", app: "#a-vs2" });
  M.camReset("cam", tD, 0);
  // cámara que sigue la terminal: cada bloque centrado, con zoom que deja la línea entera (ajuste a 104 columnas)
  const Zt = ajusta(84 * cw, 2.5);
  const visT = 1080 / (SC * Zt);
  // el encuadre arranca en la cabecera del panel (nada del editor cortado arriba) y, al seguir el transcript,
  // su borde de arriba cae justo sobre el inicio de una línea (15 px), nunca a media línea
  const yPegado = Math.max((s2in.in0.y + s2in.in1.y) / 2, s2in.panel.y + 1 + visT / 2);
  M.camL("cam", tD + 0.25, Zt, s2in.in0.x - 6, yPegado, 0.7);
  M.pegar("#t2-ask", tD + 1.0);
  const tE2 = tD + 2.0;
  M.enter(tE2);
  M.off("#t2-ask", tE2);
  tl.set("#v2-term", { justifyContent: "flex-end" }, tE2);
  M.lineas(["#k1"], tE2);
  M.on("#t2-spin", tE2);
  const LT = s2in.in0.x - 6;
  // la terminal crece hacia abajo: el encuadre se ancla al borde inferior (lo último que llegó, sobre la caja del prompt);
  // el relleno de la terminal deja el borde de arriba entre dos líneas
  const centro = () => 864 - visT / 2;
  // relleno inferior por estado: deja el borde de arriba del encuadre justo entre dos líneas (nunca media línea)
  const relleno = (e, t) => {
    const d = (((e.a.y - (864 - visT) - 1) % 15) + 15) % 15;
    tl.set("#v2-term", { paddingBottom: 4 + d }, t);
  };
  relleno(e1, tE2);
  M.camL("cam", tE2 + 0.05, Zt, LT, centro(e1), 0.6);
  // las preguntas (un vistazo) → la respuesta → escribe
  M.respuesta("#k2", tE2 + 0.9);
  relleno(e2, tE2 + 0.9);
  M.camL("cam", tE2 + 0.9, Zt, LT, centro(e2), 0.6);
  M.lineas(["#k3"], tE2 + 2.4);
  relleno(e3, tE2 + 2.4);
  M.camL("cam", tE2 + 2.4, Zt, LT, centro(e3), 0.6);
  M.lineas(["#k4"], tE2 + 3.3);
  relleno(e4, tE2 + 3.3);
  M.camL("cam", tE2 + 3.3, Zt, LT, centro(e4), 0.5);
  M.lineas(["#k4r"], tE2 + 3.7);
  M.clase("#d2-wr", tE2 + 3.7, "dot ok");
  M.spin("sp2", tE2, tE2 + 4.6);
  M.off("#t2-spin", tE2 + 4.6);
  M.respuesta("#k5", tE2 + 4.6);
  M.on("#x2-pd", tE2 + 3.75, "flex");
  M.on("#x2-cm", tE2 + 3.75, "flex");
  M.archivo("#x2-pd, #x2-cm", tE2 + 3.75);
  M.clase("#x2-no", tE2 + 3.75, "ex-r f");
  // clic derecho → Reveal in Finder
  const tX2 = tE2 + 4.8;
  M.cam("cam", tX2, 1.6, { x: q0.cm.x + 150, y: q0.cm.y + 150 }, 0.7);
  M.curIn("cur", tX2, { x: q0.cm.x + 380, y: q0.cm.y + 260 });
  M.curTo("cur", tX2 + 0.1, q0.cm, 0.55);
  M.clicDerecho("cur", tX2 + 0.75);
  M.seleccionar("#x2-cm", tX2 + 0.8, "ex-r n1 sel");
  M.menu("#ctx", tX2 + 0.8);
  M.curTo("cur", tX2 + 1.05, q0.reveal, 0.4);
  M.resaltar("#ctx-i2", tX2 + 1.45);
  M.clic("cur", tX2 + 1.6);
  M.cerrar("#ctx", tX2 + 1.7, 0);
  // Finder en propuestas → doble clic
  const tF0 = tX2 + 1.8;
  M.cambiarApp(tF0, { menubar: "#mb-c2", app: "#a-vs2" }, { menubar: "#mb-f", app: "#a-fd" });
  M.seleccionar("#fd-cm", tF0, "fd-item sel");
  M.camReset("cam", tF0, 0);
  M.camL("cam", tF0, 1.7, 0, fdp.ic.y + 60, 0);               // Finder de cerca: barra lateral + el archivo
  M.curTo("cur", tF0 + 0.2, fdp.ic, 0.55);
  M.dobleClic("cur", tF0 + 0.9);

  // ================= E · Safari: la propuesta real de Casa Marea (ya pintada, con la barra de carga encima) =================
  const tSf = tF0 + 1.3;
  M.cambiarApp(tSf, { menubar: "#mb-f", app: "#a-fd" }, { menubar: "#mb-s", app: "#a-sf" });
  M.camReset("cam", tSf, 0);
  M.cargar("sf", tSf, 0.6);
  M.curTo("cur", tSf, { x: 1340, y: 720 }, 0.5);
  M.fout("#cur", tSf + 0.4, 0.2);
  const PH = sf.pageB.y - sf.page.y;
  // encabezado: el nombre del hotel y para quién es
  const tH = tSf + 0.5;
  M.cam("cam", tH, ajusta(820 + 50, 1.75), sf.head, 0.9);
  // diagnóstico: su problema real (encabezado de la sección con aire arriba)
  const tG = tH + 2.5;
  const SD = sf.diagT.y - sf.page.y - 60;
  tl.to("#cm", { y: -SD, duration: 1.0, ease: "power2.inOut" }, tG);
  const zG = ajusta(708 + 50, 1.85);
  M.cam("cam", tG, zG, { x: sf.diag.x, y: sf.page.y + 60 - 40 + (864 / zG) / 2 }, 1.0);   // encabezado con aire arriba, sin la barra
  // inversión: nuestras tarifas y el IVA bien calculado
  const tI = tG + 2.8;
  const SI = sf.invT.y - sf.page.y - 60;
  tl.to("#cm", { y: -SI, duration: 1.1, ease: "power2.inOut" }, tI);
  const zI = ajusta(708 + 50, 1.9);
  M.cam("cam", tI, zI, { x: sf.inv.x, y: sf.page.y + 60 - 28 + (864 / zI) / 2 }, 1.1);

  // ================= F · "Pedido rápido" / "Pedido completo" (calma) =================
  const tZ = tI + 3.8;
  M.fin("#fz", tZ, 0.45);
  M.up("#fzh0, #fzh1", tZ + 0.15);
  [0, 1, 2].forEach((i) => {
    M.up(`#fzl${i}`, tZ + 0.45 + i * 0.45);
    M.up(`#fzr${i}`, tZ + 0.6 + i * 0.45);
  });
  window.__tiempos01 = { tE, tB, tW, tR, tX, tP, tS, tC1, tC2, tC3, tD, tE2, tX2, tF0, tSf, tH, tG, tI, tZ, fin: tZ + 2 };
});
