// v2_16 · Tip: que la IA mejore tu prompt (23.20 s). Tiempos = palabras de Dayanne (beats/linea.json), relativos al 0:
//  "tipsazo" 1.38 · "montón" 2.66 (corte 2.75) · "cuando tengas que hacer una tarea importante… cómo escribir el prompt" 3.63–7.87 ·
//  "dile a tu inteligencia artificial" 8.01–9.05 · "antes de ejecutar esta tarea" 9.40–10.98 · "mejora mi prompt" 10.98–11.97 ·
//  "y dime qué información necesitas para hacerlo correctamente" 12.00–14.47 · "También es otra manera…" 14.48 ·
//  "aprendiendo tu proyecto" 16.72–17.74 · "La IA te puede ayudar a identificar información que aún falta" 17.84–20.42 ·
//  "a organizar tus instrucciones y mejora esa solicitud" 20.60–23.20.
// Todo lo que mira la cámara sale de la medición; cada encuadre se comprueba (sin renglones cortados por el borde, nada
// importante bajo la esquina de Dayanne). La terminal sube por scroll, como el CLI real (igual que v2_10/v2_14).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const CAM = "cam", SC = 1.25, DUR = 23.2, CORTE = 2.75;

  // ======================================================================= gráfica "Tip" (0–2.75)
  const T_TIP = 1.38;                                                      // "tipsazo": el bombillo se enciende
  tl.fromTo("#e16-glow", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1.25, duration: 0.5, ease: "power3.out" }, T_TIP);
  tl.fromTo("#e16-rays", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2.4)" }, T_TIP + 0.04);
  tl.to("#e16-bfill", { fill: "#ffd36b", duration: 0.25 }, T_TIP);
  tl.to("#e16-bulb", { scale: 1.06, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, T_TIP);
  M.sonido(T_TIP, "pop", { db: -6 });

  // ======================================================================= VS Code (2.75–23.20)
  const T = {
    zoom: 3.2,                                                     // a la caja del prompt
    tipo: [[3.7, 7.7], [9.4, 10.9], [10.98, 11.9], [12.0, 14.35]], // los cuatro tramos del prompt
    dim: 9.35, oroFin: 14.42,
    enter: 14.55, b1: 15.0, b2: 15.35, resp: 15.95,
    sinNota: 17.35, camLista: 17.6, marcas: [18.45, 18.9, 19.35, 19.8], marcaIds: [1, 2, 3, 4],
    subir: 20.45, huecos: 20.95, pasoHueco: 0.22,
  };

  // ---------- utilidades de medición ----------
  const scr = () => $(".screen").getBoundingClientRect();
  const yL = (px) => (px - scr().top) / SC;
  const xL = (px) => (px - scr().left) / SC;
  const cs = $$("#in-txt .tw .c");
  const MOSTRAR = { "#u1": "flex", "#b1": "block", "#b1-r": "block", "#b2": "block", "#b2-r": "block", "#ans": "flex", "#spl": "flex" };
  const ESTADOS = {
    s1: { ver: ["#u1", "#spl"] },
    s2: { ver: ["#u1", "#b1", "#b1-r", "#spl"] },
    s3: { ver: ["#u1", "#b1", "#b1-r", "#b2", "#b2-r", "#spl"] },
    s4: { ver: ["#u1", "#b1", "#b1-r", "#b2", "#b2-r", "#ans"] },
  };
  const poner = (e, off = 0) => {
    Object.keys(MOSTRAR).forEach((s) => { $(s).style.display = e && e.ver && e.ver.includes(s) ? MOSTRAR[s] : ""; });
    const n = e && e.n ? e.n : 0;
    cs.forEach((c, i) => { c.style.display = i < n ? "inline" : ""; });
    $("#in-ph").style.display = e && (e.n || e.ver) ? "none" : "";
    $("#in-c0").style.display = e && (e.n || e.ver) ? "none" : "";
    $$("#in-txt .tw").forEach((t) => { t.style.display = e && e.ver ? "none" : ""; });
    $("#flow").style.transform = off ? `translateY(${-off}px)` : "";
  };
  // fragmentos de texto visibles (rectángulos lógicos) bajo un nodo, recortados a una franja vertical
  const rects = (raiz, clip) => {
    const out = [], w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT), rg = document.createRange();
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      if (!n.textContent.trim()) continue;
      rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) {
        if (!r.height || !r.width) continue;
        const o = { l: xL(r.left), r: xL(r.right), t: yL(r.top), b: yL(r.bottom) };
        if (clip && (o.b <= clip[0] || o.t >= clip[1])) continue;
        out.push(o);
      }
    }
    return out;
  };
  const libre = (iv, y) => iv.every((o) => y <= o.t + 0.5 || y >= o.b - 0.5);
  // ¿el encuadre f = {scale, x, y} deja todo entero? Lo único que puede salirse por la derecha es lo que queda tapado por
  // el recuadro de Dayanne (TR: y 32–382). imp: lo importante, que no va bajo su esquina ni se sale.
  const fallas = (f, todo, imp = [], nota = false) => {
    const k = f.scale * SC, malos = [];
    const R = (o) => ({ T: f.y + o.t * k, B: f.y + o.b * k, L: f.x + o.l * k, R: f.x + o.r * k });
    for (const o of todo) {
      const q = R(o);
      if (q.B <= 0 || q.T >= 1080 || q.R <= 0 || q.L >= 1920) continue;
      if (q.T < -0.5 || q.B > 1080.5) malos.push(["corte vertical", q]);
      else if (q.L < -0.5) malos.push(["corte izq", q]);
      else if (q.R > 1920.5 && !(q.T >= 32 && q.B <= 382)) malos.push(["corte der", q]);
    }
    for (const o of imp) {
      const q = R(o);
      if (q.R > 1884 || q.L < 20 || q.T < 0 || q.B > 1062) malos.push(["importante fuera", q]);
      else if (q.R > 1410 && q.T < 392) malos.push(["importante bajo Dayanne", q]);
      else if (nota && q.R > 1490 && q.B > 945) malos.push(["importante bajo la nota", q]);
    }
    return malos;
  };

  // ---------- medición ----------
  const m = {};
  const AIRE = 24;   // la intro queda un renglón por debajo del borde de la terminal: fuera de la esquina de Dayanne
  M.medir({}, {
    antes: (P) => {
      // alto del panel (±unos px, no se nota): el que deja que, al subir hasta "Prompt mejorado", los DOS bordes de la
      // terminal caigan entre renglones (una terminal real nunca muestra medio renglón)
      const h0 = parseFloat($("#v-panel").style.height);
      let hOK = null;
      for (let dh = 0; dh <= 24 && hOK == null; dh++) {
        for (const h of [h0 + dh, h0 - dh]) {
          $("#v-panel").style.height = h + "px";
          poner(ESTADOS.s4, 0);
          const tTop = P("#v-term", 0.5, 0).y, cBot = P("#v-term", 0.5, 1).y, iv = rects($("#flow"));
          const meta = Math.round(P("#a-in", 0.5, 0).y - (tTop + 4 + AIRE));
          for (let o = meta; o >= meta - 70; o--) if (libre(iv, tTop + o) && libre(iv, cBot + o)) { hOK = h; break; }
          if (hOK != null) break;
        }
      }
      $("#v-panel").style.height = (hOK == null ? h0 : hOK) + "px";
      m.panelH = hOK;
      poner(null);
      m.termTop = P("#v-term", 0.5, 0).y;            // borde (de padding) donde la terminal recorta
      m.termBot = P("#v-term", 0.5, 1).y - 8;        // lo último visible deja el mismo aire que el padding
      m.panelTop = P("#v-panel", 0.5, 0).y;
      m.edTop = P("#ed", 0.5, 0).y;
      m.cortes = $$("#ed .cl").map((el) => P("#" + el.id, 0, 0).y);
      m.L = P("#flow", 0, 0.5).x - 8;                // borde izquierdo del encuadre (terminal)
      const fijos = () => rects($("#ed"), [m.edTop, m.panelTop]).concat(rects($(".p-h")), rects($("#v .v-side")), rects($("#v .v-status")),
        rects($("#v .v-tabs")), rects($("#v .v-title")));
      const term = () => rects($("#flow"), [m.termTop, m.termBot + 8]);
      const desplaz = (e) => {                       // lo justo para que la caja quede dentro, cortando entre renglones
        poner(e);
        const need = Math.max(0, P("#in", 0.5, 1).y - m.termBot);
        const iv = rects($("#flow"));
        let off = Math.ceil(need);
        while (off > 0 && !libre(iv, m.termTop + off) && off < need + 30) off++;
        return off;
      };

      // tecleo: la caja crece de renglón cuando la palabra ya no cabe (se mide tecla a tecla)
      poner({ n: 0 });
      m.saltos = [];
      let alto = P("#in", 0.5, 1).y;
      cs.forEach((c, i) => { c.style.display = "inline"; const y = P("#in", 0.5, 1).y; if (y > alto + 4) { m.saltos.push(i); alto = y; } });
      m.offTipo = [desplaz({ n: 0 })].concat(m.saltos.map((i) => desplaz({ n: i + 1 })));
      m.off = {};
      for (const [k, e] of Object.entries(ESTADOS)) m.off[k] = desplaz(e);

      // F0 (como v2_10): la caja de lado a lado, pegado abajo, con el borde de arriba en un corte entre líneas del editor
      poner({ n: cs.length }, m.offTipo[m.offTipo.length - 1]);
      m.boxL = P("#in", 0, 0.5).x; m.boxR = P("#in", 1, 0.5).x;
      const SMAX = Math.min(1.35, (1920 - 60) / ((m.boxR - m.boxL + 10) * SC));
      const Tc = Math.min(...m.cortes.filter((y) => y >= 864 - 1080 / (SC * SMAX) - 0.5 && y < m.panelTop));
      m.ST = 1080 / (SC * (864 - Tc));
      m.F0 = { scale: m.ST, x: Math.min(0, Math.max(1920 - 1920 * m.ST, 36 - (m.boxL - 8) * SC * m.ST)), y: 1080 - 1080 * m.ST };
      m.todoTipo = fijos().concat(term());
      m.impTipo = rects($("#in-txt"));
      m.inBot = P("#in", 0.5, 1).y;
      m.oroN = $("#oro").getClientRects().length;

      // la respuesta, ya en la terminal (s4)
      poner(ESTADOS.s4, m.off.s4);
      m.todoS4 = fijos().concat(term());
      m.lista = rects($("#h-ln")).concat(rects($("#ls")));
      m.listaR = Math.max(...m.lista.map((o) => o.r));
      m.listaB = P("#ls", 0.5, 1).y;
      m.impS4 = m.lista;

      // s5: se sube por la terminal hasta "Prompt mejorado" (la intro arriba), con el corte de arriba entre renglones
      // los dos bordes de la terminal (arriba y abajo) caen entre renglones; la intro queda arriba, entera
      poner(ESTADOS.s4, 0);
      const ivAns = rects($("#flow"));
      const clipBot = m.termBot + 8, meta = P("#a-in", 0.5, 0).y - (m.termTop + 4 + AIRE);
      let off5 = null;
      for (let d = 0; d <= 140 && off5 == null; d++) {
        for (const o of [Math.round(meta) - d]) {
          if (o < 0 || o > m.off.s4) continue;
          if (libre(ivAns, m.termTop + o) && libre(ivAns, clipBot + o)) { off5 = o; break; }
        }
      }
      m.off5ok = off5 != null;
      if (off5 == null) off5 = Math.max(0, Math.round(meta));
      m.off5 = off5; m.meta5 = meta;
      poner(ESTADOS.s4, m.off5);
      m.todoS5 = fijos().concat(term());
      m.impS5 = rects($("#a-in")).concat(rects($("#h-pm")), rects($("#cita")));
      m.citaB = P("#cita", 0.5, 1).y;
      poner(null);
    },
  });

  if (m.oroN < 1) throw new Error("v2_16: no se midió la frase de oro");

  // ---------- encuadres ----------
  const F0 = m.F0;
  const kF0 = F0.scale * SC;
  const f0Tipo = fallas(F0, m.todoTipo, m.impTipo, true);
  if (f0Tipo.length) throw new Error("v2_16: F0 (tecleo) " + JSON.stringify(f0Tipo.slice(0, 3)));
  const f0S4 = fallas(F0, m.todoS4, [], false);
  if (f0S4.length) throw new Error("v2_16: F0 (respuesta) " + JSON.stringify(f0S4.slice(0, 3)));
  const f0S5 = fallas(F0, m.todoS5, m.impS5, false);
  if (f0S5.length) throw new Error("v2_16: F0 (prompt mejorado) " + JSON.stringify(f0S5.slice(0, 3)));

  // FL · la lista grande: el zoom más grande (anclado a la izquierda de la terminal) que pase la comprobación
  let FL = null;
  const kMax = (1884 - 36) / (m.listaR - m.L);
  for (let k = Math.min(kMax, 2.4); k >= kF0 && !FL; k -= 0.01) {
    const s = k / SC;
    const x = Math.min(0, Math.max(1920 - 1920 * s, 36 - m.L * k));
    for (let y = 1080 - 1080 * s; y <= 0; y += 2) {
      const f = { scale: s, x, y };
      if (y + m.listaB * k < 700) break;            // la lista no sube más arriba de lo necesario
      if (!fallas(f, m.todoS4, m.impS4, false).length) { FL = f; break; }
    }
  }
  if (!FL) throw new Error("v2_16: no hay encuadre limpio para la lista");
  // FT · el tecleo: misma escala que F0, pero con la caja más abajo (menos terminal vacía debajo)
  let FT = F0;
  for (let y = Math.min(0, 880 - m.inBot * kF0); y >= F0.y; y -= 1) {
    const f = { ...F0, y };
    if (!fallas(f, m.todoTipo, m.impTipo, true).length) { FT = f; break; }
  }
  window.__e16 = { panelH: m.panelH, off5ok: m.off5ok, meta: m.meta5, F0, FL, FT, kF0, kFL: FL.scale * SC, off: m.off, off5: m.off5 };

  // ---------- 0 · el corte: pantalla entera (explorador con la carpeta, sesión nueva); luego, a la caja ----------
  gsap.set("#" + CAM, { scale: 1, x: 0, y: 0 });
  tl.set("#" + CAM, { scale: 1, x: 0, y: 0 }, 0);
  tl.set("#flow", { y: -m.offTipo[0] }, 0);
  tl.to("#" + CAM, { ...FT, duration: 0.9, ease: "power2.inOut" }, T.zoom);
  M.sonido(T.zoom + 0.45, "zoom_suave");

  // ---------- 1 · el prompt real de v3_run5, tramo a tramo con su voz ----------
  M.parpadeo("#in-c0", CORTE, T.tipo[0][0], 0);
  M.off("#in-ph", T.tipo[0][0]); M.off("#in-c0", T.tipo[0][0]);
  M.on("#in-c", T.tipo[0][0], "inline-block");
  let base = 0;
  const tsTodos = [];
  T.tipo.forEach(([a, b], k) => {
    const sub = $$(`#p${k} .c`), n = sub.length, paso = (b - a) / n;
    let ts = M.tiemposTecleo(sub.map((c) => c.textContent), a, paso);
    const kk = ((n - 1) * paso) / Math.max(1e-6, ts[n - 1] - a);
    ts.forEach((x) => tsTodos.push(a + (x - a) * kk));
    M.type(`#p${k}`, a, paso);
    tl.set("#in-c", { opacity: 1 }, a);
    const sig = T.tipo[k + 1] ? T.tipo[k + 1][0] : T.enter;
    if (sig - b > 0.4) M.parpadeo("#in-c", b + 0.1, sig, 1);
    base += n;
  });
  m.saltos.forEach((i, j) => tl.set("#flow", { y: -m.offTipo[j + 1] }, tsTodos[i]));   // la caja crece: la terminal sube
  // la segunda frase: el oro avanza con cada tecla; lo de antes baja un poco; al terminar, subrayado y letra clara
  tl.to("#p0", { opacity: 0.6, duration: 0.5 }, T.dim);
  tl.to("#oro", { "--u": 1, "--a": 0.34, duration: 0.35 }, T.oroFin);
  tl.to(["#p1", "#p2", "#p3"], { color: "#ffe7b3", duration: 0.35 }, T.oroFin);

  // ---------- 2 · Enter → historial → spinner → dos Bash → la respuesta ----------
  M.enter(T.enter);
  tl.to("#" + CAM, { ...F0, duration: 0.8, ease: "power2.inOut" }, T.enter);
  ["#p0", "#p1", "#p2", "#p3"].forEach((s) => M.off(s, T.enter));
  M.on("#u1", T.enter, "flex");
  M.on("#spl", T.enter + 0.02, "flex");
  M.spin("sp", T.enter + 0.02, T.resp);
  tl.set("#flow", { y: -m.off.s1 }, T.enter);
  M.parpadeo("#in-c", T.enter + 0.1, null, 1);
  M.respuesta("#b1", T.b1); M.on("#b1-r", T.b1 + 0.1);
  tl.set("#flow", { y: -m.off.s2 }, T.b1);
  M.respuesta("#b2", T.b2); M.on("#b2-r", T.b2 + 0.1);
  tl.set("#flow", { y: -m.off.s3 }, T.b2);
  M.off("#spl", T.resp);
  M.respuesta("#ans", T.resp, "flex");
  tl.set("#flow", { y: -m.off.s4 }, T.resp);

  // ---------- 3 · "identificar información que aún falta": zoom a la lista; se marcan Canal · Cuándo se envía · Quién firma · ¿Tú o usted? ----------
  tl.to("#pdesc", { opacity: 0, duration: 0.3 }, T.sinNota);
  tl.to("#" + CAM, { ...FL, duration: 0.9, ease: "power2.inOut" }, T.camLista);
  M.sonido(T.camLista + 0.45, "zoom");
  T.marcas.forEach((t, j) => {
    tl.fromTo(`#q${T.marcaIds[j]}`, { "--q": 0 }, { "--q": 1, duration: 0.3, ease: "power2.out" }, t);
    M.sonido(t, "tic", { db: -10 });
  });

  // ---------- 4 · "organizar tus instrucciones y mejora esa solicitud": arriba, a "Tu prompt mejorado"; sus huecos ----------
  tl.to("#flow", { y: -m.off5, duration: 0.75, ease: "power2.inOut" }, T.subir);
  tl.to("#" + CAM, { ...F0, duration: 0.8, ease: "power2.inOut" }, T.subir);
  T.marcaIds.forEach((id) => tl.to(`#q${id}`, { "--q": 0, duration: 0.4 }, T.subir));
  const nHuecos = $$(".e16-hu").length;
  for (let k = 1; k <= nHuecos; k++) {
    const t = T.huecos + (k - 1) * T.pasoHueco;
    tl.fromTo(`#hu${k}`, { "--h": 0 }, { "--h": 0.3, duration: 0.3, ease: "power2.out" }, t);
    M.sonido(t, "tic", { db: -12 });
  }
  // quieta hasta el final (calma para cortar)
});
