Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const m = M.medir({ u: ["#url-panel", 0.4, 0.6], b: ["#btn0", 0.5, 0.55] }, { mostrar: ["#sf-app"] });
  // continúa el encuadre con que terminó el paso 3 (resumen de Claude Code acercado)
  tl.set("#cam", { scale: 1.4, x: 36 - 448 * 1.25 * 1.4, y: 540 - 560 * 1.25 * 1.4 }, 0);
  // «Entramos»: ⌘clic en la dirección del panel → Safari
  M.curIn("cur", 0, { x: m.u.x + 40, y: m.u.y + 50 });
  M.curTo("cur", 0.02, m.u, 0.3);
  M.clic("cur", 0.34);
  M.camReset("cam", 0.36, 0.32);
  M.cambiarApp(0.6, { menubar: "#mb-v", app: "#a-vs" }, { menubar: "#mb-s", app: "#sf-app" }, 0.3);
  M.cargar("sf", 0.6, 0.3);
  // el correo ya está; Entrar
  M.curTo("cur", 0.8, m.b, 0.42);
  M.clic("cur", 1.25);
  M.cargar("sf", 1.3, 0.35);
  tl.fromTo("#c1", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 1.6);
  tl.set("#c0", { opacity: 0 }, 1.85);
  M.curTo("cur", 1.7, { x: 1440, y: 800 }, 0.8);
  M.fout("#cur", 2.6, 0.3);
  W.rotulo("#rot", 1.9, DUR - 0.3);
  // «Esta es Aura» → «sus citas» → «una seña por validar» → «sesión pendiente de su paquete»
  W.resalte("#h0", w("aura") - 0.05, w("dueña") - 0.1);
  W.resalte("#h1", w("citas") - 0.15, w("seña") - 0.15);
  // acercamiento leve anclado arriba a la izquierda: la barra lateral y las cinco tarjetas siguen enteras
  W.zoom(w("dueña") - 0.2, 1.1, { x: 600, y: 260 }, 1.6);
  W.resalte("#h2", w("seña") - 0.1, w("clientas") - 0.05);
  W.resalte("#h3", w("sesion") - 0.25);
});
