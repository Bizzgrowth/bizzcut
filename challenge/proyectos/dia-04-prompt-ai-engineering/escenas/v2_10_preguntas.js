// v2_10 · Claude pregunta antes de escribir. Tiempos desde 0, sincronizados con beats/linea.json (palabra a palabra):
// "en lugar de empezar a escribir inmediatamente" 0.15–1.99 · "Claude empieza a" 2.39 · "hacernos preguntas" 3.15–3.77 ·
// "Vamos a responderle" 5.47–6.63 · "y ahora sí puede" 8.10 · "empezar a construir nuestra" 9.15–10.19.
// Todo lo que mira la cámara sale de la medición (nada a ojo). La terminal sube por scroll, como el CLI real.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const SC = 1.25, DUR = 10.63;

  // ---------- tiempos ----------
  const T = {
    enter1: 0.2, bash: 0.66, bashR: 0.76, resp: 1.2,     // Enter → spinner → Bash → respuesta
    oro: 1.75,                                           // frase clave en oro
    preg: 3.2,                                           // "hacernos preguntas": las cinco, una a una
    camBox: 5.2, tipo: 5.8, tipoFin: 7.75, enter2: 7.95, // "vamos a responderle"
    write: 8.55, writeR: 8.65, arbol: 8.75, camFin: 8.4, // Write → aparece en el explorador
  };

  // ---------- utilidades de medición ----------
  const scr = () => $(".screen").getBoundingClientRect();
  const yL = (px) => (px - scr().top) / SC;
  const xL = (px) => (px - scr().left) / SC;
  // estados de la terminal: qué se ve en cada momento (para medir el scroll y la cámara)
  const MOSTRAR = { "#u1": "flex", "#b1": "block", "#b1-r": "block", "#ans": "flex", "#u2": "flex", "#w1": "block", "#w1-r": "block", "#spl": "flex" };
  const ESTADOS = {
    s0: { prompt: true, ver: [] },
    s1: { ver: ["#u1", "#spl"] },
    s2: { ver: ["#u1", "#b1", "#b1-r", "#spl"] },
    s3: { ver: ["#u1", "#b1", "#b1-r", "#ans"] },
    s4: { ver: ["#u1", "#b1", "#b1-r", "#ans"], tipo: true },
    s5: { ver: ["#u1", "#b1", "#b1-r", "#ans", "#u2", "#spl"] },
    s6: { ver: ["#u1", "#b1", "#b1-r", "#ans", "#u2", "#w1", "#w1-r", "#spl"] },
  };
  const poner = (e, off = 0) => {
    Object.keys(MOSTRAR).forEach((s) => { $(s).style.display = e && e.ver.includes(s) ? MOSTRAR[s] : ""; });
    $("#in-p").style.display = e && !e.prompt ? "none" : "";
    $$("#in-a .c").forEach((c) => { c.style.display = e && e.tipo ? "inline" : ""; });
    $("#flow").style.transform = off ? `translateY(${-off}px)` : "";
  };
  // renglones de texto (intervalos verticales en lógicos) de los textos visibles bajo un nodo
  const renglones = (raiz, recorte) => {
    const out = [], w = document.createTreeWalker(raiz, NodeFilter.SHOW_TEXT), rg = document.createRange();
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      if (!n.textContent.trim()) continue;
      rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) {
        if (!r.height) continue;
        const a = yL(r.top), b = yL(r.bottom);
        if (recorte && (b <= recorte[0] || a >= recorte[1])) continue;
        out.push([a, b]);
      }
    }
    return out;
  };
  const libre = (iv, y) => iv.every(([a, b]) => y <= a + 0.5 || y >= b - 0.5);

  // ---------- medición ----------
  const m = {};
  M.medir({}, {
    antes: (P) => {
      m.termTop = P("#v-term", 0.5, 0).y;            // borde (de padding) donde la terminal recorta
      m.termBot = P("#v-term", 0.5, 1).y - 8;        // lo último visible deja el mismo aire que el padding
      m.panelTop = P("#v-panel", 0.5, 0).y;
      m.cortes = $$("#ed .cl").map((el) => P("#" + el.id, 0, 0).y);
      m.L = P("#flow", 0, 0.5).x - 8;                // borde izquierdo del encuadre (terminal)
      const fueraEditor = renglones($("#ed"), [0, m.panelTop]).concat(renglones($(".p-h")));

      // ---- fotograma 0 (igual que v2_09): el prompt de lado a lado, pegado abajo, borde de arriba en una línea del editor
      poner(ESTADOS.s0);
      m.boxL = P("#in", 0, 0.5).x; m.boxR = P("#in", 1, 0.5).x;
      const SMAX = Math.min(1.35, (1920 - 60) / ((m.boxR - m.boxL + 10) * SC));
      const Tc = Math.min(...m.cortes.filter((y) => y >= 864 - 1080 / (SC * SMAX) - 0.5 && y < m.panelTop));
      m.ST = 1080 / (SC * (864 - Tc));
      m.X0 = Math.min(0, Math.max(1920 - 1920 * m.ST, 36 - (m.boxL - 8) * SC * m.ST));
      m.Y0 = 1080 - 1080 * m.ST;

      // lo escrito en la caja queda por encima de la nota de la descripción (y < 940 reales) en el encuadre de escritura
      m.yLim = 864 - (1080 - 940) / (SC * m.ST);

      // scroll de cada estado: lo justo para que la caja quede dentro, con el corte de arriba entre renglones
      m.off = {};
      const offAhora = (conLim = true) => {
        const need = Math.max(0, P("#in", 0.5, 1).y - m.termBot, conLim ? P("#in-txt", 0.5, 1).y - m.yLim : 0);
        const iv = renglones($("#flow"));
        let off = Math.ceil(need);
        while (off > 0 && !libre(iv, m.termTop + off) && off < need + 30) off++;
        return off;
      };
      for (const [k, e] of Object.entries(ESTADOS)) { poner(e); m.off[k] = offAhora(!["s0", "s1", "s2"].includes(k)); }   // s0–s2: la caja vacía no llega a la nota
      // la respuesta tecleada: en qué letra salta a cada renglón nuevo de la caja, y el scroll que pide cada salto
      poner(ESTADOS.s4);
      const cs = $$("#in-a .c");
      const tops = cs.map((c) => Math.round(c.getBoundingClientRect().top));
      m.saltos = [];
      tops.forEach((y, i) => { if (i && y > tops[i - 1] + 4) m.saltos.push({ i }); });
      m.saltos.forEach((sl) => {
        cs.forEach((c, i) => { c.style.display = i <= sl.i ? "inline" : "none"; });
        sl.off = offAhora();
      });

      // ---- la respuesta (estado s3, con su scroll): frase de oro, preguntas
      poner(ESTADOS.s3, m.off.s3);
      const oroR = [...$("#oro").getClientRects()];
      m.oroN = oroR.length;
      m.oro = { l: xL(oroR[0].left), r: xL(oroR[0].right), t: yL(oroR[0].top), b: yL(oroR[0].bottom) };
      const tras = $("#oro").nextSibling, rg = document.createRange();          // ". Sin ellas tendría…"
      rg.setStart(tras, 0); rg.setEnd(tras, 1); m.comaR = xL(rg.getBoundingClientRect().right);
      rg.setStart(tras, 2); rg.setEnd(tras, 3); m.porqueL = xL(rg.getBoundingClientRect().left);
      m.qR = Math.max(...$$(".e10-q, #a-ci").map((q) => { const r = document.createRange(); r.selectNodeContents(q); return xL(r.getBoundingClientRect().right); }));
      m.qT = P("#q1", 0.5, 0).y; m.qB = P("#a-ci", 0.5, 1).y;
      m.ansTop = P("#ans", 0.5, 0).y;
      m.iv3 = renglones($("#flow"), [m.termTop, m.termBot + 8]).concat(fueraEditor);
      poner(null);
    },
  });

  if (m.oroN !== 1) throw new Error("v2_10: la frase clave se partió en " + m.oroN + " renglones");
  if (!m.saltos.length) throw new Error("v2_10: la respuesta tecleada cabe en un renglón (se esperaban dos o más)");

  // ---------- encuadres ----------
  // encuadre pegado abajo y anclado a la izquierda: k = px reales por px lógico
  const enc = (k) => ({ scale: k / SC, x: Math.min(0, Math.max(1920 - 1920 * (k / SC), 36 - m.L * k)), y: 1080 - 1080 * (k / SC) });
  const ir = (t, k, d) => { const e = enc(k); tl.to("#" + CAM, { ...e, duration: d, ease: "power2.inOut" }, t); };

  // A · fotograma 0, el mismo de v2_09
  const F0 = { scale: m.ST, x: m.X0, y: m.Y0 };
  gsap.set("#" + CAM, F0);
  tl.set("#" + CAM, F0, 0);

  // B · zoom sostenido a la intro: el borde derecho cae en el espacio entre "cosas." y "Sin" (la frase entera,
  //     sin medias palabras) y el borde de arriba entre dos renglones
  const kDe = (xDer) => (1920 - 36) / (xDer - m.L);
  let kB = null;
  for (let x = m.porqueL - 2; x >= m.comaR + 2; x -= 0.25) {
    const k = kDe(x);
    if (libre(m.iv3, 864 - 1080 / k)) { kB = k; break; }
  }
  if (kB == null) kB = kDe((m.porqueL + m.comaR) / 2);
  const realY = (y, k) => 1080 - (864 - y) * k;
  const realX = (x, k) => enc(k).x + x * k;
  if (realY(m.oro.t, kB) < 392) throw new Error("v2_10: la frase de oro invade la esquina TR: " + Math.round(realY(m.oro.t, kB)));
  if (realX(m.qR, kB) > 1910) throw new Error("v2_10: una pregunta se corta por la derecha");
  if (realY(m.qB, kB) > 940 && realX(m.qR, kB) > 1480) throw new Error("v2_10: las preguntas chocan con la nota");

  // C · la caja de lado a lado (el encuadre del fotograma 0) para escribir la respuesta (paso 4)
  // D · al final, la pantalla entera: explorador con la carpeta nueva + la terminal (paso 6)

  // ---------- 0 · el prompt de v2_08 en la caja, el caret esperando ----------
  M.parpadeo("#in-c", 0, T.enter1, 1);
  tl.set("#flow", { y: 0 }, 0);

  // ---------- 1 · Enter: al historial, spinner, Bash ----------
  M.enter(T.enter1);
  M.off("#in-p", T.enter1);
  M.on("#u1", T.enter1, "flex");
  M.on("#spl", T.enter1 + 0.02, "flex");
  M.spin("sp", T.enter1 + 0.02, T.resp);
  tl.set("#flow", { y: -m.off.s1 }, T.enter1);
  M.parpadeo("#in-c", T.enter1 + 0.1, T.tipo, 1);
  M.respuesta("#b1", T.bash);
  M.on("#b1-r", T.bashR);
  tl.set("#flow", { y: -m.off.s2 }, T.bash);

  // ---------- 2 · la respuesta: la intro + las cinco preguntas ----------
  M.off("#spl", T.resp);
  M.respuesta("#ans", T.resp, "flex");
  tl.set("#flow", { y: -m.off.s3 }, T.resp);
  ir(T.resp - 0.25, kB, 0.95);                        // la cámara se acerca a la intro mientras llega
  tl.to(["#u1", "#b1", "#b1-r"], { opacity: 0.62, duration: 0.5 }, T.oro);
  tl.fromTo("#oro", { "--p": 0 }, { "--p": 100, duration: 0.75, ease: "power2.inOut" }, T.oro);
  tl.to("#oro", { color: "#ffe7b3", duration: 0.4 }, T.oro);

  // ---------- 3 · "hacernos preguntas": se marcan una a una (la frase de oro baja a un fondo suave) ----------
  tl.to("#oro", { "--a": 0.12, duration: 0.6 }, T.preg - 0.05);
  for (let k = 1; k <= $$(".e10-q").length; k++) tl.fromTo(`#q${k}`, { "--q": 0 }, { "--q": 1, duration: 0.3, ease: "power2.out" }, T.preg + (k - 1) * 0.17);

  // ---------- 4 · "vamos a responderle": la respuesta exacta de v4_run2, rápida ----------
  tl.to("#" + CAM, { ...F0, duration: 0.8, ease: "power2.inOut" }, T.camBox);
  const cs = $$("#in-a .c"), n = cs.length, paso = (T.tipoFin - T.tipo) / n;
  // mismos tiempos que M.type (ritmo humano reescalado a la duración pedida) para saber cuándo salta de renglón
  let ts = M.tiemposTecleo(cs.map((c) => c.textContent), T.tipo, paso);
  const kk = ((n - 1) * paso) / Math.max(1e-6, ts[n - 1] - T.tipo);
  ts = ts.map((x) => T.tipo + (x - T.tipo) * kk);
  M.type("#in-a", T.tipo, paso);
  tl.set("#in-c", { opacity: 1 }, T.tipo);
  m.saltos.forEach((sl) => tl.set("#flow", { y: -sl.off }, ts[sl.i]));   // la caja crece un renglón: la terminal sube
  M.parpadeo("#in-c", T.tipoFin + 0.05, T.enter2, 1);

  // ---------- 5 · Enter → spinner → Write ----------
  M.enter(T.enter2);
  M.off("#in-a", T.enter2);
  M.on("#u2", T.enter2, "flex");
  M.off("#sp-a", T.enter2); M.on("#sp-b", T.enter2, "inline");
  M.on("#spl", T.enter2 + 0.02, "flex");
  M.spin("sp", T.enter2 + 0.02, DUR);
  tl.set("#flow", { y: -m.off.s5 }, T.enter2);
  M.parpadeo("#in-c", T.enter2 + 0.1, null, 1);
  M.respuesta("#w1", T.write);
  M.on("#w1-r", T.writeR);
  tl.set("#flow", { y: -m.off.s6 }, T.write);

  // ---------- 6 · aparece en el explorador; la cámara se abre a la pantalla entera y se queda quieta ----------
  M.clase("#ar-pr", T.arbol, "ar-f dir e10-nuevo");
  M.clase("#ar-cm", T.arbol, "ar-f e10-nuevo");
  M.archivo(["#ar-pr", "#ar-cm"], T.arbol, 0.25);
  M.camReset(CAM, T.camFin, 0.9);
});
