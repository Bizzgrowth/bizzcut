// v2_15 · Sesión nueva (37.57 s). Tiempos = palabras de Dayanne (beats/linea.json − 425.43), relativos al 0:
//  "Claude" 1.03 · "leerlo automáticamente" 1.75–2.89 · "prueba" 6.87 · "cerrar la conversación anterior" 7.82–8.96 ·
//  "abrir una sesión completamente nueva" 9.62–11.18 · "pedir una propuesta para otro cliente" 12.30–14.46 ·
//  "en una sola instrucción" 14.46–16.07 · "¿Y qué pasó?" 16.21 · "Mira" 17.49 · "conoce nuestra empresa" 18.75 ·
//  "utiliza las tarifas" 19.77–20.69 · "respeta nuestras reglas" 20.85–22.04 · "no tuvimos que explicarlo todo
//  nuevamente" 22.17–24.17 · "El contexto lo construye de una vez" 24.20–26.70 · CORTE 26.70 a Chrome ·
//  "aprovechar cada vez" 27.83–29.01 · "carpeta… proyecto" 30.65–32.23 · "esto es lo que realmente convierte" 32.52.
// Todo lo que mira la cámara y el cursor sale de la medición (nada a ojo). La terminal sube por scroll, como el CLI.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const CAM = "cam", CUR = "cur", SC = 1.25, CORTE = 26.7;
  const LR = 11;                                       // "## Reglas que siempre se respetan" en bizzgrowth/CLAUDE.md (v4)

  const T = {
    curIn: 0.12, clic: 0.85, abre: 0.9, camE: 0.95, scrollE: 1.4, hl: 2.2, scroll2: 3.7,
    camT: 6.85, x0: 7.6, exitEnter: 8.3, cl0: 8.7, clEnter: 9.4, banner: 9.55, nbox: 9.7, nboxFin: 11.6,
    tipo: 10.0, tipoFin: 14.55, enter: 15.2,
    b1: 16.3, b1r: 16.4, b2: 16.65, b2r: 16.75, ans: 17.15,
    mkEm: 18.75, mkTa: 19.97, mkRe: 21.11,
    pega: 22.3, enter2: 22.75, camFin: 23.25, write: 23.45, writeR: 23.55, arbol: 23.75, res: 24.3,
  };

  // ---------- utilidades de medición ----------
  const scr = () => $("#s1 .screen").getBoundingClientRect();
  const yL = (px) => (px - scr().top) / SC;
  const xL = (px) => (px - scr().left) / SC;
  const renglones = (raiz, recorte) => {
    const out = [], w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT), rg = document.createRange();
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      if (!n.textContent.trim()) continue;
      rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) {
        if (!r.height) continue;
        const a = yL(r.top), b = yL(r.bottom);
        if (recorte && (b <= recorte[0] || a >= recorte[1])) continue;
        out.push([a, b, xL(r.left), xL(r.right)]);
      }
    }
    return out;
  };
  const libre = (iv, y) => iv.every(([a, b]) => y <= a + 0.5 || y >= b - 0.5);

  // estados de la sesión nueva (#flow2): qué se ve en cada momento
  const MOSTRAR = { "#nb": "block", "#u2": "flex", "#b1": "block", "#b1-r": "block", "#b2": "block", "#b2-r": "block",
    "#ans": "flex", "#u3": "flex", "#w2": "block", "#w2-r": "block", "#a2": "flex", "#spl": "flex", "#in2": "block" };
  const cs2 = $$("#in2-a .c");
  const BASE = ["#nb", "#in2"];
  const RESP = [...BASE, "#u2", "#b1", "#b1-r", "#b2", "#b2-r", "#ans"];
  // estado original (estilos en línea del HTML) para volver a él después de medir
  const ORIG = Object.fromEntries([...Object.keys(MOSTRAR), "#in2-ph", "#in2-b"].map((s) => [s, $(s).style.display]));
  const poner2 = (e, off = 0) => {
    Object.keys(MOSTRAR).forEach((s) => { $(s).style.display = e ? (e.ver.includes(s) ? MOSTRAR[s] : "none") : ORIG[s]; });
    if (e) { $("#flow").style.display = "none"; $("#flow2").style.display = "block"; }
    else { $("#flow").style.display = ""; $("#flow2").style.display = "none"; }
    $("#in2-ph").style.display = e ? (e.ph ? "" : "none") : ORIG["#in2-ph"];
    const n = e ? e.n || 0 : 0;
    cs2.forEach((c, i) => { c.style.display = i < n ? "inline" : ""; });
    $("#in2-b").style.display = e ? (e.pega ? "inline" : "none") : ORIG["#in2-b"];
    $("#flow2").style.transform = off ? `translateY(${-off}px)` : "";
    $("#flow").style.transform = "";
  };

  // ---------- medición ----------
  const m = {};
  M.medir({}, {
    antes: (P) => {
      m.termTop = P("#v-term", 0.5, 0).y;
      m.termBot = P("#v-term", 0.5, 1).y - 8;
      m.panelTop = P("#v-panel", 0.5, 0).y;
      m.termL = P("#v-term", 0, 0.5).x + 20;
      m.termR = P("#v-term", 1, 0.5).x - 20;
      const desplaz = (caja, flujo) => {
        const need = Math.max(0, P(caja, 0.5, 1).y - m.termBot);
        const iv = renglones($(flujo));
        let off = Math.ceil(need);
        while (off > 0 && !libre(iv, m.termTop + off) && off < need + 30) off++;
        return off;
      };

      // --- sesión anterior (#flow): el estado final de v2_14
      poner2(null);
      m.off1 = desplaz("#in1", "#flow");

      // --- sesión nueva (#flow2)
      m.ivN = [];   // renglones de la sesión nueva mientras se encuadra arriba (banner → lectura de la carpeta)
      const d2 = (e, juntar) => {
        poner2(e); const off = desplaz("#in2", "#flow2");
        if (juntar) { poner2(e, off); m.ivN.push(...renglones($("#flow2"), [m.termTop, m.termBot + 8])); }
        return off;
      };
      m.offN = d2({ ver: BASE, ph: true }, true);
      poner2({ ver: BASE, n: 0 });
      m.saltos = [];
      let alto = P("#in2", 0.5, 1).y;
      cs2.forEach((c, i) => {
        c.style.display = "inline";
        const y = P("#in2", 0.5, 1).y;
        if (y > alto + 4) { m.saltos.push(i); alto = y; }
      });
      m.offTipo = m.saltos.map((i) => d2({ ver: BASE, n: i + 1 }, true));
      d2({ ver: BASE, n: cs2.length }, true);
      m.off3 = d2({ ver: [...BASE, "#u2", "#spl"] }, true);
      m.off4 = d2({ ver: [...BASE, "#u2", "#b1", "#b1-r", "#spl"] }, true);
      m.off5 = d2({ ver: [...BASE, "#u2", "#b1", "#b1-r", "#b2", "#b2-r", "#spl"] }, true);
      m.off6 = d2({ ver: RESP });
      m.off7 = d2({ ver: RESP, pega: true });
      m.off8 = d2({ ver: [...RESP, "#u3", "#spl"] });
      m.off9 = d2({ ver: [...RESP, "#u3", "#w2", "#w2-r", "#spl"] });
      m.off10 = d2({ ver: [...RESP, "#u3", "#w2", "#w2-r", "#a2"] });
      // en el estado de la respuesta: ¿se ven las tres marcas dentro de la terminal?
      poner2({ ver: RESP }, m.off6);
      m.mk = ["#mk-em", "#mk-re", "#mk-ta"].map((s) => [P(s, 0.5, 0).y, P(s, 0.5, 1).y]);
      m.ansIv = renglones($("#flow2"), [m.termTop, m.termBot + 8]);
      poner2(null);

      // --- el editor con CLAUDE.md (ajuste de línea), para el zoom a "## Reglas que se respetan siempre"
      $("#ed1").style.display = "none"; $("#ed2").style.display = "block";
      m.edL = P("#ec", 0, 0).x;
      m.edcTop = P("#v .v-edc", 0.5, 0).y; m.edcBot = P("#v .v-edc", 0.5, 1).y;
      m.tabsTop = P("#v .v-tabs", 0.5, 0).y;
      // "## Reglas que siempre se respetan" (línea LR) arriba del editor; luego baja, por renglones enteros, hasta la regla 5
      m.reglasTxt = $("#ec-L" + LR).textContent;
      m.scrollE = P("#ec-L" + LR, 0.5, 0).y - P("#ec-L1", 0.5, 0).y + 4;
      const need2 = P("#ec-L" + (LR + 6), 0.5, 1).y - m.edcBot + 6;
      m.scrollE2 = m.scrollE + Math.max(0, Math.ceil((need2 - m.scrollE) / 20) * 20);
      const filas = [];
      for (let k = LR; k <= LR + 6; k++) filas.push(...renglones($("#ec-L" + k)));
      m.edR = Math.max(...filas.map((f) => f[3]));
      // renglones del editor ya bajado (para el borde de arriba del encuadre de la terminal) y de las pestañas/título
      $("#ec").style.transform = `translateY(${-m.scrollE2}px)`;
      m.ivEd = renglones($("#ec"), [m.edcTop, m.edcBot]).concat(renglones($("#v .v-tabs")), renglones($("#v .v-title")));
      $("#ec").style.transform = "";
      $("#ed1").style.display = ""; $("#ed2").style.display = "none";
      // renglones de la sesión anterior tal como se ve al principio (para el borde de abajo del encuadre del editor)
      poner2(null);
      $("#flow").style.transform = `translateY(${-m.off1}px)`;
      m.ivT1 = renglones($("#flow"), [m.termTop, m.termBot + 8]).concat(renglones($("#v .p-h")));
      $("#flow").style.transform = "";

      // --- explorador y cursor
      m.rowCl = P("#ar-cl", 0, 0.5); m.rowCl.x += 64;
      m.edMid = P("#v .v-edc", 0.62, 0.55);
    },
  });
  if (m.saltos.length < 1) throw new Error("v2_15: el prompt debería ocupar al menos dos renglones");
  if (!/^\s*\d+\s*## Reglas que siempre se respetan/.test(m.reglasTxt)) throw new Error("v2_15: la línea " + LR + " no es la de las reglas: " + m.reglasTxt);
  m.mk.forEach(([a, b], i) => { if (a < m.termTop || b > m.termBot + 8) throw new Error("v2_15: la marca " + i + " queda fuera de la terminal"); });

  // ---------- encuadres (k = px reales por px lógico; origen 0 0) ----------
  const clampX = (x, s) => Math.min(0, Math.max(1920 - 1920 * s, x));
  const clampY = (y, s) => Math.min(0, Math.max(1080 - 1080 * s, y));
  // F_T · la terminal de lado a lado (k = px reales por px lógico), anclada abajo; el borde de arriba entre renglones del editor
  const k = Math.min(1.62, (1920 - 48) / (m.termR - m.termL));
  if (17 * k < 20 || 13 * k < 20) throw new Error("v2_15: texto por debajo de 20 px reales");
  const hF = 1080 / k, S = k / SC, X = clampX(24 - m.termL * k, S);
  let topT = null;
  for (let t = 864 - hF; t >= m.termBot + 8 - hF; t -= 0.25) if (libre(m.ivEd, t)) { topT = t; break; }
  if (topT == null) throw new Error("v2_15: el borde de arriba del encuadre de la terminal corta un renglón del editor");
  const FT = { scale: S, x: X, y: -topT * k };
  // F_E · el mismo zoom, arriba: pestañas + CLAUDE.md; el borde de abajo cae entre renglones de la terminal
  let topE = null;
  for (let t = m.tabsTop - 2; t >= m.tabsTop - 14; t -= 0.25) if (libre(m.ivEd, t) && libre(m.ivT1, t + hF)) { topE = t; break; }
  if (topE == null) throw new Error("v2_15: no hay encuadre del editor sin renglones cortados");
  const FE = { scale: S, x: X, y: -topE * k };
  // F_N · sesión nueva: el mismo zoom arriba (CLAUDE.md encima, la sesión limpia debajo), sin medio cuadro vacío
  let topN = null;
  for (let t = m.tabsTop - 2; t >= m.tabsTop - 14; t -= 0.25) if (libre(m.ivEd, t) && libre(m.ivN, t + hF)) { topN = t; break; }
  if (topN == null) throw new Error("v2_15: no hay encuadre de la sesión nueva sin renglones cortados");
  const FN = { scale: S, x: X, y: -topN * k };
  if (X + m.edR * k > 1412) throw new Error("v2_15: las reglas invaden la esquina TR: " + Math.round(X + m.edR * k));
  const ir = (t, F, d, ease = "power2.inOut") => tl.to("#" + CAM, { ...F, duration: d, ease }, t);
  window.__e15 = { m, k, FE, FT, topE, topT, topN };

  // ======================================================================= 0 · el estado final de v2_14
  gsap.set("#" + CAM, { scale: 1, x: 0, y: 0 });
  tl.set("#" + CAM, { scale: 1, x: 0, y: 0 }, 0);
  tl.set("#flow", { y: -m.off1 }, 0);
  tl.set(["#in1-c"], { opacity: 1 }, 0);
  M.parpadeo("#in1-c", 0.1, T.x0, 1);

  // ---------- 1 · clic en CLAUDE.md → se abre; zoom al editor; se baja hasta las reglas ----------
  M.curIn(CUR, T.curIn, { x: m.edMid.x, y: m.edMid.y });
  M.curTo(CUR, T.curIn + 0.05, m.rowCl, 0.62);
  M.clic(CUR, T.clic);
  M.clase("#ar-cl", T.abre - 0.04, "ar-f e15-sel");
  M.clase("#ar-nr", T.abre - 0.04, "ar-f");
  M.on("#tb-cl", T.abre, "flex");
  M.clase("#tb-cl", T.abre, "v-tab on e15-prev");
  M.clase("#tb-nr", T.abre, "v-tab");
  M.off("#ed1", T.abre); M.on("#ed2", T.abre);
  M.archivo("#ed2", T.abre, 0.12);
  ir(T.camE, FE, 0.9);
  M.curTo(CUR, T.scrollE - 0.35, { x: m.edMid.x - 120, y: m.edMid.y - 30 }, 0.35);
  tl.to("#ec", { y: -m.scrollE, duration: 0.7, ease: "power2.out" }, T.scrollE);      // trackpad
  M.fout("#" + CUR, T.scrollE + 0.8, 0.25);
  M.clase("#ec-L" + LR, T.hl, "cl hl");
  tl.to("#ec", { y: -m.scrollE2, duration: 1.3, ease: "sine.inOut" }, T.scroll2);   // recorre las cinco reglas

  // ---------- 2 · a la terminal: /exit ----------
  ir(T.camT, FT, 0.75);
  const fx = M.type("#in1-a", T.x0, 0.09);
  tl.set("#in1-c", { opacity: 1 }, T.x0);
  M.off("#in1-h", T.x0 + 0.1); M.on("#sug", T.x0 + 0.1, "flex");
  M.parpadeo("#in1-c", fx + 0.03, T.exitEnter, 1);
  M.enter(T.exitEnter);

  // la conversación anterior se cierra: terminal limpia con el prompt de zsh
  M.off("#flow", T.exitEnter + 0.08); M.on("#flow2", T.exitEnter + 0.08);
  M.off("#tl-c", T.exitEnter + 0.08); M.on("#tl-z", T.exitEnter + 0.08, "inline");
  tl.set("#in2", { display: "none" }, 0);
  M.parpadeo("#zs-c", T.exitEnter + 0.08, T.cl0, 1);
  const fc = M.type("#zs-a", T.cl0, 0.085);
  M.parpadeo("#zs-c", fc + 0.03, T.clEnter, 0);
  M.enter(T.clEnter);

  // ---------- 3 · claude → sesión nueva: banner + caja vacía ----------
  M.off("#tl-z", T.banner); M.on("#tl-c", T.banner, "inline");
  M.respuesta("#nb", T.banner);
  M.on("#in2", T.banner);
  M.off("#in2-c2", 0);
  M.parpadeo("#in2-c", T.banner, T.tipo, 1);
  tl.set("#flow2", { y: -m.offN }, T.banner);
  ir(T.banner - 0.05, FN, 0.8);                        // "sesión completamente nueva": CLAUDE.md arriba, la sesión debajo
  tl.fromTo("#nbox", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power2.out" }, T.nbox);
  tl.to("#nbox", { opacity: 0, duration: 0.5 }, T.nboxFin);

  // ---------- 4 · la frase EXACTA de v3_run4 ----------
  M.off("#in2-ph", T.tipo); M.off("#in2-c", T.tipo); M.on("#in2-c2", T.tipo, "inline-block");
  const n = cs2.length, paso = (T.tipoFin - T.tipo) / n;
  let ts = M.tiemposTecleo(cs2.map((c) => c.textContent), T.tipo, paso);
  const kk = ((n - 1) * paso) / Math.max(1e-6, ts[n - 1] - T.tipo);
  ts = ts.map((x) => T.tipo + (x - T.tipo) * kk);
  M.type("#in2-a", T.tipo, paso);
  tl.set("#in2-c2", { opacity: 1 }, T.tipo);
  m.saltos.forEach((i, j) => tl.set("#flow2", { y: -m.offTipo[j] }, ts[i]));
  M.parpadeo("#in2-c2", T.tipoFin + 0.05, T.enter, 1);

  // ---------- 5 · Enter → spinner → lee la carpeta → la respuesta real de v3_run4 ----------
  M.enter(T.enter);
  M.off("#in2-a", T.enter);
  M.on("#u2", T.enter, "flex");
  M.on("#spl", T.enter + 0.02, "flex");
  M.spin("sp", T.enter + 0.02, T.ans);
  tl.set("#flow2", { y: -m.off3 }, T.enter);
  M.parpadeo("#in2-c2", T.enter + 0.1, T.pega, 1);
  M.respuesta("#b1", T.b1); M.on("#b1-r", T.b1r);
  tl.set("#flow2", { y: -m.off4 }, T.b1);
  M.respuesta("#b2", T.b2); M.on("#b2-r", T.b2r);
  tl.set("#flow2", { y: -m.off5 }, T.b2);
  ir(T.ans - 0.55, FT, 0.6);                           // baja a la terminal entera para la respuesta
  M.off("#spl", T.ans);
  M.respuesta("#ans", T.ans, "flex");
  tl.set("#flow2", { y: -m.off6 }, T.ans);
  tl.to(["#u2"], { opacity: 0.62, duration: 0.5 }, T.ans + 0.3);

  // ---------- 6 · las marcas, al ritmo de "empresa · tarifas · reglas" ----------
  const marcar = (sel, t) => {
    tl.fromTo(sel, { "--p": 0 }, { "--p": 100, duration: 0.6, ease: "power2.inOut" }, t);
    tl.to(sel, { color: "#ffe7b3", duration: 0.35 }, t);
  };
  marcar("#mk-em", T.mkEm);
  marcar("#mk-ta", T.mkTa);
  marcar("#mk-re", T.mkRe);

  // ---------- 7 · la respuesta de v3_run6 (pegada) → Write → aparece en el explorador ----------
  M.pegar("#in2-b", T.pega);
  tl.set("#flow2", { y: -m.off7 }, T.pega);
  M.parpadeo("#in2-c2", T.pega + 0.05, T.enter2, 1);
  M.enter(T.enter2);
  M.off("#in2-b", T.enter2);
  M.on("#u3", T.enter2, "flex");
  M.off("#sp-a", T.enter2); M.on("#sp-b", T.enter2, "inline");
  M.on("#spl", T.enter2 + 0.02, "flex");
  M.spin("sp", T.enter2 + 0.02, T.res);
  tl.set("#flow2", { y: -m.off8 }, T.enter2);
  M.parpadeo("#in2-c2", T.enter2 + 0.1, null, 1);
  M.camReset(CAM, T.camFin, 0.9);
  M.respuesta("#w2", T.write); M.on("#w2-r", T.writeR);
  tl.set("#flow2", { y: -m.off9 }, T.write);
  M.on("#ar-ap", T.arbol, "flex");
  M.clase("#ar-ap", T.arbol, "ar-f e15-nuevo");
  M.clase("#ar-cl", T.arbol, "ar-f");
  M.archivo("#ar-ap", T.arbol, 0.25);
  M.off("#spl", T.res);
  M.respuesta("#a2", T.res, "flex");
  tl.set("#flow2", { y: -m.off10 }, T.res);

  // ======================================================================= Chrome (26.70–37.57)
  // Captura v4 clara: 1536 × 5601 px lógicos, hoja blanca x 328–1208 sobre crema. Igual que v2_11: escala ≥ 1.75
  // (el encuadre cabe dentro de la hoja, sin bandas crema), centrado en la hoja, la fila `top` en el borde de arriba.
  const C2 = "e15-c2";
  const PG = M.medir({ a: ["#e15-pg", 0, 0] }).a;
  const VIS = 864 - PG.y;
  const SMAX = 5601 - VIS;
  const HOJA = 768;
  const plano = (t, d, s, top, ease = "power2.inOut") => {
    const FX = PG.x + HOJA - 768 / s;
    const S = Math.max(0, Math.min(SMAX, PG.y + top - (864 - 864 / s)));
    const FY = PG.y + top - S;
    const cam = { scale: s, x: -FX * SC * s, y: -FY * SC * s };
    if (ease === "set") { gsap.set("#e15-pg", { y: -S }); gsap.set("#" + C2, cam); tl.set("#e15-pg", { y: -S }, t); tl.set("#" + C2, cam, t); return; }
    tl.to("#e15-pg", { y: -S, duration: d, ease }, t);
    if (ease === "power2.inOut") M.cam(C2, t, s, { x: FX + 768 / s, y: FY + 432 / s }, d);
    else tl.to("#" + C2, { ...cam, duration: d, ease }, t);
  };

  // encabezado: logo (112) · PROPUESTA COMERCIAL · Academia Puente Norte · franja Para/De/Fecha/Validez (340–440;
  // "noviembre de 2026" sobre y 698) · ① Resumen y dos renglones; abajo corta antes del tercero (603)
  plano(CORTE, 0, 1.75, 104, "set");
  // "aprovechar cada vez" → ⑥ Inversión, la tabla: encabezado (3447) → Total proyecto $9.520.000 (3685–3700, sobre y 698)
  // → servicios mensuales; abajo corta entre "Mantenimiento" (3862–3878) y "Total mensual" (3912)
  plano(28.2, 0.8, 1.75, 3410);
  // "…sobre esa carpeta" → recuadro "Inversión del proyecto $9.520.000" / "Servicios mensuales $2.737.000 al mes"
  // (3975–4172; las dos cifras sobre y 698); arriba "Mantenimiento" y "Total mensual"
  plano(30.4, 0.75, 1.75, 3835);
  // "esto es lo que realmente convierte" → firma de Camila + "Gracias por la confianza, Camila…" (5345–5390, sobre y 698)
  // + Equipo BizzGrowth + pie; el borde de abajo dentro de la hoja (5552). Acercamiento lento, quieto desde 35.8
  plano(32.5, 0.9, 1.95, 5105);
  plano(33.45, 2.35, 2.0, 5114, "sine.inOut");
});
