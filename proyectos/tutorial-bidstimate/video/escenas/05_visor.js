Motor.iniciar("escena", (M) => {
  const { tl } = M;
  ["#ta", "#tb"].forEach((s) => tl.set(s, { zIndex: 8 }, 0));
  M.curIn("cur", 0.1, pt(760, 380));
  const zoom = (t, de, dez, a) => {
    M.clic("cur", t);
    tl.set(dez, { opacity: 1 }, t + 0.05); tl.to(`${dez} img`, { scale: 1.302, duration: 0.4, ease: "power2.out" }, t + 0.05);
    tl.set(a, { opacity: 1 }, t + 0.45); tl.set(`${dez}, ${de}`, { opacity: 0 }, t + 0.46);
  };
  // 1 · zoom: dos clics en +
  const z1 = Math.max(0.9, w("acercas") - 0.15);
  M.curTo("cur", z1 - 0.7, C.vz_in, 0.6);
  zoom(z1, "#a", "#az", "#b");
  const z2 = z1 + 0.6;
  zoom(z2, "#b", "#bz", "#c");
  // 2 · de hoja en hoja: siguiente (ID-809) y anterior (ID-808)
  const tN = Math.max(z2 + 0.7, w("hoja") - 0.1);
  M.curTo("cur", tN - 0.65, C.vz_next, 0.6);
  M.clic("cur", tN); funde(tl, "#c", "#n", tN + 0.08, 0.22);
  const tP = Math.max(tN + 0.8, w("otra"));
  M.curTo("cur", tN + 0.15, C.vz_prev, Math.max(0.4, tP - tN - 0.25));
  M.clic("cur", tP); funde(tl, "#n", "#p", tP + 0.08, 0.22);
  // 3 · buscar: "WB-1" → lista de coincidencias y salto a la primera
  const tB = Math.max(tP + 0.75, w("buscas") - 0.1);
  M.curTo("cur", tP + 0.15, pt(700, 96), Math.max(0.35, tB - tP - 0.25));
  M.clic("cur", tB);
  estado(tl, "#p", "#fo", tB + 0.06);
  const tT = tB + 0.45, dT = 0.6;
  tl.set("#ta", { opacity: 1 }, tT);
  [12, 21, 30, 44].forEach((wd, i) => tl.set("#tb", { width: wd }, tT + i * dT / 4));        // W, B, -, 1 (anchos reales de cada letra)
  M.sonido(tT, "escribir", { dur: dT + 0.1 });
  tl.set("#li", { opacity: 1 }, tT + dT + 0.15); tl.set("#fo, #ta, #tb", { opacity: 0 }, tT + dT + 0.17);
  M.curTo("cur", tT + 0.4, pt(1060, 330), 1.0);
  // 4 · lo encuentra (se cierra la lista, queda resaltada en el plano) y te lleva a la siguiente
  const tH = Math.max(tT + 2.2, w("coincidencia") - 0.2);
  M.clic("cur", tH); estado(tl, "#li", "#h1", tH + 0.06);
  const tX = Math.max(tH + 1.0, w("directo") - 0.25);
  M.curTo("cur", tH + 0.2, C.vb_nextm, 0.7);
  M.clic("cur", tX); funde(tl, "#h1", "#h2", tX + 0.06, 0.2);
  M.curTo("cur", tX + 0.4, pt(1150, 560), 0.9);
});
