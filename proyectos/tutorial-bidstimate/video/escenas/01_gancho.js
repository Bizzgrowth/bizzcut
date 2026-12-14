Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const S0 = -700;                         // el visor se abrió desde la hoja de contactos: al cerrarlo la ficha está ahí
  // 1 · leyendo el plano: el cursor recorre la planta y acerca un nivel con +
  M.curIn("cur", 0.1, pt(520, 360));
  M.curTo("cur", 0.3, pt(760, 430), Math.max(0.8, w("convierte") - 0.9));
  const z1 = Math.max(1.6, w("planos") - 0.1);
  M.curTo("cur", z1 - 0.7, C.vz_in, 0.6);
  M.clic("cur", z1);
  tl.set("#v0z", { opacity: 1 }, z1 + 0.05);
  tl.to("#v0z img", { scale: 1.302, duration: 0.45, ease: "power2.out" }, z1 + 0.05);
  tl.set("#v1", { opacity: 1 }, z1 + 0.5); tl.set("#v0z, #v0", { opacity: 0 }, z1 + 0.51);
  M.curTo("cur", z1 + 0.4, pt(640, 470), 1.0);
  // 2 · cierra el visor y la ficha sube a sus cifras: zonas, ítems, preguntas abiertas y precisión
  const tC = Math.max(z1 + 1.6, w("alcance") - 0.35);
  M.curTo("cur", tC - 0.7, C.vz_close, 0.6);
  M.clic("cur", tC);
  tl.to("#v1", { opacity: 0, duration: 0.2 }, tC + 0.06);
  pista(tl, "#pa-c", "y", S0, [[tC + 0.45, 1.3, 0, "sine.inOut"]]);
  M.curTo("cur", tC + 0.3, pt(1180, 330), 0.9);
  marcar(tl, "#h-st", w("revisar") - 0.6, DUR);
});
