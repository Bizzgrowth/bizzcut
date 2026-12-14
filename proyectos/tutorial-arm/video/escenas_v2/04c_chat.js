Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#l2", "#card"], 0);
  const msg = (sel, t, snd = "linea") => {
    tl.set(sel, { display: "block" }, t);
    tl.fromTo(sel, { opacity: 0, y: 14, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, t);
    M.sonido(t, snd, { db: -8 });
  };
  const typing = (sel, t0, t1) => {
    tl.set(sel, { display: "flex" }, t0); tl.set(sel, { display: "none" }, t1);
    tl.set("#est", { textContent: "escribiendo…" }, t0); tl.set("#est", { textContent: "en línea" }, t1);
    tl.fromTo(`${sel} i`, { opacity: 0.35 }, { opacity: 1, duration: 0.3, stagger: 0.12, yoyo: true, repeat: Math.max(1, Math.round((t1 - t0) / 0.45)), immediateRender: false }, t0);
  };
  // el panel espera; la interesada escribe
  M.cam("cam", 0, 1.15, { x: 700, y: 480 }, 0.01);
  msg("#b1", w("escribe") - 0.1, "respuesta");
  typing("#ty1", w("escribe") + 0.6, w("responde") - 0.1);
  msg("#b2", w("responde") - 0.1);
  msg("#b3", w("datos") - 0.15);
  // la ficha real del catálogo: precio y características
  tl.to("#b3", { boxShadow: "0 0 0 3px rgba(33,192,99,.55)", duration: 0.3 }, w("reales"));
  tl.to("#b3", { boxShadow: "0 1px .5px rgba(0,0,0,.13)", duration: 0.4 }, w("propone") - 0.2);
  msg("#b4", w("propone") - 0.6);
  typing("#ty2", w("propone") - 0.2, w("visita") - 0.05);
  msg("#b5", w("visita") - 0.05);
  // en el panel: el lead aparece al instante
  const tA = w("aparece") - 0.15;
  M.cam("cam", w("panel") - 0.2, 1.6, { x: 560, y: 520 }, 0.8);
  tl.set("#cov", { opacity: 0 }, tA);
  tl.fromTo("#card", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, tA);
  tl.to("#card", { boxShadow: "0 0 0 4px rgba(217,101,59,.85)", duration: 0.25 }, tA + 0.3);
  M.exito(tA);
  // y la conversación completa en la Bandeja
  const tB = w("conversación") - 0.25;
  M.camReset("cam", tB, 0);
  tl.set("#l2", { opacity: 1 }, tB);
  M.sonido(tB, "clic", { db: -10 });
  M.cam("cam", tB + 0.1, 1.35, { x: 900, y: 420 }, 0.9);
});
