// v2_07 · Reglas de oro (39.2 s; tiempos = palabras de Dayanne, beats/v2_07.txt)
//  0.0  el documento ya armado ("todos estos pasos")
//  3.5  "reglas de oro": el título cambia
//  4.3  1 · "analiza los documentos disponibles"
//  6.4  2 · "lee la transcripción de la reunión" (8.6) · "el contexto o la idea del negocio" (10.9)
// 11.9  3 · proceso 12.9 · actores 14.5 · entradas 15.5 · salidas 16.5 · herramientas 17.3 · reglas de negocio 18.4
// 19.6  4 · "no inventes requisitos" (19.9)
// 23.5  5 · "identifica dudas que bloquean decisiones" → 28.3 "si no tienes algo, pregúntame"
// 29.8  6 · "prepara el contexto inicial" (30.6) · "actualiza la documentación" (32.9)
// 36.3  "implementar código": se marca "Antes de implementar código" · 37.2 todo listo (✓) · calma hasta 39.2
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // nota: prompts completos en la descripción
  tl.fromTo("#pdesc", { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.8);
  tl.fromTo("#pdesc .pdesc-fl", { y: -4 }, { y: 4, duration: 0.55, yoyo: true, repeat: 5, ease: "sine.inOut" }, 1.3);
  const E = "power3.out";
  const N = 6;
  const DIM = 0.55;

  const marca = (id, t, d = 0.45) => tl.to(`#${id}`, { backgroundSize: "100% 44%", duration: d, ease: "power2.out" }, t);
  const fuerte = (id, t) => {
    tl.to(`#${id}`, { backgroundSize: "100% 100%", color: "#3a22b8", duration: 0.4, ease: "power2.out" }, t);
    tl.fromTo(`#${id}`, { scale: 1 }, { scale: 1.06, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", display: "inline-block" }, t);
  };

  // ---------- título: "Reglas de oro" ----------
  tl.to("#t0", { opacity: 0, y: -18, duration: 0.25 }, 3.45);
  tl.fromTo("#t1", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 3.55);
  M.sonido(3.55, "pop", { db: -6 });

  // ---------- punto activo ----------
  const activar = (k, t) => {
    for (let j = 0; j < N; j++) {
      if (j === k) continue;
      tl.to(`#it${j}`, { opacity: DIM, backgroundColor: "rgba(246,244,255,0)", boxShadow: "inset 0 0 0 0 #5b3fd9", scale: 1, duration: 0.35 }, t);
    }
    tl.to(`#it${k}`, { opacity: 1, backgroundColor: "#f6f4ff", boxShadow: "inset 5px 0 0 0 #5b3fd9", duration: 0.35 }, t);
    tl.fromTo(`#it${k}`, { scale: 1 }, { scale: 1.015, duration: 0.45, ease: "back.out(2)" }, t);
    tl.to(`#n${k}`, { backgroundColor: "#5b3fd9", color: "#ffffff", duration: 0.25 }, t);
    // palabra clave a la izquierda
    tl.to(`#k${k}`, { backgroundColor: "#ffffff", color: "#1e2229", boxShadow: "0 14px 30px -16px rgba(62,44,140,.35), 0 0 0 2px #e6e0f7", duration: 0.3 }, t);
    tl.to(`#k${k} .g-ki`, { backgroundColor: "#5b3fd9", color: "#ffffff", duration: 0.3 }, t);
    tl.fromTo(`#k${k}`, { x: -10 }, { x: 0, duration: 0.4, ease: "back.out(2)" }, t);
    M.sonido(t, "tic", { db: -8, tono: k });
    if (k > 0) hecho(k - 1, t);
  };
  const hecho = (k, t) => {
    tl.to(`#n${k}`, { backgroundColor: "#3f8f6b", duration: 0.25 }, t);
    tl.to(`#n${k} b`, { opacity: 0, duration: 0.15 }, t);
    tl.fromTo(`#n${k} i`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(3)" }, t + 0.05);
    tl.to(`#k${k}`, { backgroundColor: "rgba(255,255,255,0)", color: "#4b4560", boxShadow: "0 0 0 0 rgba(0,0,0,0), 0 0 0 0 #e6e0f7", duration: 0.3 }, t);
    tl.to(`#k${k} .g-ki`, { backgroundColor: "#e3f1e9", color: "#3f8f6b", duration: 0.3 }, t);
    tl.fromTo(`#kb${k}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(3)" }, t + 0.05);
  };

  // 1 · documentos
  activar(0, 4.3);
  marca("m1", 4.6, 0.9);
  // 2 · reunión o idea del negocio
  activar(1, 6.4);
  marca("m2a", 8.6);
  marca("m2b", 10.9);
  // 3 · proceso, actores, entradas, salidas, herramientas, reglas
  activar(2, 11.9);
  [["m3a", 12.9], ["m3b", 14.5], ["m3c", 15.5], ["m3d", 16.5], ["m3e", 17.3], ["m3f", 18.4]].forEach(([id, t]) => marca(id, t, 0.35));
  // 4 · no inventes requisitos
  activar(3, 19.6);
  fuerte("m4", 19.9);
  M.sonido(19.95, "pop", { db: -5 });
  // 5 · dudas → pregúntame
  activar(4, 23.5);
  fuerte("m5", 28.3);
  M.sonido(28.35, "pop", { db: -5 });
  // 6 · contexto y documentación
  activar(5, 29.8);
  marca("m6a", 30.6);
  marca("m6b", 32.9);

  // ---------- antes de implementar código → todo listo ----------
  marca("m0", 36.3, 0.5);
  tl.to("#m0", { color: "#3a22b8", duration: 0.3 }, 36.3);
  hecho(5, 37.2);
  for (let j = 0; j < N; j++) {
    tl.to(`#it${j}`, { opacity: 1, backgroundColor: "rgba(246,244,255,0)", boxShadow: "inset 0 0 0 0 #5b3fd9", scale: 1, duration: 0.45 }, 37.2 + j * 0.06);
  }
  M.exito(37.3);
});
