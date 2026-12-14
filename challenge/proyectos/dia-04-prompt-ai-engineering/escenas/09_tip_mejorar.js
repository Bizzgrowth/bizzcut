// 09 · Tip final (meta-prompting, run5): sesión nueva con notas_reunion.md abierto arriba y la terminal abajo → se escribe
// el pedido corto → en otra línea, la frase de mejora (marca dorada) → Enter → clic real en "Maximize Panel Size" →
// Bash(ls -R) · Read ×2 → respuesta real acortada: Prompt mejorado (recuadro en Objetivo y Reglas) → Lo que me falta saber
// (recuadro en "¿Quién firma?") → supuestos → calma en el mismo plano. Todo medido con M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const HS = ["h1", "h2", "h3"];
  const HERR = [...HS.map((h) => `#${h}`), ...HS.map((h) => `#${h}-2`)];
  const LH = 15;                                             // alto de línea de la terminal (lógicos)
  const BLOQUES = ["u1", "h1", "h2", "h3", "h1-2", "h2-2", "h3-2", "a-0", "a-pm", "bq-0", "bq-obj", "bq-ctx", "bq-c1", "bq-c2", "bq-reg", "bq-r1", "bq-r2", "bq-r3", "bq-r4",
    "a-lf", "a-mb", "a-b1", "a-b2", "a-sp", "tb", "a-fin"];

  // ---------- medición por estados (el transcript crece y la terminal "hace scroll") ----------
  const estado = (mapa, mostrar = [], ocultar = [], letras = []) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    const chars = letras.flatMap((s) => $$(s + " .c"));
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termT: ["#v-term", 0.5, 0], termB: ["#v-term", 0.5, 1] }, {
      mostrar,
      antes: () => { ocultos.forEach((e) => (e.style.display = "none")); chars.forEach((c) => (c.style.display = "inline")); },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    chars.forEach((c) => (c.style.display = ""));
    r.sobra = Math.max(0, r.fin.y - (r.termB.y - 6));
    return r;
  };

  // --- panel restaurado (editor arriba con notas_reunion.md, terminal abajo) ---
  // A · pedido + frase de mejora escritos en la caja
  const sA = estado({
    izq: ["#in-ped", 0, 0.5], pedR: ["#tw-ped", 1, 0.5], panelB: ["#v-panel", 0.5, 1],
    l24: ["#en-l24", 0, 0], edV: ["#en .ed-view", 0, 0], max: ["#p-max", 0.5, 0.5],
  }, ["#in-ped", "#in-mej"], ["#in-vacio"], ["#tw-ped", "#tw-mej"]);
  // A2 · recién enviado (mensaje + spinner, aún con el panel restaurado)
  const sA2 = estado({}, ["#u1", "#t-spin"]);
  const L = sA.izq.x - 2;                                     // borde izquierdo del texto de la terminal
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));   // zoom máximo sin cortar a la derecha

  // --- panel maximizado (se mide así y luego se deja todo como estaba) ---
  const vEd = $("#v .v-ed"), panel = $("#v-panel");
  const edSt = vEd.getAttribute("style") || "", paSt = panel.getAttribute("style");
  vEd.style.display = "none"; panel.setAttribute("style", "flex:1");
  // B · herramientas + spinner
  const sB = estado({ u1: ["#u1", 0, 0], spin: ["#t-spin", 0, 1] }, ["#u1", ...HERR, "#t-spin"]);
  // C · la respuesta completa (sin spinner, caja vacía)
  const sC = estado({ a0: ["#a-0", 0, 0], bqR: ["#bq-r3", 1, 0.5], lf: ["#a-lf", 0, 0] }, ["#u1", ...HERR, "#ans"]);
  // rectángulos de cada bloque relativos a #flow (para el recuadro de foco)
  const caja = (() => {
    const mapa = { fo: ["#flow", 0, 0] };
    BLOQUES.forEach((b) => { mapa[b + "T"] = [`#${b}`, 0, 0]; mapa[b + "B"] = [`#${b}`, 1, 1]; });
    return estado(mapa, ["#u1", ...HERR, "#ans"]);
  })();
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);

  M.ocultar(["#cur"], 0);

  // ---------- 0 · plano general → la caja del prompt con su contexto (notas de la reunión arriba) ----------
  // plano de escritura: borde inferior en el fondo del panel; el editor se desplaza para que "## Presupuesto y decisión"
  // (socio, "esta semana", "Enviar la propuesta… antes del viernes 30") quede entero arriba, con aire.
  const sT = ajusta(sA.pedR.x, 2.3);
  const altoT = 1080 / (SC * sT);
  const fondoT = sA.panelB.y;
  const topeT = fondoT - altoT;
  tl.set("#en-code", { y: Math.min(0, topeT + 18 - sA.l24.y) }, 0);   // la fila 23 (en blanco) arranca justo en el borde
  tl.set("#flow", { y: -sA.sobra }, 0);
  M.camL(CAM, 0.5, sT, L, fondoT - altoT / 2, 1.0);

  // ---------- 1 · se escribe el pedido corto de run5 ----------
  const t1 = 1.6;
  M.off("#in-vacio", t1);
  M.on("#in-ped", t1);
  M.on("#ck-ped", t1, "inline-block");
  const fPed = M.type("#tw-ped", t1 + 0.05, 0.03);

  // ---------- 2 · Shift+Enter y la frase de mejora, más despacio (es lo que importa) → marca dorada ----------
  const tMej = fPed + 1.3;
  M.off("#ck-ped", tMej);
  M.on("#in-mej", tMej);
  M.on("#ck-mej", tMej, "inline-block");
  const fMej = M.type("#tw-mej", tMej + 0.1, 0.04);
  const tOro = fMej + 0.5;
  tl.fromTo("#pz-oro", { "--p": 0 }, { "--p": 100, duration: 0.8, ease: "power2.inOut" }, tOro + 0.3);
  M.clase("#pz-oro", tOro + 0.3, "pz pz-oro b");
  M.sonido(tOro + 0.35, "pop", { db: -4 });
  const tE = tOro + 5.0;

  // ---------- 3 · Enter → clic real en "Maximize Panel Size" → las tres lecturas reales ----------
  M.enter(tE);
  M.off(["#in-ped", "#in-mej", "#ck-mej"], tE);
  M.on("#in-vacio", tE);
  M.on("#u1", tE);
  M.on("#t-spin", tE);
  tl.set("#flow", { y: -sA2.sobra }, tE);
  M.camReset(CAM, tE + 0.1, 0.7);
  M.curIn("cur", tE + 0.4, { x: 1100, y: 640 });
  M.curTo("cur", tE + 0.6, sA.max, 0.6);
  const tMax = tE + 1.35;
  M.clic("cur", tMax);
  tl.set("#v .v-ed", { display: "none" }, tMax + 0.05);
  tl.set("#v-panel", { attr: { style: "flex:1" } }, tMax + 0.05);
  M.off("#p-max", tMax + 0.05); M.on("#p-min", tMax + 0.05, "inline-flex");
  tl.set("#flow", { y: -sB.sobra }, tMax + 0.05);
  M.fout("#cur", tMax + 0.35, 0.3);
  const sTools = ajusta(sA.pedR.x, 1.95);
  M.camL(CAM, tMax + 0.25, sTools, L, (sB.u1.y + sB.spin.y) / 2 - sB.sobra, 0.9);
  const tH = tMax + 0.6;
  HS.forEach((h, i) => {
    const ti = tH + i * 0.6;
    M.lineas([`#${h}`], ti);
    M.clase(`#${h}-d`, ti + 0.35, "dot ok");
    M.on(`#${h}-2`, ti + 0.35);
  });
  M.off("#sp-a", tH + 0.7); M.on("#sp-b", tH + 0.7, "inline");
  const tAns = tH + 2.7;
  M.spin("sp", tE, tAns);

  // ---------- 4 · respuesta ----------
  M.off("#t-spin", tAns);
  M.respuesta("#ans", tAns);
  // encuadres anclados a la rejilla de líneas: el borde superior cae en el hueco sobre el encabezado y, con una escala de
  // n líneas exactas, el inferior también cae entre líneas → nada cortado mientras se sostiene el plano.
  const sLin = (sMax) => 1080 / (SC * LH * Math.ceil(1080 / (SC * LH * sMax)));
  const sR = sLin(ajusta(sC.bqR.x + 8, 2.05));
  const altoV = 1080 / (SC * sR);
  const tT = sC.termT.y;
  const encTop = (t, top, d = 0.9, set = false) => {        // top = borde superior del plano (contenido sin scroll)
    let y = Math.min(sC.sobra, Math.max(0, top - tT));
    if (top - y + altoV > 864) y = Math.min(sC.sobra, Math.max(0, top - (864 - altoV)));
    if (set) tl.set("#flow", { y: -y }, t); else tl.to("#flow", { y: -y, duration: d, ease: "power2.inOut" }, t);
    M.camL(CAM, t + (set ? 0.1 : 0), sR, L, top - y + altoV / 2, d);
  };

  // foco: recuadro suave (borde 2 px terracota + fondo al 8 %) que se mueve al bloque; lo demás al 55 %
  const DER = sC.bqR.x + 8 - caja.fo.x;                      // borde derecho común (fin de las 100 columnas)
  const IZQ = L - 10 - caja.fo.x;
  const rect = (ids, pt = 5, pb = 5) => {
    const top = Math.min(...ids.map((b) => caja[b + "T"].y)) - caja.fo.y - pt;
    const bot = Math.max(...ids.map((b) => caja[b + "B"].y)) - caja.fo.y + pb;
    return { left: IZQ, top, width: DER - IZQ, height: bot - top };
  };
  let focoVisible = false;
  const foco = (t, ids = null, pt = 5, pb = 5) => {
    const on = ids ? BLOQUES.filter((b) => ids.includes(b)).map((b) => `#${b}`) : BLOQUES.map((b) => `#${b}`);
    const off = ids ? BLOQUES.filter((b) => !ids.includes(b)).map((b) => `#${b}`) : [];
    tl.to(on, { opacity: 1, duration: 0.4 }, t);
    if (off.length) tl.to(off, { opacity: 0.55, duration: 0.4 }, t);
    if (!ids) { tl.to("#foco", { opacity: 0, duration: 0.4 }, t); focoVisible = false; return; }
    const r = rect(ids, pt, pb);
    if (focoVisible) tl.to("#foco", { ...r, duration: 0.5, ease: "power2.inOut" }, t);
    else { tl.set("#foco", r, t); tl.to("#foco", { opacity: 1, duration: 0.35 }, t); }
    focoVisible = true;
  };

  // A · al llegar: intro + Prompt mejorado completo (de "● Revisé…" a la última regla)
  encTop(tAns, sC.a0.y - LH, 0.9, true);
  const tObj = tAns + 2.6;
  foco(tObj, ["bq-obj"]);                                                 // Objetivo
  const tReg = tObj + 2.6;
  foco(tReg, ["bq-reg", "bq-r1", "bq-r2", "bq-r3", "bq-r4"]);             // Reglas (las cuatro)

  // B · Lo que me falta saber → Me bloquea 1 y 2 → "¿Quién firma?" → supuestos → calma (mismo plano hasta el final)
  const tLf = tReg + 4.0;
  foco(tLf - 0.2);
  encTop(tLf, sC.lf.y - LH);
  foco(tLf + 0.9, ["a-lf", "a-mb", "a-b1", "a-b2"]);
  const tB2 = tLf + 2.8;
  foco(tB2, ["a-b2"], 2, 5);                                              // pegado a la 1: margen superior mínimo
  const tSp = tB2 + 3.0;
  foco(tSp, ["a-sp", "tb"]);
  const tFin = tSp + 3.2;
  foco(tFin);                                                             // los dos bloqueos + tabla + "Si me confirmas…": calma
  window.__dur09 = 44;
  window.__tiempos09 = { t1, fPed, tMej, fMej, tOro, tE, tMax, tH, tAns, tObj, tReg, tLf, tB2, tSp, tFin };
});
