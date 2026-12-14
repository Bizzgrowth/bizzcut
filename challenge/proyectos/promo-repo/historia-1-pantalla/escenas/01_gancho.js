// 01 · Gancho. T0 = 0: los tiempos de la escena son los de la voz.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  fondoV(M);
  subsV(M);
  const pt = M.medir({ term: ["#tt-win", 0.5, 0.5], nav: ["#nv-win", 0.5, 0.45], url: ["#nv-addr", 0.35, 0.5],
    cc: ["#cc-win", 0.5, 0.5], code: ["#cc-code", 0.5, 0.5] }, { mostrar: ["#cc-code", "#cc-u", "#cc-w"] });

  // ---------- 1 · la terminal escribe sola ----------
  const T = M.terminal("tt-tm");
  const a = T.ejecutar("npx crear-sitio reservas-nube", [
    { texto: "Creando reservas-nube en ~/proyectos…", cls: "dim" },
    "✓ Plantilla lista",
    "✓ 142 paquetes instalados",
    { texto: "✓ Proyecto creado", cls: "ok b" },
  ], 0.1, { velocidad: 0.038, gap: 0.13, resaltar: false, promptTras: 0.12, espera: 0.12 });
  const filaCd = T.fila;
  const b = T.ejecutar("cd reservas-nube && npm run dev", [
    "", { texto: "> reservas-nube@1.0.0 dev", cls: "dim" }, { texto: "> vite", cls: "dim" }, "",
    { texto: "  VITE v6.0.3  ready in 412 ms", cls: "ok", pausa: 0.25 },
    "", "  ➜  Local:   http://localhost:3000/",
  ], a.fin + 0.2, { velocidad: 0.05, gap: 0.09, resaltar: -1, carpeta: "reservas-nube", espera: 0.15 });
  const pCd = T.punto(filaCd, 0, 0.5);

  camSet(M, 0, 1.1, pt.term, 800);
  camV(M, 0.02, 1.2, pt.term, 1.85, 800, 486, "sine.inOut");
  // «Nadie tocó el teclado»: de cerca, las teclas aparecen sin nadie
  camV(M, W(4) - 0.25, 1.42, { x: pCd.x, y: pCd.y }, 0.75, 700, 62);
  camV(M, W(8) - 0.1, 1.15, { x: pt.term.x, y: pt.term.y + 40 }, 0.9, 800);

  // ---------- 2 · el navegador se abre (la página ya publicada) ----------
  const tN = W(14) - 0.5;
  tl.to("#tt-win", { y: -170, scale: 0.86, duration: 0.75, ease: "power3.inOut" }, tN);
  tl.to("#tt-dim", { opacity: 0.58, duration: 0.75 }, tN);
  tl.fromTo("#nv-win", { opacity: 0, y: 560, scale: 0.92, rotationX: 22, transformPerspective: 1400 },
    { opacity: 1, y: 0, scale: 1, rotationX: 0, duration: 0.8, ease: "power3.out", immediateRender: false }, tN);
  sfx(M, tN, "ventana_entra");
  camV(M, tN, 1.0, pt.nav, 0.8, 790);
  M.curIn("cur", tN + 0.3, { x: 560, y: 900 });
  M.curTo("cur", tN + 0.32, pt.url, 0.4);
  M.clic("cur", tN + 0.75);
  const n = M.navegar("nv", tN + 0.75, "reservas-nube.app", { sale: "#pg1", entra: "#pg2", titulo: "Reservas · Studio Nube", velocidad: 0.024, espera: 0.15, pausa: 0.15, carga: 0.5, cambio: 0.5 });
  M.fout("cur", n.cargada + 0.1, 0.25);
  tl.fromTo("#rn1-live", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, n.cambio + 0.15);

  // ---------- 3 · Claude Code programa frente a ti ----------
  const tC = W(20) - 0.3;
  tl.to("#tt-win", { y: -270, scale: 0.76, duration: 0.75, ease: "power3.inOut" }, tC);
  tl.to("#tt-dim", { opacity: 0.72, duration: 0.75 }, tC);
  tl.to("#nv-win", { y: -150, scale: 0.87, duration: 0.75, ease: "power3.inOut" }, tC);
  tl.to("#nv-dim", { opacity: 0.58, duration: 0.75 }, tC);
  tl.fromTo("#cc-win", { opacity: 0, y: 560, scale: 0.92, rotationX: 22, transformPerspective: 1400 },
    { opacity: 1, y: 0, scale: 1, rotationX: 0, duration: 0.8, ease: "power3.out", immediateRender: false }, tC);
  sfx(M, tC, "ventana_entra");
  M.on("#cc-u", 0);
  M.on("#cc-sp", tC + 0.2);
  for (let k = 0, t = tC + 0.2; t < W(25) - 0.05; t += 0.12, k++) tl.set("#cc-sg", { innerHTML: "·✢✳✶✻✽"[k % 6] }, t);
  M.off("#cc-sp", W(25) - 0.05);
  M.on("#cc-w", W(25) - 0.05);
  M.on("#cc-code", W(25));
  const lineas = $$("#cc-code .cc-cl");
  const tL0 = W(25) + 0.05, gapL = Math.min(0.075, (W(28) + 0.25 - tL0) / lineas.length);
  lineas.forEach((l, i) => tl.set(l, { visibility: "visible" }, tL0 + i * gapL));
  sfx(M, tL0, "codigo", { dur: lineas.length * gapL });
  const tR = tL0 + lineas.length * gapL + 0.1;
  M.on("#cc-r", tR);
  camV(M, tC, 1.05, pt.cc, 0.8, 790);
  camV(M, W(25) - 0.1, 1.04, { x: pt.cc.x, y: pt.cc.y }, 1.0, 780);
  camV(M, W(26), 1.08, { x: pt.cc.x, y: pt.cc.y + 40 }, 1.3, 780, 486, "sine.inOut");

  // ---------- 4 · «Rebobina»: todo vuelve atrás ----------
  const tR0 = W(29) - 0.05;
  tl.set("#g1-hud", { opacity: 1 }, tR0);
  const tcs = ["00:11:24", "00:10:02", "00:08:41", "00:07:13", "00:05:50", "00:04:22", "00:03:05", "00:01:47", "00:00:39", "00:00:00"];
  tcs.forEach((s, i) => tl.set("#g1-tc", { innerHTML: s }, tR0 + i * 0.085));
  tl.to("#g1-hud", { opacity: 0, duration: 0.15 }, tR0 + 0.95);
  tl.fromTo("#g1-scan", { y: -260, opacity: 1 }, { y: 1920, duration: 0.42, ease: "power1.in", immediateRender: false }, tR0);
  tl.fromTo("#g1-scan", { y: -260, opacity: 0.8 }, { y: 1920, duration: 0.42, ease: "power1.in", immediateRender: false }, tR0 + 0.4);
  tl.set("#g1-scan", { opacity: 0 }, tR0 + 0.83);
  tl.to("#mundo", { filter: "blur(1.6px) saturate(1.35)", duration: 0.1 }, tR0);
  tl.to("#mundo", { filter: "blur(0px) saturate(1)", duration: 0.25 }, tR0 + 0.62);
  sfx(M, tR0, "rebobinar");
  tl.to("#mundo", { scale: 1, x: 0, y: 0, duration: 0.6, ease: "power2.inOut" }, tR0 + 0.05);
  // código hacia atrás
  [...lineas].reverse().forEach((l, i) => tl.set(l, { visibility: "hidden" }, tR0 + 0.03 + i * 0.012));
  M.off("#cc-r", tR0); M.off("#cc-w", tR0 + 0.28); M.off("#cc-code", tR0 + 0.28);
  tl.to("#cc-win", { opacity: 0, y: 560, scale: 0.92, rotationX: 22, duration: 0.32, ease: "power2.in" }, tR0 + 0.1);
  // el navegador vuelve a la pestaña nueva y se va
  tl.set("#pg2", { display: "none" }, tR0 + 0.25); tl.set("#pg1", { display: "block" }, tR0 + 0.25);
  tl.to("#nv-win", { opacity: 0, y: 560, scale: 0.92, rotationX: 22, duration: 0.32, ease: "power2.in" }, tR0 + 0.25);
  // la terminal vuelve al frente y se borra al revés
  tl.to("#tt-win", { y: 0, scale: 1, duration: 0.35, ease: "power2.out" }, tR0 + 0.3);
  tl.to("#tt-dim", { opacity: 0, duration: 0.35 }, tR0 + 0.3);
  const filas = $$("#tt-tm .tm-r").filter((r) => r.__t > 0.02).reverse();
  filas.forEach((r, i) => tl.set(r, { visibility: "hidden" }, tR0 + 0.35 + i * 0.02));
  const tB = tR0 + 0.35 + filas.length * 0.02;
  [...$$("#tt-tm .tm-r")[1].querySelectorAll(".c")].reverse().forEach((c, i) => tl.set(c, { display: "none" }, tB + i * 0.006));
  $$("#tt-tm .tm-hl").forEach((h) => tl.set(h, { opacity: 0 }, tR0 + 0.35));

  // ---------- 5 · se desarma en wireframes (capas explotadas) ----------
  const tW = tR0 + 0.82;
  tl.to("#tt-win", { opacity: 0, duration: 0.3 }, tW);
  ["w1", "w2", "w3"].forEach((w, i) => {
    const t = tW + i * 0.1;
    tl.set(`#${w}`, { opacity: 1 }, t);
    tl.fromTo(`#${w} .wr-box, #${w} .wr-box2, #${w} .wr-in`, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out", immediateRender: false }, t);
    tl.fromTo(`#${w} .wr-bar, #${w} .wr-dot`, { opacity: 0 }, { opacity: 1, duration: 0.3, stagger: 0.015, immediateRender: false }, t + 0.15);
    const [x, y, s] = WIRE_FIN[w];
    tl.fromTo(`#${w}`, { x: 0, y: 0, scale: 1, rotationX: 0, rotationY: 0, transformPerspective: 1600 },
      { x, y, scale: s, ...WIRE_ROT, duration: 0.6, ease: "power3.inOut", immediateRender: false }, tW + 0.12);
  });
  sfx(M, tW, "wire");
});
