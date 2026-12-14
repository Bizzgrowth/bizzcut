// 07 · Lo que entregó el equipo: index.html → Reveal in Finder → Safari (landing real, cinco paradas) → VS Code →
// Open Preview del calendario (tabla + publicación) → Open Preview de la guía (reglas + plantilla) → los tres entregables.
// Todo punto de cámara y cursor sale de M.medir; las paradas de las capturas, de las cajas medidas sobre las imágenes.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam", CUR = "cur";
  const $ = (s) => document.querySelector(s);
  const VH = 864, LH = 15;

  // ---------- medición ----------
  const vEd = $("#v .v-ed"), panel = $("#v-panel");
  const edSt = vEd.getAttribute("style") || "", paSt = panel.getAttribute("style");
  // VS Code con el panel maximizado (como termina 06): filas del explorador y menús contextuales
  const pv = M.medir({ idx: ["#x-idx", 0.3, 0.5], ctx: "#ctx", reveal: ["#ctx-i2", 0.3, 0.5],
                       fin: ["#flow", 0.5, 1], termB: ["#v-term", 0.5, 1], termT: ["#v-term", 0, 0], fl: ["#flow", 0, 0] }, {
    antes: () => { const w = $("#x-idx").getBoundingClientRect().width / SC; M.posicionarJunto("#ctx", "#x-idx", w * 0.3, 11); },
  });
  const posMenu = (fila) => {
    const r = M.medir({ f: [fila, 0.3, 0.5], m: ["#ctxm", 0, 0], op: ["#ctxm-i2", 0.3, 0.5] }, {
      antes: () => { const w = $(fila).getBoundingClientRect().width / SC; M.posicionarJunto("#ctxm", fila, w * 0.3, 11); },
    });
    return r;
  };
  const mCal = posMenu("#x-cal"), mGu = posMenu("#x-gu");
  const falta = pv.fin.y - (pv.termB.y - 6), off = (((pv.fl.y - pv.termT.y) % LH) + LH) % LH;
  const sobra = falta > 0 ? off + LH * Math.ceil((falta - off) / LH - 1e-6) : 0;
  // panel restaurado (al abrir la vista previa): botón de cerrar el panel
  const pr = M.medir({ x: ["#p-x", 0.5, 0.5] }, { antes: () => { vEd.style.display = "flex"; panel.setAttribute("style", "height:316px"); } });
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  // panel cerrado, editor a toda la altura: vista previa
  const pp = M.medir({ pg: ["#pv-cal-pg", 0, 0], ed: ["#pv-cal", 0, 0], edB: ["#pv-cal", 0, 1], gpg: ["#pv-gu-pg", 0, 0], ex: ["#x-en", 0, 0],
                       exB: ["#x-pr", 0, 1], exR: [".v-side", 1, 0], tabs: ["#v .v-tabs", 0, 0] },
    { mostrar: ["#w-cal", "#w-gu"], antes: () => { vEd.style.display = "flex"; panel.style.display = "none"; } });
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  // Finder y Safari
  const pf = M.medir({ ic: ["#fd-idx svg", 0.5, 0.5], lp: ["#lp", 0, 0], pageT: ["#sf-page", 0, 0], pageB: ["#sf-page", 0, 1] });
  // plano "explorador + terminal enteros" (panel maximizado): de la izquierda de la pantalla al final de las 100 columnas;
  // alto = filas enteras de la terminal (el borde de abajo cae entre dos líneas)
  const sobraT = (pv.fl.y - sobra);                                 // tope de la primera línea, ya desplazada
  const dere = pv.fl.x + 100 * 12 * 0.6021 + 14;
  const sX0 = 1920 / (dere * SC);
  let hX = 864 / sX0;
  const k0 = Math.ceil((24 + hX - sobraT) / LH);
  hX = sobraT + LH * k0 - 24;
  const sX = 864 / hX;
  const planoEx = (t, d = 0.8) => M.camL(CAM, t, sX, 0, 24 + hX / 2, d);

  M.ocultar(["#mb-f", "#mb-s", "#a-fd", "#a-sf", "#ctx", "#ctxm", `#${CUR}`], 0);
  tl.set("#flow", { y: -sobra }, 0);
  tl.set("#v-term", { clipPath: `inset(0 0 ${(pv.termB.y - pv.termT.y) % LH}px 0)` }, 0);
  M.spin("sp", 0, 3.2);
  // el revisor sigue leyendo (herramientas reales) mientras abrimos la landing
  M.off("#ag-r-s0", 0); M.on("#ag-r-s3", 0, "inline");

  // ---------- 1 · index.html → clic derecho → Reveal in Finder ----------
  planoEx(0.3);
  M.curIn(CUR, 0.5, { x: pv.idx.x + 420, y: pv.idx.y + 260 });
  M.curTo(CUR, 0.7, pv.idx, 0.75);
  const tRc = 1.65;
  M.clicDerecho(CUR, tRc);
  M.seleccionar("#x-idx", tRc + 0.05, "ex-r f2 sel");
  M.menu("#ctx", tRc + 0.05);
  M.curTo(CUR, tRc + 0.45, pv.reveal, 0.5);
  M.resaltar("#ctx-i2", tRc + 0.95);
  M.clic(CUR, tRc + 1.15);
  M.cerrar("#ctx", tRc + 1.25, 0);

  // ---------- Finder en web/ → doble clic en index.html → Safari (la página ya pintada) ----------
  const tFd = tRc + 1.45;
  M.cambiarApp(tFd, { menubar: "#mb-c", app: "#a-vs" }, { menubar: "#mb-f", app: "#a-fd" });
  M.seleccionar("#fd-idx", tFd, "fd-item sel");
  M.cam(CAM, tFd, 1.5, { x: 0, y: 0 }, 0);
  M.curTo(CUR, tFd + 0.35, pf.ic, 0.7);
  M.dobleClic(CUR, tFd + 1.3);
  const tSf = tFd + 1.9;                                            // ≈ 5.0
  M.cambiarApp(tSf, { menubar: "#mb-f", app: "#a-fd" }, { menubar: "#mb-s", app: "#a-sf" });
  M.camReset(CAM, tSf, 0.5);
  M.cargar("sf", tSf, 0.8);
  M.curTo(CUR, tSf + 0.2, { x: 1330, y: 720 }, 0.7);
  M.fout(`#${CUR}`, tSf + 0.9, 0.3);

  // ---------- recorrido de la landing: cinco paradas, todas con la columna entera (zoom 1,35) ----------
  const PAR = { 1: [0, 640], 2: [602, 1242], 3: [1400, 2040], 4: [1942, 2582], 5: [2427, 3067] };
  const visibleH = pf.pageB.y - pf.pageT.y, maxS = 3067 - visibleH;
  const cx = pf.lp.x + 768;
  const parada = (k, t, d) => {
    const [a, b] = PAR[k];
    const S = Math.max(0, Math.min(maxS, Math.max(b - visibleH, Math.min(a, (a + b) / 2 - visibleH / 2))));
    tl.to("#lp", { y: -S, duration: d, ease: "power2.inOut" }, t);
    M.cam(CAM, t, VH / (b - a), { x: cx, y: pf.lp.y + (a + b) / 2 - S }, d);
  };
  const foco = (sel, t0, t1) => { M.fin(sel, t0, 0.35); M.fout(sel, t1, 0.3); };
  let t = tSf + 1.3;                                                // ≈ 6.3
  parada(1, t, 1.0);                                                // portada: Reservar · Escríbenos por WhatsApp
  foco("#f-btn", t + 1.4, t + 4.0);
  t += 4.4;
  parada(2, t, 1.2);                                                // habitaciones y tarifas
  foco("#f-pre", t + 1.5, t + 5.0);                                 // los tres precios por noche
  M.exito(t + 1.5);
  t += 5.4;
  parada(3, t, 1.1);                                                // qué incluye tu estadía
  t += 3.6;
  parada(4, t, 1.0);                                                // políticas
  t += 3.6;
  parada(5, t, 1.1);                                                // ubicación y contacto + botón flotante de WhatsApp
  foco("#f-con", t + 1.4, t + 4.4);
  t += 4.6;
  M.camReset(CAM, t, 0.9);                                          // la ventana entera: el botón flotante de WhatsApp, fijo abajo
  foco("#fab-ring", t + 1.0, t + 3.6);
  t += 3.9;                                                         // ≈ 31.8

  // ---------- 2 · vuelta a VS Code → clic derecho en el calendario → Open Preview ----------
  const tVs = t;
  // vuelta a VS Code (sigue debajo): Safari se desvanece; sin fromTo para no tapar VS Code antes de tiempo
  M.sonido(tVs + 0.15, "cambiar_app");
  tl.set("#mb-s", { opacity: 0 }, tVs); tl.set("#mb-c", { opacity: 1 }, tVs);
  tl.to("#a-sf", { opacity: 0, duration: 0.3 }, tVs);
  tl.to("#a-vs", { opacity: 1, scale: 1, duration: 0.3 }, tVs);
  planoEx(tVs, 0);
  M.curIn(CUR, tVs + 0.4, { x: mCal.f.x + 420, y: mCal.f.y + 240 });
  M.curTo(CUR, tVs + 0.6, mCal.f, 0.7);
  const tRc2 = tVs + 1.5;
  tl.set("#ctxm", { left: mCal.m.x, top: mCal.m.y }, 0);
  M.clicDerecho(CUR, tRc2);
  M.clase("#x-idx", tRc2, "ex-r f2");
  M.seleccionar("#x-cal", tRc2 + 0.05, "ex-r f2 sel");
  M.menu("#ctxm", tRc2 + 0.05);
  M.curTo(CUR, tRc2 + 0.4, mCal.op, 0.45);
  M.resaltar("#ctxm-i2", tRc2 + 0.85);
  const tOp = tRc2 + 1.05;
  M.clic(CUR, tOp);
  M.cerrar("#ctxm", tOp + 0.1, 0);
  tl.set("#ctxm-i2", { backgroundColor: "rgba(0,0,0,0)", color: "#1d1d1f" }, tOp + 0.2);
  // se abre la vista previa: el panel deja de estar maximizado
  const tAb = tOp + 0.12;
  tl.set("#v .v-ed", { display: "flex" }, tAb);
  tl.set("#v-panel", { attr: { style: "height:316px" } }, tAb);
  M.off("#p-min", tAb); M.on("#p-max", tAb, "inline-flex");
  M.clase("#tb-br", tAb, "v-tab"); M.on("#tb-cal", tAb, "flex");
  M.off("#w-br", tAb); M.on("#w-cal", tAb);
  M.camReset(CAM, tAb + 0.2, 0.7);
  // se cierra el panel para leer la vista previa a toda la altura
  M.curTo(CUR, tAb + 0.4, pr.x, 0.7);
  const tX = tAb + 1.3;
  M.clic(CUR, tX);
  M.off("#v-panel", tX + 0.05);
  M.off("#tg-on", tX + 0.05); M.on("#tg-off", tX + 0.05, "inline-flex");
  M.cerrar("#v-panel", tX + 0.05, 0);
  M.fout(`#${CUR}`, tX + 0.4, 0.3);

  // ---------- vista previa: paradas exactas (columna de 900 entera) ----------
  const visP = pp.edB.y - pp.ed.y;
  const preview = (pg, top, bot, t, d, sel) => {
    const S = Math.max(0, Math.max(bot - visP, Math.min(top, (top + bot) / 2 - visP / 2)));
    tl.to(sel, { y: -S, duration: d, ease: "power2.inOut" }, t);
    const s = Math.min(VH / (bot - top), 1536 / 940);
    M.cam(CAM, t, s, { x: pg.x + 768, y: pg.y + (top + bot) / 2 - S }, d);
  };
  const tC1 = tX + 0.5;                                             // ≈ 32.9
  preview(pp.pg, 1095, 1624, tC1, 1.1, "#pv-cal-pg");               // Resumen del mes
  foco("#cal-r1", tC1 + 1.6, tC1 + 4.0);                            // 1 dic · martes · Reel · Relanzamiento
  const tC2 = tC1 + 4.3;
  preview(pp.pg, 2300, 2829, tC2, 1.3, "#pv-cal-pg");               // publicación 1 con su copy
  foco("#cal-cp", tC2 + 1.7, tC2 + 4.8);

  // ---------- 3 · clic derecho en la guía → Open Preview ----------
  const tG = tC2 + 5.2;                                             // ≈ 42.4
  M.camReset(CAM, tG, 0.8);                                         // pantalla entera: explorador + vista previa, nada cortado
  M.curIn(CUR, tG + 0.3, { x: mGu.f.x + 420, y: mGu.f.y + 240 });
  M.curTo(CUR, tG + 0.5, mGu.f, 0.7);
  const tRc3 = tG + 1.4;
  tl.set("#ctxm", { left: mGu.m.x, top: mGu.m.y }, tRc3 - 0.05);
  M.clicDerecho(CUR, tRc3);
  M.clase("#x-cal", tRc3, "ex-r f2");
  M.seleccionar("#x-gu", tRc3 + 0.05, "ex-r f2 sel");
  M.menu("#ctxm", tRc3 + 0.05);
  M.curTo(CUR, tRc3 + 0.4, mGu.op, 0.45);
  M.resaltar("#ctxm-i2", tRc3 + 0.85);
  const tOp2 = tRc3 + 1.05;
  M.clic(CUR, tOp2);
  M.cerrar("#ctxm", tOp2 + 0.1, 0);
  M.off("#tb-cal", tOp2 + 0.12); M.on("#tb-gu", tOp2 + 0.12, "flex");   // la pestaña de vista previa se reemplaza
  M.off("#w-cal", tOp2 + 0.12); M.on("#w-gu", tOp2 + 0.12);
  M.fout(`#${CUR}`, tOp2 + 0.4, 0.3);
  const tG1 = tOp2 + 0.5;                                           // ≈ 45.4
  preview(pp.gpg, 570, 1099, tG1, 1.1, "#pv-gu-pg");                // Reglas de oro + tono
  foco("#gu-rg", tG1 + 1.5, tG1 + 4.4);
  const tG2 = tG1 + 4.7;
  preview(pp.gpg, 1820, 2349, tG2, 1.3, "#pv-gu-pg");               // 3.2 Precios: la plantilla con su respuesta
  foco("#gu-tp", tG2 + 1.7, tG2 + 5.0);

  // ---------- 4 · cierre: los tres entregables en el explorador, junto a la guía ----------
  const tF = tG2 + 5.4;
  // la vista previa queda en un desplazamiento cuyo borde de arriba y de abajo caen entre dos líneas (bandas medidas en la captura)
  const BANDAS = [[1708, 1724], [1736, 1752], [1842, 1861], [1882, 1900], [1940, 1956], [1994, 2012], [2022, 2040], [2050, 2068], [2106, 2122],
    [2162, 2178], [2224, 2240], [2252, 2268], [2292, 2308], [2352, 2368], [2406, 2422], [2432, 2450], [2462, 2478], [2516, 2532], [2572, 2588],
    [2635, 2652], [2662, 2678]];
  const enBanda = (y) => BANDAS.some(([a, b]) => y > a - 3 && y < b + 3);
  let SF = 1790;
  for (let y = 1756; y < 1838; y++) if (!enBanda(y + visP)) { SF = y; break; }
  tl.to("#pv-gu-pg", { y: -SF, duration: 1.0, ease: "power2.inOut" }, tF);
  const exb = M.medir({ a: ["#x-en", 0, 0], b: ["#x-gu", 0, 1], tr: [".ex-tree", 0, 0], r: [".v-side", 1, 0] },
    { antes: () => { vEd.style.display = "flex"; panel.style.display = "none"; } });
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  tl.set("#exbox", { left: 4, width: exb.r.x - exb.a.x - 10, top: exb.a.y - exb.tr.y - 2, height: exb.b.y - exb.a.y + 4 }, tF);
  M.fin("#exbox", tF + 1.0, 0.4);
  // cerca del árbol: de la barra de actividad al margen blanco de la vista previa (antes de su columna), de AI-CHALLENGE a propuesta
  const ez = M.medir({ sec: ["#v .ex-sec.on", 0, 0], pr: ["#x-gu", 0, 1], side: [".v-side", 0, 0] },
    { antes: () => { vEd.style.display = "flex"; panel.style.display = "none"; } });
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  // arriba justo en la fila AI-CHALLENGE; alto = filas enteras del explorador (22 px), así nada queda cortado
  const xa = ez.side.x - 3, xb = pp.gpg.x + 318 - 12;
  const sW = 1536 / (xb - xa);
  const hT = 22 * Math.max(Math.ceil((ez.pr.y - ez.sec.y) / 22 - 1e-6), Math.ceil(864 / sW / 22 - 1e-6));
  const sT = 864 / hT;
  M.cam(CAM, tF, sT, { x: (xa + xb) / 2, y: ez.sec.y + hT / 2 }, 1.1);
  window.__t07 = { tRc, tFd, tSf, tVs, tOp, tX, tC1, tC2, tG, tG1, tG2, tF, sT, sX, fin: tF + 1.4 };
});
