Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // el iPhone del cliente entra junto al panel
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.25);
  burbuja(M, "#s1", w("escribe:") + 0.1);
  M.on("#w-typ", w("despidieron") + 0.6, "block"); tl.set("#w-st", { textContent: "escribiendo…" }, w("despidieron") + 0.6);
  M.off("#w-typ", w("Inés,") - 0.1); tl.set("#w-st", { textContent: "en línea" }, w("Inés,") - 0.1);
  burbuja(M, "#s2", w("Inés,") - 0.1);
  // él da sus datos; Inés ofrece las franjas libres del miércoles con un abogado laboral
  burbuja(M, "#s3", w("valor") - 0.3);
  M.on("#w-typ", w("valor") + 0.2, "block"); M.off("#w-typ", w("ofrece") - 0.1);
  burbuja(M, "#s4", w("ofrece") - 0.1);
  tl.set("#ph-hora", { textContent: "23:03" }, w("valor") - 0.3);
  // en el Mac, la semana real del abogado laboral: los huecos del miércoles que ofreció Inés
  M.curIn("cur", 0.5, pt(1250, 330));
  M.curTo("cur", w("horarios") - 0.6, pt(990, 650), 1.0);
  marcar(tl, "#hA", w("horarios"), DUR + 1);
  marcar(tl, "#hB", w("libres"), DUR + 1);
});
