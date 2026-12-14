Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const S = -2640;
  tl.set("#pa-c", { y: S }, 0);
  M.curIn("cur", 0.1, pt(900, 520));
  // 1 · cada línea contra lo impreso en el plano: el cursor recorre los textos resaltados de la cadena
  M.curTo("cur", 0.4, pt(470, 3035 + S), Math.max(0.6, w("contrasta") - 0.3));
  M.curTo("cur", Math.max(1.2, w("impreso") - 0.4), pt(560, 3106 + S), 0.6);
  // 2 · qué está confirmado (ítem 4, VERIFIED) y qué falta revisar (ítem 3, TO VERIFY)
  const tOk = Math.max(2.2, w("confirmado") - 0.3), tRev = Math.max(tOk + 1.0, w("falta") - 0.15);
  M.curTo("cur", tOk - 0.5, pt(1396, 2878 + S + 8), 0.6);
  marcar(tl, "#h-ok", tOk, tRev - 0.1);
  M.curTo("cur", tRev - 0.35, pt(1392, 2701 + S + 8), 0.5);
  marcar(tl, "#h-rev", tRev + 0.15, Math.max(tRev + 1.2, w("Con") - 0.2));
  // 3 · con un clic: "⌖ Evidence on ID-804" y el visor lleva al punto exacto de la hoja
  const tC = Math.max(tRev + 1.5, w("clic") + 0.1);
  M.curTo("cur", tC - 0.8, pt(767, 2907 + S), 0.7);
  M.clic("cur", tC);
  tl.fromTo("#ev", { opacity: 0 }, { opacity: 1, duration: 0.25 }, tC + 0.12);
  M.curTo("cur", tC + 0.5, pt(760, 640), 0.8);
  M.cam("cam", Math.max(tC + 0.7, w("exacto") - 0.3), 1.3, { x: 672, y: 545 }, 1.2);
});
