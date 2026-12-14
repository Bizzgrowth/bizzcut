Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar("#cur", 0);
  // entra el iPhone de la clienta, a la izquierda del panel
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.3);
  // «Una clienta pregunta por el vestido de lino negro en talla M»
  msgOut(M, "m1", w("pregunta"));
  // «El agente consulta el stock real»: en el panel, la fila VLI-NEG-M
  marcar(tl, "#h1", w("consulta"), w("cuántos") - 0.1);
  msgIn(M, "w", "m2", w("stock") + 0.1, 1.0);
  // «le dice cuántos quedan, el precio y qué talla le sirve»: la respuesta y, en el panel, las 3 unidades
  msgIn(M, "w", "m3", w("cuántos"), 0.6);
  marcar(tl, "#h2", w("cuántos") + 0.05);
});
