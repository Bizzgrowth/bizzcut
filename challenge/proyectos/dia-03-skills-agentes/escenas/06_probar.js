// 06 · Pruébala: pedido a Clínica Sonríe → Skill(facturar) sola → Read de las fuentes → Write FE-0143 → registro →
// resumen (retención y total) → explorador → Reveal in Finder → Safari (fe-0143.png) → registro.csv con la fila nueva
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const SC = M.SC;
  const $ = (s) => document.querySelector(s);

  // ---------- medición (cuatro pasadas: el transcript y el VS Code cambian de forma) ----------
  // 0 · estado inicial: la caja del prompt bajo el banner
  const p0 = M.medir({ inp: "#t-in" });
  // 1 · con el permiso de escritura abierto
  const p1 = M.medir({ perm: "#t-perm", q: "#t-perm-q" },
    { mostrar: ["#t-u", "#g-tx", "#g-sk", "#g-r1", "#g-r2", "#g-r3", "#g-r4", "#g-r5", "#g-wr", "#t-perm"] });
  // 2 · transcript antes del resumen (todavía cabe: no hay scroll)
  const p2 = M.medir({
    u: ["#t-umsg", 0, 0.5], uR: ["#t-umsg", 1, 0.5], tx: "#t-tx", sk1: "#g-sk-1", sk2: "#g-sk-2",
    r1: "#g-r1-1", r5: "#g-r5-2", wr2: "#t-wr2", bs1: "#t-bs1", bs3: "#t-bs3",
  }, { mostrar: ["#t-u", "#g-tx", "#g-sk", "#g-r1", "#g-r2", "#g-r3", "#g-r4", "#g-r5", "#g-wr", "#t-wr2", "#g-bs", "#t-bs2", "#t-spin"] });
  // 3 · con el resumen la terminal hace scroll (contenido pegado abajo) + explorador con FE-0143 + menú contextual
  const p3 = M.medir({
    a0: "#a-0", a1: "#a-1", a4: "#a-4", sub: "#a-sub", ret: "#a-ret", tot: "#a-tot", a5: "#a-5",
    fe: ["#x-fe", 0.25, 0.5], ctx: "#ctx", reveal: ["#ctx-i2", 0.3, 0.5],
    fdFe: "#fd-fe svg", num: "#h-num", cli: "#h-cli", res: "#h-res", items: "#h-items", tot2: "#h-tot", pago: "#h-pago", card: "#h-card",
  }, {
    mostrar: ["#t-u", "#g-tx", "#g-sk", "#g-r1", "#g-r2", "#g-r3", "#g-r4", "#g-r5", "#g-wr", "#t-wr2", "#g-bs", "#t-bs2", "#g-ans"],
    antes: () => {
      $("#v-term").style.justifyContent = "flex-end";
      $("#x-fe").style.display = "flex";
      const w = $("#x-fe").getBoundingClientRect().width / SC;
      M.posicionarJunto("#ctx", "#x-fe", w * 0.3, 11);    // el menú se abre con la esquina en la punta del cursor
    },
  });
  $("#v-term").style.justifyContent = "";
  $("#x-fe").style.display = "none";
  // 4 · VS Code con registro.csv abierto (el panel deja de estar maximizado)
  const PANEL_H = 290;
  const p4 = M.medir({ rg: ["#x-rg", 0.3, 0.5], l1: ["#rg-l1", 0, 0.5], l7: ["#rg-l7", 0, 0.5], l8: ["#rg-l8", 0, 0.5], l9: ["#rg-l9", 0, 0.5], l9fin: ["#rg-l9 .ti", 1, 0.5], l9vis: ["#rg-l9 .t", 1, 0.5] }, {
    antes: () => {
      $("#v .v-ed").style.display = "flex";
      $("#v-panel").style.flex = `0 0 ${PANEL_H}px`;
      $("#x-fe").style.display = "flex";
    },
  });
  $("#v .v-ed").style.display = "none";
  $("#v-panel").style.flex = "1";
  $("#x-fe").style.display = "none";

  const L = p2.u.x - 2;                                      // borde izquierdo del texto de la terminal
  const cw = (p2.uR.x - p2.u.x) / $("#t-umsg").textContent.length;   // ancho de un carácter (mono)
  const ajusta = (chars, max) => Math.min(max, (1920 - 80) / (chars * cw * SC));   // zoom máximo sin cortar la línea
  const largo = (sel) => $(sel).textContent.replace(/\s+$/, "").length;

  M.ocultar(["#mb-f", "#mb-s", "#a-fd", "#a-sf", "#ctx", "#cur", "#fac"], 0);

  // ---------- 1 · se escribe el pedido (≈ 0,5–4,6 s) ----------
  M.camL("cam", 0.4, 1.9, L, p0.inp.y - 10, 1.0);
  const tA = M.type("#t-askA", 1.5, 0.034);                  // primera mitad a ritmo humano
  const tB = M.type("#t-askB", tA + 0.05, 0.022);            // segunda mitad, más rápida
  const tE = tB + 0.45;
  M.enter(tE);
  M.off(["#t-askA", "#t-askB"], tE);
  M.on("#t-u", tE);
  M.on("#t-spin", tE);                                       // el spinner sigue bajo la última línea hasta la respuesta
  M.camL("cam", tE + 0.1, ajusta(largo("#t-tx"), 1.9), L, (p2.u.y + p2.sk2.y) / 2, 0.8);

  // ---------- 2 · decide usar la skill y se carga sola (zoom sostenido) ----------
  M.respuesta("#g-tx", tE + 1.1);
  const tS = tE + 2.0;
  M.lineas(["#g-sk"], tS);
  M.camL("cam", tS + 0.9, 2.3, L, (p2.sk1.y + p2.sk2.y) / 2, 0.8);   // Skill(facturar) bien grande

  // ---------- 3 · lee empresa, clientes, tarifas, registro y plantilla ----------
  const tR = tS + 3.6;
  M.camL("cam", tR, 1.75, L, (p2.r1.y + p2.r5.y) / 2, 0.9);
  M.lineas(["#g-r1", "#g-r2", "#g-r3", "#g-r4", "#g-r5"], tR + 0.5, 0.55);

  // ---------- 4 · escribe la factura (permiso real de Claude Code) ----------
  const tW = tR + 3.9;
  M.spin("sp", tE, tW);
  M.lineas(["#g-wr"], tW);
  M.off(["#t-inw", "#t-spin"], tW);                          // mientras se ve el permiso no hay spinner ni caja
  M.dialogo("#t-perm", tW + 0.05);
  M.on("#t-perm", tW + 0.05);
  M.camL("cam", tW + 0.05, 1.6, L, p1.perm.y + 20, 0.8);
  const tY = tW + 1.9;
  M.enter(tY);
  M.permiso("#t-perm", tY);
  M.on("#t-wr2", tY);
  M.clase("#d-wr", tY, "dot ok");
  M.on("#t-inw", tY);
  M.on("#t-spin", tY);
  M.on("#x-fe", tY + 0.15, "flex");
  M.archivo("#x-fe", tY + 0.15);                              // VS Code ve el archivo nuevo

  // ---------- 5 · anota la fila en el registro ----------
  const tB1 = tY + 1.0;
  M.lineas(["#g-bs"], tB1);
  M.camL("cam", tB1 - 0.1, ajusta(largo("#t-bs1"), 1.9), L, (p2.bs1.y + p2.bs3.y) / 2, 0.8);
  M.lineas(["#t-bs2"], tB1 + 0.9);
  M.clase("#d-bs", tB1 + 0.9, "dot ok");

  // ---------- 6 · resumen real: número, vencimiento y la cuenta (retención y total) ----------
  const tA0 = tB1 + 2.8;
  M.spin("sp", tY, tA0);
  M.off("#t-spin", tA0);
  M.respuesta("#g-ans", tA0);
  tl.set("#v-term", { justifyContent: "flex-end" }, tA0);    // la terminal hace scroll hasta abajo
  M.camL("cam", tA0, ajusta(largo("#a-1"), 1.9), L, (p3.a0.y + p3.a4.y) / 2, 0.8);   // FE-0143 · fecha · vencimiento
  const tT = tA0 + 3.6;
  M.camL("cam", tT, 2.3, L, (p3.sub.y + p3.tot.y) / 2, 1.0);    // tabla: retención y total, grandes
  M.exito(tT + 0.6);
  // la frase completa del cierre ("el cliente aplica retención… por eso se descontó el 4 %"), sin cortar a la derecha
  const sPar = Math.min(1.9, (1920 - 80) / (142 * cw * SC));
  const tPar = tT + 3.2;
  M.camL("cam", tPar, sPar, L, (p3.tot.y + p3.a5.y) / 2, 0.9);

  // ---------- 7 · la factura en el explorador → Reveal in Finder ----------
  const tX = tPar + 3.4;
  M.camReset("cam", tX, 0.8);
  M.cam("cam", tX + 0.9, 1.6, { x: p3.fe.x + 120, y: p3.fe.y + 60 }, 0.8);
  M.curIn("cur", tX + 1.0, { x: 620, y: 600 });
  M.curTo("cur", tX + 1.2, p3.fe, 0.75);
  M.clicDerecho("cur", tX + 2.15);
  M.seleccionar("#x-fe", tX + 2.2, "ex-r n1 sel");
  M.menu("#ctx", tX + 2.2);
  M.cam("cam", tX + 2.25, 1.6, { x: p3.ctx.x - 60, y: p3.ctx.y - 70 }, 0.6);
  M.curTo("cur", tX + 2.7, p3.reveal, 0.5);
  M.resaltar("#ctx-i2", tX + 3.2);
  M.clic("cur", tX + 3.4);
  M.cerrar("#ctx", tX + 3.5, 0);

  // ---------- 8 · Finder → doble clic → Safari ----------
  const tF = tX + 3.7;
  M.cambiarApp(tF, { menubar: "#mb-c", app: "#a-vs" }, { menubar: "#mb-f", app: "#a-fd" });
  M.seleccionar("#fd-fe", tF, "fd-item sel");
  M.camReset("cam", tF, 0);                                   // corte limpio al cambiar de app
  // Finder sin zoom: se ve la ventana entera con su barra de menú completa (wifi, batería, fecha y hora)
  M.curTo("cur", tF + 0.4, p3.fdFe, 0.7);
  M.dobleClic("cur", tF + 1.45);
  const tSf = tF + 2.05;
  M.cambiarApp(tSf, { menubar: "#mb-f", app: "#a-fd" }, { menubar: "#mb-s", app: "#a-sf" });
  M.camReset("cam", tSf, 0.5);
  M.cargar("sf", tSf, 0.8);
  M.fin("#fac", tSf + 0.55, 0.25);
  M.curTo("cur", tSf + 0.3, { x: 1330, y: 700 }, 0.8);
  M.fout("#cur", tSf + 1.3, 0.3);

  // ---------- 9 · recorrido de la factura: número y fechas → cliente → resolución → ítems → totales → pago ----------
  const tP = tSf + 2.0;
  M.cam("cam", tP, 1.85, p3.num, 1.0);                        // FE-0143 · emisión · vencimiento · 30 días
  const tC = tP + 3.2;
  M.cam("cam", tC, 1.85, { x: p3.cli.x + 40, y: p3.cli.y }, 0.9);   // cliente con NIT
  const tRs = tC + 2.7;
  M.cam("cam", tRs, 1.85, p3.res, 0.9);                       // resolución DIAN y rango
  const S = 200;                                              // scroll suave (px lógicos)
  const tI = tRs + 2.7;
  tl.to("#fac", { y: -S, duration: 1.3, ease: "power2.inOut" }, tI);
  M.cam("cam", tI, 1.65, { x: p3.items.x, y: p3.items.y - S }, 1.3);   // los dos ítems
  const tTo = tI + 3.0;
  M.cam("cam", tTo, 2.1, { x: p3.tot2.x, y: p3.tot2.y - S }, 0.9);     // retención y total a pagar
  const tPg = tTo + 3.8;
  M.cam("cam", tPg, 1.6, { x: p3.pago.x, y: p3.pago.y - S }, 0.9);     // forma de pago

  // ---------- 10 · de vuelta en VS Code: la fila nueva en registro.csv ----------
  const tV = tPg + 2.8;
  // como cambiarApp, pero sin que el fromTo deje VS Code invisible desde el segundo 0 (immediateRender)
  M.sonido(tV + 0.15, "cambiar_app");
  tl.set("#mb-s", { opacity: 0 }, tV);
  tl.set("#mb-c", { opacity: 1 }, tV);
  tl.to("#a-sf", { opacity: 0, duration: 0.3 }, tV);
  tl.fromTo("#a-vs", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.3, ease: M.E, immediateRender: false }, tV);
  M.camReset("cam", tV, 0);
  M.cam("cam", tV + 0.1, 1.5, { x: p4.rg.x + 140, y: p4.rg.y + 40 }, 0.8);
  M.curIn("cur", tV + 0.2, { x: 640, y: 620 });
  M.curTo("cur", tV + 0.4, p4.rg, 0.75);
  const tK = tV + 1.3;
  M.clic("cur", tK);
  M.seleccionar("#x-fe", tK + 0.05, "ex-r n1");
  M.seleccionar("#x-rg", tK + 0.05, "ex-r n1 sel");
  tl.set("#v .v-ed", { display: "flex" }, tK + 0.05);          // abrir un archivo devuelve el panel a su alto
  tl.set("#v-panel", { flex: `0 0 ${PANEL_H}px` }, tK + 0.05);
  M.fout("#cur", tK + 0.5, 0.3);
  M.camL("cam", tK + 0.6, 2.0, p4.l1.x + 36 / (SC * 2.0), (p4.l7.y + p4.l9.y) / 2, 1.0);   // FE-0141 … FE-0143 (la nueva, abajo)
  // scroll horizontal del editor (como con el trackpad) y la cámara acompaña hasta el final de la fila 9:
  // …,2397750,2026-11-27,pendiente
  const N = Math.max(0, p4.l9fin.x - p4.l9vis.x + 10);
  const tH = tK + 3.3;
  tl.to("#rg-code .ti", { x: -N, duration: 1.4, ease: "power2.inOut" }, tH);
  M.cam("cam", tH, 2.0, { x: p4.l9vis.x - 300, y: (p4.l7.y + p4.l9.y) / 2 }, 1.4);
  // calma hasta el final (≈ 3 s sobre la cifra y "pendiente")
});
