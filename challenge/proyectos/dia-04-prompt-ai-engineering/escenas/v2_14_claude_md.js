// v2_14 · CLAUDE.md, el manual del proyecto (24.16 s). Tiempos = palabras de Dayanne (beats/linea.json), relativos al 0:
//  (corridas v4) "CLAUDE.md" 2.20 · "manual" 5.32 · "quiénes somos" 8.30 · "cómo funciona nuestra empresa" 9.08 · "qué servicio" 10.44 ·
//  "cuánto cobramos" 11.48 · "cómo queremos que trabaje nuestra IA" 12.50–14.12 · "qué reglas" 14.64–14.86 ·
//  corte a VS Code 16.83 · "no tiene que escribirlo manualmente" 17.04–19.63 · "pedirle a Claude" 20.02–20.82 ·
//  "construya" 21.48 · "los documentos que ya tenemos" 22.26–24.06.
// Todo lo que mira la cámara sale de la medición. La terminal sube por scroll, como el CLI real (igual que v2_10).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const CAM = "cam", SC = 1.25, DUR = 24.16, CORTE = 16.83;

  // ======================================================================= gráfica (0–16.83)
  const g = M.medir({ fw0: ["#e14-fw", 0, 0], fw1: ["#e14-fw", 1, 1], sl0: ["#e14-fslot", 0, 0], sl1: ["#e14-fslot", 1, 1] });
  const fwW = g.fw1.x - g.fw0.x, fwH = g.fw1.y - g.fw0.y;
  const slW = g.sl1.x - g.sl0.x, slH = g.sl1.y - g.sl0.y;
  const sF = Math.min(slW / fwW, slH / fwH) * 0.86;                      // el archivo, ya chico, en la columna derecha
  const dx = g.sl0.x + (slW - fwW * sF) / 2 - g.fw0.x, dy = g.sl0.y + (slH - fwH * sF) / 2 - g.fw0.y;
  if (g.sl0.x + (slW + fwW * sF) / 2 > 1888 || g.sl0.y + (slH + fwH * sF) / 2 > 690) throw new Error("v2_14: el archivo invade la esquina BR");

  // 2.20 "CLAUDE.md": el contorno se llena y aparece el nombre
  const T_ARCH = 2.2;
  tl.to("#e14-dv", { opacity: 0, duration: 0.2 }, T_ARCH);
  tl.fromTo("#e14-dl", { opacity: 0, scale: 0.86, y: -30 }, { opacity: 1, scale: 1, y: 0, duration: 0.5, ease: "back.out(1.8)" }, T_ARCH);
  tl.fromTo("#e14-name", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, T_ARCH + 0.12);
  M.sonido(T_ARCH, "pop", { db: -6 });

  // 5.20 "manual": el archivo se va a la derecha y de él se abre el manual
  const T_MAN = 5.2;
  tl.to("#e14-t0", { opacity: 0, y: -16, duration: 0.25 }, T_MAN - 0.1);
  tl.fromTo("#e14-t1", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, T_MAN + 0.05);
  tl.to("#e14-fw", { x: dx, y: dy, scale: sF, duration: 0.75, ease: "power2.inOut" }, T_MAN);
  tl.fromTo("#e14-man", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.7, ease: E }, T_MAN + 0.3);   // sale del archivo
  M.sonido(T_MAN, "whoosh", { db: -12 });
  const BLS = ["in", "rg", "tr", "pc"];
  BLS.forEach((b, k) => {
    tl.fromTo(`#e14-bl-${b} .e14-sk`, { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: E, stagger: 0.04 }, T_MAN + 0.6 + k * 0.1);
  });

  // cada cosa que nombra, en la parte real del archivo que le corresponde (orden del archivo; se enciende en el de su voz)
  const ver = (ids, t, paso = 0.1) => ids.forEach((id, k) => {
    tl.to(`#e14-it-${id} .e14-sk`, { opacity: 0, duration: 0.2 }, t + k * paso);
    tl.fromTo(`#e14-it-${id} .e14-iv`, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, t + k * paso + 0.03);
  });
  const icono = (b, t) => {
    tl.fromTo(`#e14-ic-${b}`, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, t);
    M.sonido(t, "pop", { db: -10 });
  };
  const fondo = (b, t, on = true) => tl.to(`#e14-hl-${b}`, { opacity: on ? 1 : 0, duration: on ? 0.3 : 0.35 }, t);
  const marca = (id, t, on = true) => tl.to(`#e14-it-${id} .e14-mk`, { opacity: on ? 1 : 0, duration: 0.3 }, t);

  // 8.30 "quiénes somos" → la intro
  icono("in", 8.3); ver(["in-t", "in-l"], 8.3, 0.14); fondo("in", 8.3);
  // 9.08 "cómo funciona nuestra empresa" → "Entregas por fases cortas"
  fondo("in", 9.08, false); icono("tr", 9.08); ver(["tr-t", "tr-3"], 9.08, 0.14); fondo("tr", 9.08); marca("tr-3", 9.3);
  // 10.44 "qué servicio ofrecemos" → fuentes de verdad: @tarifas.md (servicios y precios)
  fondo("tr", 10.44, false); marca("tr-3", 10.44, false);
  fondo("in", 10.44); ver(["in-f", "in-f1", "in-f2", "in-f3"], 10.44, 0.08); marca("in-f2", 10.7);
  // 11.48 "cuánto cobramos" → regla 1: precios solo de tarifas.md
  fondo("in", 11.48, false); marca("in-f2", 11.48, false);
  icono("rg", 11.48); ver(["rg-t", "rg-1"], 11.48, 0.14); marca("rg-1", 11.7);
  // 12.50 "cómo queremos que trabaje nuestra IA" → Cómo queremos que trabajes · 13.40 Propuestas comerciales
  marca("rg-1", 12.5, false);
  fondo("tr", 12.5); ver(["tr-1", "tr-2"], 12.5, 0.12);
  icono("pc", 13.4); ver(["pc-t", "pc-1", "pc-2", "pc-3"], 13.4, 0.1); fondo("pc", 13.4);
  // 14.70 "qué reglas debe respetar siempre" → Reglas que siempre se respetan, las cinco (queda en oro)
  fondo("tr", 14.7, false); fondo("pc", 14.7, false);
  fondo("rg", 14.7); ver(["rg-2", "rg-3", "rg-4", "rg-5"], 14.8, 0.13);
  tl.to("#e14-ic-rg", { scale: 1.12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 15.75);   // "siempre"

  // ======================================================================= VS Code (16.83–24.16)
  const T = {
    tipo: 17.15, tipoFin: 20.25, enter: 20.55, write: 21.45, writeR: 21.55, arbol: 21.9,
    camFin: 21.7, resp: 22.45,
  };
  const scr = () => $(".screen").getBoundingClientRect();
  const yL = (px) => (px - scr().top) / SC;
  const cs = $$("#in-a .c");
  const MOSTRAR = { "#u1": "flex", "#w1": "block", "#w1-r": "block", "#a1": "flex", "#spl": "flex" };
  const poner = (e, off = 0) => {
    Object.keys(MOSTRAR).forEach((s) => { $(s).style.display = e && e.ver.includes(s) ? MOSTRAR[s] : ""; });
    const n = e ? e.n || 0 : 0;
    cs.forEach((c, i) => { c.style.display = i < n ? "inline" : ""; });
    $("#flow").style.transform = off ? `translateY(${-off}px)` : "";
  };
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

  const m = {};
  M.medir({}, {
    antes: (P) => {
      m.termTop = P("#v-term", 0.5, 0).y;
      m.termBot = P("#v-term", 0.5, 1).y - 8;
      m.panelTop = P("#v-panel", 0.5, 0).y;
      m.cortes = $$("#ed .cl").map((el) => P("#" + el.id, 0, 0).y);
      // scroll de cada estado: lo justo para que la caja quede dentro, con el corte de arriba entre renglones
      const desplaz = (e) => {
        poner(e);
        const need = Math.max(0, P("#in", 0.5, 1).y - m.termBot);
        const iv = renglones($("#flow"));
        let off = Math.ceil(need);
        while (off > 0 && !libre(iv, m.termTop + off) && off < need + 30) off++;
        return off;
      };
      // la caja crece cuando la palabra que se está tecleando ya no cabe: se mide tecla a tecla
      poner({ ver: [], n: 0 });
      m.saltos = [];
      let alto = P("#in", 0.5, 1).y;
      cs.forEach((c, i) => {
        c.style.display = "inline";
        const y = P("#in", 0.5, 1).y;
        if (y > alto + 4) { m.saltos.push(i); alto = y; }
      });
      m.offTipo = [desplaz({ ver: [], n: 0 })].concat(m.saltos.map((i) => desplaz({ ver: [], n: i + 1 })));
      m.off1 = desplaz({ ver: ["#u1", "#spl"] });
      m.off2 = desplaz({ ver: ["#u1", "#w1", "#w1-r", "#spl"] });
      m.off3 = desplaz({ ver: ["#u1", "#w1", "#w1-r", "#a1"] });

      // encuadre del tecleo (como el fotograma 0 de v2_09/v2_10): la caja de lado a lado, pegado abajo,
      // con el borde de arriba en un corte entre líneas del editor
      poner({ ver: [], n: cs.length });
      m.boxL = P("#in", 0, 0.5).x; m.boxR = P("#in", 1, 0.5).x;
      const SMAX = Math.min(1.35, (1920 - 60) / ((m.boxR - m.boxL + 10) * SC));
      const Tc = Math.min(...m.cortes.filter((y) => y >= 864 - 1080 / (SC * SMAX) - 0.5 && y < m.panelTop));
      m.ST = 1080 / (SC * (864 - Tc));
      m.X0 = Math.min(0, Math.max(1920 - 1920 * m.ST, 36 - (m.boxL - 8) * SC * m.ST));
      m.Y0 = 1080 - 1080 * m.ST;
      // ¿el prompt completo (5 renglones) cabe en el encuadre, debajo del borde de arriba?
      poner({ ver: [], n: cs.length }, m.offTipo[m.offTipo.length - 1]);
      m.inTop = P("#in", 0.5, 0).y;
      m.vistaTop = 864 - 1080 / (SC * m.ST);
      poner(null);
    },
  });
  if (m.saltos.length < 2) throw new Error("v2_14: se esperaban varios renglones en el prompt");
  if (m.inTop < m.vistaTop) throw new Error("v2_14: la caja del prompt no cabe en el encuadre del tecleo");

  // A · encuadre del tecleo (desde el corte)
  const F0 = { scale: m.ST, x: m.X0, y: m.Y0 };
  gsap.set("#" + CAM, F0);
  tl.set("#" + CAM, F0, 0);
  tl.set("#flow", { y: -m.offTipo[0] }, 0);

  // 1 · la caja vacía con el caret; se escribe rápido el prompt real de v3_run3
  M.parpadeo("#in-c", CORTE, T.tipo, 1);
  const n = cs.length, paso = (T.tipoFin - T.tipo) / n;
  let ts = M.tiemposTecleo(cs.map((c) => c.textContent), T.tipo, paso);
  const kk = ((n - 1) * paso) / Math.max(1e-6, ts[n - 1] - T.tipo);
  ts = ts.map((x) => T.tipo + (x - T.tipo) * kk);
  M.type("#in-a", T.tipo, paso);
  tl.set("#in-c", { opacity: 1 }, T.tipo);
  m.saltos.forEach((i, j) => tl.set("#flow", { y: -m.offTipo[j + 1] }, ts[i]));   // la caja crece: la terminal sube
  M.parpadeo("#in-c", T.tipoFin + 0.05, T.enter, 1);

  // 2 · Enter → al historial → spinner → Write(CLAUDE.md)
  M.enter(T.enter);
  M.off("#in-a", T.enter);
  M.on("#u1", T.enter, "flex");
  M.on("#spl", T.enter + 0.02, "flex");
  M.spin("sp", T.enter + 0.02, T.resp);
  tl.set("#flow", { y: -m.off1 }, T.enter);
  M.parpadeo("#in-c", T.enter + 0.1, null, 1);
  M.respuesta("#w1", T.write);
  M.on("#w1-r", T.writeR);
  tl.set("#flow", { y: -m.off2 }, T.write);

  // 3 · la cámara se abre a la pantalla entera: CLAUDE.md aparece en el explorador; llega el resumen real
  M.camReset(CAM, T.camFin, 0.9);
  M.on("#ar-cl", T.arbol, "flex");
  M.clase("#ar-cl", T.arbol, "ar-f e14-nuevo");
  M.archivo("#ar-cl", T.arbol, 0.25);
  M.off("#spl", T.resp);
  M.respuesta("#a1", T.resp, "flex");
  tl.set("#flow", { y: -m.off3 }, T.resp);
});
