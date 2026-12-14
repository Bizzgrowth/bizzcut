Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // Misma altura de scroll que las tomas del proceso (66 px de vista = 82 puntos): al terminar, la página se actualiza en su sitio.
  const S0 = -82, S2 = -2420, S3 = -2830;
  const FILA = { cuarto: 3005, elemento: 3076, material: 3148, hoja: 3220, vista: 3293 };
  // 1 · procesamiento en vivo: hoja 6 → 9 → 11 de 14, y luego "Extracting scope"
  const tB = Math.max(1.2, w("planos") - 0.05);
  const tC = Math.max(tB + 0.7, w("hoja", 2) - 0.05);
  const tD = Math.max(tC + 0.5, w("arma") - 0.05);
  const tF = Math.max(tD + 0.8, w("Work.") - 0.1);                           // el Scope of Work queda listo
  funde(tl, "#pr-a", "#pr-b", tB, 0.25);
  funde(tl, "#pr-b", "#pr-c", tC, 0.25);
  funde(tl, "#pr-c", "#pr-d", tD, 0.25);
  tl.fromTo("#sw", { xPercent: -100 }, { xPercent: 330, duration: 1.3, ease: "none", repeat: Math.ceil(tF / 1.3), immediateRender: true }, 0);
  M.curIn("cur", 0.1, pt(1180, 640));
  M.curTo("cur", 0.6, pt(1230, 560), 1.6);
  // 2 · la página se actualiza: desaparece el avance y aparece el Scope of Work terminado
  tl.to("#pr", { opacity: 0, duration: 0.3 }, tF);
  tl.set("#pr", { display: "none" }, tF + 0.32);
  const tE = Math.max(tF + 1.6, w("cuarto") - 0.75);                         // "Evidence ▸" del ítem 4
  M.curTo("cur", tF + 0.5, pt(1380, 2933 + S2), Math.min(1.0, tE - tF - 0.6));
  M.clic("cur", tE);
  estado(tl, "#pa-0", "#pa-1", tE + 0.08);
  pista(tl, "#pa-c", "y", S0, [[tF + 0.3, 1.0, S2], [tE + 0.25, 0.7, S3]]);
  // cuarto, elemento, material, hoja y vista: cada fila verificada de la cadena
  let tp = tE + 0.5;
  const N = { hoja: 3 };                                                       // "hoja por hoja … la hoja"
  for (const [k, y] of Object.entries(FILA)) {
    const t = Math.max(tp + 0.35, w(k, N[k] || 1) - 0.2);
    M.curTo("cur", t - 0.35, pt(300, y + S3), 0.35); tp = t;
  }
});
