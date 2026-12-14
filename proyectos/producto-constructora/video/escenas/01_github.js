Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const sc = (t, yCss, d) => tl.to("#c1-s", { y: -yCss * 1.25, duration: d, ease: "sine.inOut" }, t);
  // abre directo en el README (título y lema resaltados), sin la raíz del repo ni la fila del último commit
  tl.set("#c1-s", { y: -1300 * 1.25 }, 0);
  marcar(tl, "#h2", 0.1, 1.45);
  M.curIn("cur", 0.2, pt(1250, 520));
  // «Si tienes una constructora, esto te pasa»: despacio, la tabla «Qué resuelve»
  sc(1.4, 2116.8, 1.5);
  M.curTo("cur", 1.4, pt(1180, 640), 1.4);
  // «un cliente escribe por WhatsApp… ya contrató a otro»: la fila del prospecto que nadie responde, con un zoom suave
  marcar(tl, "#h1", w("cliente") - 0.1, w("Bizzgrowth") - 0.3);
  // encuadre: arriba entre la lista y «Qué resuelve», abajo entre la tabla y «Capturas» (espacio en blanco)
  tl.to("#cam", { scale: 1.22, x: 36 - 60 * 1.25 * 1.22, y: -120 * 1.25 * 1.22, duration: 1.6, ease: "power2.inOut" }, w("cliente") + 0.1);
  M.curTo("cur", w("cliente") + 0.3, pt(700, 240), 1.4);
  // «Bizzgrowth Constructora es un CRM con IA…»: el título y el lema del README
  const tB = w("Bizzgrowth") - 0.15;
  desZoom(M, tB, 1.3);
  sc(tB, 1300, 1.8);
  marcar(tl, "#h2", tB + 1.6, w("hecho") + 0.2);
  M.curTo("cur", tB + 0.3, pt(1150, 560), 1.4);
  // «hecho para empresas de construcción y remodelación»: las capturas reales del producto
  sc(w("hecho") + 0.3, 2760, 2.2);
  M.curTo("cur", w("hecho") + 0.6, pt(1250, 470), 1.2);
});
