// 08 · Sesión nueva: la sesión anterior → /exit → clear → claude (banner limpio) → la frase de Academia Puente Norte →
// Bash ×2 → respuesta real de run4 (la frase de las reglas en dorado, zoom sostenido) → preguntas → respuesta de run6 →
// Bash (lee empresa, ejemplo y Casa Marea) → Write con permiso → el archivo aparece en el explorador → resumen con la inversión →
// Reveal in Finder → Safari: encabezado (Para: Camila Restrepo) → inversión. Todo medido con M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];

  // ---------- medición por estados (el transcript cambia y la terminal "hace scroll") ----------
  // estado(mapa, mostrar, ocultar, letras): muestra/oculta lo que haga falta, mide y lo deja todo como estaba
  // cajas de cada línea de texto visible (en px lógicos, sin el scroll de #flow): sirven para que ningún borde de un plano
  // sostenido corte una línea. Las líneas en blanco no cuentan; las tablas cuentan por fila; .w ajustadas, por renglón.
  const cajas = () => {
    const scr = $("#v-term").closest(".screen").getBoundingClientRect();
    const out = [];
    const caja = (el, n = 1) => {
      const r = el.getBoundingClientRect();
      if (!r.height) return;
      const t = (r.top - scr.top) / SC, h = r.height / SC;
      for (let k = 0; k < n; k++) out.push([t + (k * h) / n, t + ((k + 1) * h) / n]);
    };
    $$("#v-term .tr").forEach((el) => {
      if (el.querySelector(".tr")) return;                       // contenedor: cuentan sus hijos
      if (el.querySelector("table")) { el.querySelectorAll("tr").forEach((tr) => caja(tr)); return; }
      if (!el.textContent.trim()) return;                        // línea en blanco
      const h = el.getBoundingClientRect().height / SC;
      caja(el, Math.max(1, Math.round(h / 15)));
    });
    ["#v-panel .p-h", "#v .v-title"].forEach((q) => caja($(q)));
    ["#ban", "#oban"].forEach((q) => { const e = $(q); if (e && e.offsetParent) caja(e); });   // el banner (con Clawd) es un solo bloque
    return out;
  };
  let lineas = [];
  const estado = (mapa, mostrar = [], ocultar = [], letras = [], extra = null) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    const chars = letras.flatMap((s) => $$(s + " .c"));
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termB: ["#v-term", 0.5, 1] }, {
      mostrar,
      antes: (P) => {
        ocultos.forEach((e) => (e.style.display = "none"));
        chars.forEach((c) => (c.style.display = "inline"));
        if (extra) extra(P);
        lineas = cajas();
      },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    chars.forEach((c) => (c.style.display = ""));
    r.sobra = Math.max(0, r.fin.y - (r.termB.y - 6));
    r.lines = lineas;
    return r;
  };
  const OLD = ["#old", "#o-exit", "#sh1", "#sh2"];
  const B = (g) => [`#${g}`, `#${g}-2`];
  const IZQ = { izq: ["#flow", 0, 0] };

  // hasta que llega la respuesta, el panel está restaurado: arriba CLAUDE.md (la memoria), abajo la terminal (como en 09)
  const vEd = $("#v .v-ed"), panel = $("#v-panel");
  const edSt = vEd.getAttribute("style") || "", paSt = panel.getAttribute("style");
  const sR = estado({ max: ["#p-max", 0.5, 0.5], main: ["#v .v-main", 0, 0], edV: ["#ec .ed-view", 0, 0], l9: ["#ec-l9", 0, 0] });
  const r1 = estado({}, ["#o-exit", "#sh1"], ["#inw"], ["#tw-clear"]);
  const r2 = estado({}, ["#sh2"], ["#old", "#inw"], ["#tw-claude"]);
  const r3 = estado({}, ["#ban"], OLD);
  const r4 = estado({ inR: ["#in-frase", 1, 0.5] }, ["#ban", "#in-frase"], [...OLD, "#in-vacio"], ["#tw-frase"]);
  // enviada: el transcript crece con cada herramienta (el panel restaurado hace scroll)
  const R5 = [["#ban", "#u1", "#t-spin"], ["#b1"], ["#b1-2"], ["#b2"], ["#b2-2"]]
    .reduce((acc, m) => [...acc, [...(acc.length ? acc[acc.length - 1] : []), ...m]], [])
    .map((m) => estado({}, m, [...OLD, "#b1-2", "#b2-2"].filter((q) => !m.includes(q))));
  // el resto se mide con el panel maximizado
  vEd.style.display = "none"; panel.setAttribute("style", "flex:1");
  // 0 · la sesión anterior con la caja vacía
  const s0 = estado({ ...IZQ, tt: ["#v .v-title", 0.5, 1], inp: ["#t-in", 0, 0.5], cl: ["#x-cl .ex-n", 0.5, 0.5] }, ["#in-exit"], ["#in-vacio"], ["#tw-exit"]);
  const L = s0.izq.x;                                              // borde izquierdo del texto de la terminal
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));   // zoom máximo sin cortar a la derecha
  // 1 · /exit enviado: vuelve zsh y se escribe clear
  const s1 = estado({ sh: ["#sh1", 0, 1] }, ["#o-exit", "#sh1"], ["#inw"], ["#tw-clear"]);
  // 2 · después de clear: terminal vacía con el prompt y `claude`
  const s2 = estado({ sh: ["#sh2", 0, 0.5], ph: ["#v-panel .p-h", 0, 0], shB: ["#sh2", 0, 1] }, ["#sh2"], ["#old", "#inw"], ["#tw-claude"]);
  // 3 · sesión nueva: banner + caja vacía
  const s3 = estado({ ban: ["#ban-1", 0, 0], inB: ["#t-in", 0, 1], banR: ["#ban-1", 1, 0.5] }, ["#ban"], OLD);
  // 4 · la frase escrita
  const s4 = estado({ inT: ["#in-frase", 0, 0], inB: ["#t-in", 0, 1], ban: ["#ban-1", 0, 0], inR: ["#in-frase", 1, 0.5] }, ["#ban", "#in-frase"], [...OLD, "#in-vacio"], ["#tw-frase"]);
  // 5 · enviada: u1 + Bash ×2 + spinner
  const NUEVA = ["#ban", "#u1", ...B("b1"), ...B("b2")];
  const s5 = estado({ u1: ["#u1", 0, 0], b1: ["#b1-1", 0, 0], b2: ["#b2-2", 0, 1], spin: ["#t-spin", 0, 1], b1R: ["#b1-1", 1, 0.5] },
    [...NUEVA, "#t-spin"], OLD);
  // 6 · la respuesta de run4
  const ANS = [...NUEVA, "#ans"];
  const s6 = estado({
    um: ["#u1 .um", 0, 0], a0: ["#a-0", 0, 0], a0b: ["#a-0", 0, 1], a0R: ["#a-0", 1, 0.5], h1: ["#a-h1", 0, 0], a4: ["#a-4", 0, 1],
    h2: ["#a-h2", 0, 0], a7: ["#a-7", 0, 1], b2: ["#b2-1", 0, 0],
  }, ANS, OLD);
  // 7 · se escribe la respuesta
  const s7 = estado({ h2: ["#a-h2", 0, 0], resp: ["#in-resp", 0, 1] }, [...ANS, "#in-resp"], [...OLD, "#in-vacio"], ["#tw-resp"]);
  // 8 · enviada: u2 + Bash + spinner
  const s8 = estado({ u2: ["#u2", 0, 0], spin: ["#t-spin", 0, 1], b3R: ["#b3-1", 1, 0.5] }, [...ANS, "#u2", ...B("b3"), "#t-spin"], OLD);
  // 9 · Write con el permiso abierto (sin spinner ni caja)
  const W = [...ANS, "#u2", ...B("b3"), "#g-wr"];
  const s9 = estado({ w1: ["#wr-1", 0, 0], permB: ["#perm", 0, 1] }, [...W, "#perm"], [...OLD, "#inw"]);
  // 10 · escrito: Wrote 262 lines + spinner + archivo en el explorador
  const s10 = estado({ w1: ["#wr-1", 0, 0], spin: ["#t-spin", 0, 1], pa: ["#x-pa .ex-n", 0.5, 0.5] },
    [...W, "#wr-2", "#t-spin", "#x-pa"], OLD);
  // 11 · resumen con la tabla + menú contextual sobre el archivo nuevo
  const s11 = estado({
    r0: ["#r-0", 0, 0], r1: ["#r-1", 0, 1], r0R: ["#r-0", 1, 0.5], r1R: ["#r-1", 1, 0.5], tbT: ["#r-2", 0, 0], tbB: ["#r-3", 0, 1],
    tbR: ["#tb .cct", 1, 0.5], fila: ["#x-pa", 0.3, 0.5], ctx: "#ctx", reveal: ["#ctx-i2", 0.3, 0.5],
  }, [...W, "#wr-2", "#res", "#x-pa"], OLD, [], () => {
    $("#x-pa").style.display = "flex";
    const w = $("#x-pa").getBoundingClientRect().width / SC;
    M.posicionarJunto("#ctx", "#x-pa", w * 0.3, 11);             // el menú se abre con la esquina en la punta del cursor
  });
  $("#x-pa").style.display = "none";
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  // 12 · Finder y Safari
  const S = 1810;                                                  // scroll de la página hasta la inversión (px lógicos)
  const pf = M.medir({ ic: ["#fd-pa svg", 0.5, 0.5], item: "#fd-pa", head: "#h-head", pg: ["#pg", 0, 0] });
  // marco(t, estado, zoom, arriba, abajo, d, izq): plano sostenido sobre un bloque. Si cabe, lo centra; si no, lo ancla arriba
  // con margen. Ningún borde corta una línea: arriba sube hasta la línea entera; abajo, abre un poco el zoom para incluirla.
  const VH = 864;
  const TOPMIN = s0.tt.y;
  const sEx = Math.min(1.4, (1920 - 20) / ((L + 100 * 7.224 + 12) * SC));   // explorador + terminal enteros a lo ancho
  const marco = (t, st, s, top, bot, d = 0.9, izq = null, ancla = false) => {
    const ls = st.lines.map(([a, b]) => [a - st.sobra, b - st.sobra]);
    top -= st.sobra; bot -= st.sobra;
    let H = VH / s;
    let vt = !ancla && bot - top + 36 <= H ? (top + bot) / 2 - H / 2 : top - (ancla ? 12 : 16);
    for (let k = 0; k < 6; k++) {
      vt = Math.max(TOPMIN, Math.min(VH - H, vt));      // nunca por encima de la barra de título (no corta el menú)
      const cT = ls.find(([a, b]) => a < vt - 0.5 && b > vt + 0.5);
      if (cT) { vt = cT[0] - 4; continue; }
      const cB = ls.find(([a, b]) => a < vt + H - 0.5 && b > vt + H + 0.5);
      if (cB) { H = cB[1] + 4 - vt; if (vt + H > VH) vt = VH - H; continue; }
      break;
    }
    s = VH / H;
    M.camL(CAM, t, s, izq === null ? L : izq, vt + H / 2, d);
  };
  const scroll = (s, t) => tl.set("#flow", { y: -s.sobra }, t);

  M.ocultar(["#mb-f", "#mb-s", "#a-fd", "#a-sf", "#ctx", "#cur"], 0);
  scroll(sR, 0);

  // ---------- 0 · como terminó 07: CLAUDE.md arriba, la sesión anterior abajo → plano de la terminal + el final de CLAUDE.md ----------
  // plano fijo hasta la respuesta: borde inferior en el fondo de la pantalla, izquierda en el borde del editor (números de línea
  // enteros); el zoom se ajusta para que la regla 4 ("No prometas nada que no esté en las notas…", fila 9, la que Claude cita
  // en su respuesta) entre entera bajo el borde superior, con aire.
  const sT = Math.min(2.0, (1920 - 30) / ((L + 100 * 7.224 + 12 - sR.main.x) * SC), VH / (VH - sR.l9.y));   // borde justo en la fila 9
  const HT = VH / sT, vtT = VH - HT;
  const planoT = (t, d) => M.camL(CAM, t, sT, sR.main.x + 4, vtT + HT / 2, d);
  planoT(0.5, 1.0);

  // ---------- 1 · /exit → zsh → clear → claude ----------
  const tX = 1.8;
  M.off("#in-vacio", tX); M.on("#in-exit", tX);
  const fX = M.type("#tw-exit", tX + 0.05, 0.09);
  const eX = fX + 0.4;
  M.enter(eX);
  M.off(["#inw", "#in-exit"], eX); M.on("#o-exit", eX); M.on("#sh1", eX + 0.25);
  M.off("#tn-c", eX + 0.25); M.on("#tn-z", eX + 0.25, "inline");
  scroll(r1, eX);
  const fC = M.type("#tw-clear", eX + 0.8, 0.08);
  const eC = fC + 0.35;
  M.enter(eC);
  M.off(["#old", "#o-exit", "#sh1"], eC); M.on("#sh2", eC);
  scroll(r2, eC);
  const fL = M.type("#tw-claude", eC + 0.6, 0.09);
  const eL = fL + 0.35;
  M.enter(eL);
  M.off("#sh2", eL + 0.1);
  M.on("#ban", eL + 0.1); M.on(["#inw", "#in-vacio"], eL + 0.1);
  M.off("#tn-z", eL + 0.1); M.on("#tn-c", eL + 0.1, "inline");
  scroll(r3, eL + 0.1);

  // ---------- 2 · la frase de una línea ----------
  const tF = eL + 2.9;                                             // el banner limpio, quieto ~2,8 s
  M.off("#in-vacio", tF); M.on("#in-frase", tF);
  scroll(r4, tF);
  const fF = M.type("#tw-frase", tF + 0.05, 0.036);
  const eF = fF + 0.45;
  M.enter(eF);
  M.off("#in-frase", eF); M.on("#in-vacio", eF);
  M.on(["#u1", "#t-spin"], eF);
  scroll(R5[0], eF);
  const tB1 = eF + 1.3;
  [tB1, tB1 + 0.6, tB1 + 1.4, tB1 + 2.0].forEach((t, i) => scroll(R5[i + 1], t));
  ["b1", "b2"].forEach((g, i) => {
    const ti = tB1 + i * 1.4;
    M.lineas([`#${g}`], ti);
    M.clase(`#${g}-d`, ti + 0.6, "dot ok");
    M.on(`#${g}-2`, ti + 0.6);
  });
  M.off("#sp-a", tB1 + 0.5); M.on("#sp-b", tB1 + 0.5, "inline");
  const tA = tB1 + 3.6;
  M.spin("sp", eF, tA);
  // llega la respuesta: clic real en "Maximize Panel Size" (medido) y el panel ocupa todo
  M.camReset(CAM, tA - 1.6, 0.7);                                  // plano completo: se ve el botón y el clic
  M.curIn("cur", tA - 1.3, { x: 1100, y: 640 });
  M.curTo("cur", tA - 1.1, sR.max, 0.6);
  const tMax = tA - 0.25;
  M.clic("cur", tMax);
  tl.set("#v .v-ed", { display: "none" }, tMax + 0.05);
  tl.set("#v-panel", { attr: { style: "flex:1" } }, tMax + 0.05);
  M.off("#p-max", tMax + 0.05); M.on("#p-min", tMax + 0.05, "inline-flex");
  M.clase("#x-cl", tMax + 0.05, "ex-r n0 f act");                // el foco pasa a la terminal
  scroll(s5, tMax + 0.05);
  M.fout("#cur", tMax + 0.3, 0.3);

  // ---------- 3 · la respuesta: "Las reglas no me dejan prometer…" (dorado, zoom sostenido) ----------
  M.off("#t-spin", tA);
  M.respuesta("#ans", tA);
  scroll(s6, tA);
  const sA = ajusta(s6.a0R.x, 2.05);
  marco(tMax + 0.1, s6, sA, s6.um.y, s6.a0b.y, 1.0, null, true);    // desde el pedido "Escribe la propuesta…": el banner queda fuera
  const tO = tA + 1.6;
  tl.fromTo("#oro", { "--p": 0 }, { "--p": 100, duration: 1.1, ease: "power2.inOut" }, tO);
  M.sonido(tO + 0.05, "pop", { db: -4 });
  const tQ = tO + 4.6;
  marco(tQ, s6, sA, s6.h1.y, s6.a4.y, 0.9);                         // Me bloquean: 1 a 4
  const tS = tQ + 4.2;
  marco(tS, s6, sA, s6.h2.y, s6.a7.y, 0.9);                         // Puedo suponerlas + cierre

  // ---------- 4 · la respuesta (run6) ----------
  const tR = tS + 3.0;
  M.off("#in-vacio", tR); M.on("#in-resp", tR);
  scroll(s7, tR);
  marco(tR, s7, sA, s7.h2.y, s7.resp.y, 0.8);
  const fR = M.type("#tw-resp", tR + 0.4, 0.018);
  const eR = fR + 0.45;
  M.enter(eR);
  M.off("#in-resp", eR); M.on("#in-vacio", eR);
  M.on(["#u2", "#t-spin"], eR);
  M.off("#sp-b", eR); M.on("#sp-c", eR, "inline");
  scroll(s8, eR);
  marco(eR + 0.1, s8, ajusta(s8.b3R.x, 1.9), s8.u2.y, s8.spin.y, 0.8);
  const tB3 = eR + 1.3;
  M.lineas(["#b3"], tB3);
  M.clase("#b3-d", tB3 + 0.6, "dot ok");
  M.on("#b3-2", tB3 + 0.6);

  // ---------- 5 · Write con permiso → Wrote 262 lines → el archivo aparece en el explorador ----------
  const tW = tB3 + 2.0;
  M.spin("sp", eR, tW);
  M.lineas(["#g-wr"], tW);
  M.off(["#inw", "#t-spin"], tW);
  M.dialogo("#perm", tW + 0.05);
  M.on("#perm", tW + 0.05);
  scroll(s9, tW);
  marco(tW + 0.05, s9, 1.75, s9.w1.y, s9.permB.y, 0.8);
  const tY = tW + 1.9;
  M.enter(tY);
  M.permiso("#perm", tY);
  M.on("#wr-2", tY);
  M.clase("#wr-d", tY, "dot ok");
  M.on(["#inw", "#t-spin"], tY);
  scroll(s10, tY);
  M.on("#x-pa", tY + 0.15, "flex");
  M.archivo("#x-pa", tY + 0.15);
  marco(tY + 0.3, s10, sEx, 0, 0, 0.8, 0);                          // el archivo nuevo en el explorador, con la terminal entera al lado
  const tRes = tY + 3.0;
  M.spin("sp", tY, tRes);

  // ---------- 6 · resumen real con la tabla de inversión ----------
  M.off("#t-spin", tRes);
  M.respuesta("#res", tRes);
  scroll(s11, tRes);
  marco(tRes + 0.05, s11, ajusta(Math.max(s11.r0R.x, s11.r1R.x), 1.9), s11.r0.y, s11.r1.y, 0.9);
  const tT = tRes + 4.2;
  marco(tT, s11, ajusta(s11.tbR.x, 2.0), s11.tbT.y, s11.tbB.y, 1.0);   // inversión: LP, RS y opcionales
  M.exito(tT + 0.6);

  // ---------- 7 · el archivo en el explorador → Reveal in Finder → Safari ----------
  const tX2 = tT + 4.6;
  marco(tX2, s11, sEx, 0, 0, 0.9, 0);                               // explorador + terminal enteros (el menú cabe en el plano)
  M.curIn("cur", tX2 + 0.8, { x: 700, y: 600 });
  M.curTo("cur", tX2 + 1.0, s11.fila, 0.75);
  const tRc = tX2 + 1.95;
  M.clicDerecho("cur", tRc);
  M.seleccionar("#x-pa", tRc + 0.05, "ex-r n1 sel");
  M.menu("#ctx", tRc + 0.05);
  M.curTo("cur", tRc + 0.45, s11.reveal, 0.5);
  M.resaltar("#ctx-i2", tRc + 0.95);
  M.clic("cur", tRc + 1.15);
  M.cerrar("#ctx", tRc + 1.25, 0);
  const tFd = tRc + 1.45;
  M.cambiarApp(tFd, { menubar: "#mb-c", app: "#a-vs" }, { menubar: "#mb-f", app: "#a-fd" });
  M.seleccionar("#fd-pa", tFd, "fd-item sel");
  M.camReset(CAM, tFd, 0);
  M.curTo("cur", tFd + 0.35, pf.ic, 0.7);
  M.dobleClic("cur", tFd + 1.3);
  const tSf = tFd + 1.9;
  M.cambiarApp(tSf, { menubar: "#mb-f", app: "#a-fd" }, { menubar: "#mb-s", app: "#a-sf" });
  M.cargar("sf", tSf, 0.8);
  M.curTo("cur", tSf + 0.3, { x: 1330, y: 700 }, 0.8);
  M.fout("#cur", tSf + 1.2, 0.3);

  // ---------- 8 · la propuesta: encabezado → diagnóstico → inversión ----------
  // Encuadres elegidos sobre la captura (px lógicos de la página) para que ningún borde corte una línea; cada encabezado
  // de sección entra entero con aire arriba. pg = borde superior de la página en pantalla; cx = centro de la tarjeta.
  const pg = pf.pg.y, cx = pf.head.x;
  const pagina = (t, s, arriba, scroll, d) => {                    // arriba: borde superior del plano en la página
    const H = VH / s;
    M.cam(CAM, t, s, { x: cx, y: pg + arriba - scroll + H / 2 }, d);
  };
  const tP = tSf + 1.3;
  const sH = Math.min(2.02, VH / (pg - 24 + 386));                 // de la barra de Safari (bajo el menú) a "Fecha" (antes de "1. Resumen", y 396)
  M.cam(CAM, tP, sH, { x: cx, y: 24 + VH / sH / 2 }, 1.0);              // Propuesta comercial · Para: Camila Restrepo, directora
  const tM = tP + 2.6;
  const S1 = pg + 590 - 190;                                       // "2. Diagnóstico" (y 636) con 46 px de aire
  tl.to("#pg", { y: -S1, duration: 1.2, ease: "power2.inOut" }, tM);
  pagina(tM, VH / 458, 590, S1, 1.2);                             // 590–1048: diagnóstico (1.800 seguidores, 18 de enero) + Incluye (2 ítems enteros)
  const tI = tM + 2.5;
  const S2 = pg + 1878 - 150;
  tl.to("#pg", { y: -S2, duration: 1.4, ease: "power2.inOut" }, tI);
  pagina(tI, 2.025, 1875, S2, 1.4);                                // 1875–2302: "5. Inversión" + pago único ($2.975.000)
  const tU = tI + 3.2;
  pagina(tU, 1.45, 1880, S2, 1.0);                                 // 1880–2476: pago único + mensualidad enteras (calma final)
  window.__t08 = { tMax, eX, eC, eL, tF, eF, tB1, tA, tO, tQ, tS, tR, eR, tW, tY, tRes, tT, tX2, tFd, tSf, tP, tM, tI, tU };
});
