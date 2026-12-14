Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#bb", "#cur"], 0);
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
  // en el Mac, la misma conversación va apareciendo (la tapa de abajo baja con cada mensaje)
  const mac = (t, top) => { tl.set("#cov", { top, height: 654 - top }, t); };
  const pv = (t, i) => { for (let k = 1; k <= 4; k++) tl.set(`#pv${k}`, { display: k === i ? "block" : "none" }, t); };
  const t1 = w("escribe") - 0.1;
  msg("#b1", t1, "respuesta"); mac(t1 + 0.3, 422);
  typing("#ty1", t1 + 0.6, w("responde") - 0.1);
  const t2 = w("responde") - 0.1;
  msg("#b2", t2); mac(t2 + 0.15, 518); pv(t2 + 0.15, 2);
  const t3 = w("datos") - 0.15;
  msg("#b3", t3); mac(t3 + 0.15, 654); pv(t3 + 0.15, 3);
  const t4 = w("propone") - 0.6;
  msg("#b4", t4); pv(t4 + 0.3, 4); tl.set("#pt", { textContent: "8:04 p. m." }, t4 + 0.3);
  tl.set("#bb", { opacity: 1 }, t4 + 0.3); tl.set("#bt", { opacity: 0 }, t4 + 0.3); mac(t4 + 0.3, 562);
  typing("#ty2", t4 + 0.4, w("visita") - 0.05);
  const t5 = w("visita") - 0.05;
  msg("#b5", t5); mac(t5 + 0.15, 654); tl.set(["#pv", "#pt"], { display: "none" }, t5 + 0.15);   // la captura ya muestra el último
  // en el panel: el celular sale; el lead está arriba en la bandeja, con toda la conversación
  tl.to("#ph", { y: 1100, duration: 0.6, ease: "power2.in" }, w("panel") - 0.6);
  marcar(tl, "#h-row", w("aparece") - 0.1, w("conversación") - 0.4);
  marcar(tl, "#h-chat", w("conversación") - 0.3, DUR);
});
