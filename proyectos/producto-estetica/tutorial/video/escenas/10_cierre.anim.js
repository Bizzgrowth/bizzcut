Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  // antes → después: «Y así, tu spa tiene su propio sistema»
  tl.fromTo("#e-antes", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.1);
  tl.to("#c-ser", { clipPath: "inset(0 0 0 0%)", duration: 1.3, ease: "power2.inOut" }, w("spa") - 0.1);
  tl.set("#fv1", { display: "none" }, w("spa") + 0.5); tl.set("#fv2", { display: "inline" }, w("spa") + 0.5);
  tl.to("#e-antes", { opacity: 0, duration: 0.3 }, w("spa") + 0.4);
  tl.fromTo("#e-desp", { opacity: 0 }, { opacity: 1, duration: 0.3 }, w("spa") + 0.9);
  tl.to("#e-desp", { opacity: 0, duration: 0.3 }, w("agenda") - 0.35);
  M.sonido(w("spa"), "zoom_suave");
  // «agenda, seña y recordatorios»
  const ver = (id, t, quita) => { M.cargar("sf", t - 0.22, 0.22); tl.set(id, { opacity: 1 }, t); if (quita) tl.set(quita, { opacity: 0 }, t + 0.05); };
  ver("#c-age", w("agenda") - 0.1, "#c-ser");
  ver("#c-pag", w("seña") - 0.1, "#c-age"); W.resalte("#h-pag", w("seña") + 0.05, w("recordatorios") - 0.15);
  ver("#c-seg", w("recordatorios") - 0.1, "#c-pag"); W.resalte("#h-seg", w("recordatorios") + 0.1, w("marca") - 0.3);
  // «con tu marca»
  ver("#c-ent", w("marca") - 0.35, "#c-seg");
  // «funcionando incluso mientras duermes»: de noche, el Inicio sigue sumando citas que agenda la IA
  const tN = w("funcionando") - 0.1;
  tl.set("#c-ser", { opacity: 1 }, tN); tl.set("#c-ent", { opacity: 0 }, tN + 0.05);
  M.cargar("sf", tN - 0.22, 0.22);
  tl.to("#mb-d", { opacity: 0, duration: 0.4 }, tN); tl.to("#mb-n", { opacity: 1, duration: 0.4 }, tN);
  W.resalte("#h-ia", w("mientras") - 0.2);
});
