// 12 · El ciclo (16.5 s; sincronizada con el corte de Dayanne a partir de 6:44.1)
//  0.3  "no se trata simplemente de generar el contenido o ejecutar tareas"   un agente saca web · Instagram · WhatsApp
//  8.2  "procesos de validación… donde estemos verificando"                  VALIDAR ES PARTE DEL PROCESO
// 11.9  "Un agente ejecuta"   13.3 "otro puede revisar"   14.8 "y nosotros tomamos las decisiones"
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // la fila arranca con la primera tarjeta centrada y se corre a medida que entran las otras
  tl.set("#c-fila", { x: 612 }, 0);
  tl.to("#c-fila", { x: 306, duration: 0.7, ease: "power2.inOut" }, 8.9);
  tl.to("#c-fila", { x: 0, duration: 0.7, ease: "power2.inOut" }, 14.3);
  // ejecutar: el agente produce
  tl.fromTo("#c-n0", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: E }, 0.3);
  M.sonido(0.35, "pop", { db: -5 });
  [1.4, 2.6, 3.8].forEach((t, k) => {
    tl.fromTo(`#c-e${k}`, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.35, ease: "back.out(2)" }, t);
    M.salta("#c-n0 .clawd", t - 0.15, -18);
    M.sonido(t, "archivo", { db: -8 });
  });
  M.blink("c0", 5.6);
  M.blink("c0", 7.2);

  // validar
  M.pop("#c-k", 8.2, 0.4);
  M.sonido(8.25, "pop", { db: -4 });
  tl.fromTo("#c-fl0", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 9.0);
  tl.fromTo("#c-n1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: E }, 9.2);
  M.sonido(9.25, "pop", { db: -5, tono: 1 });
  tl.to("#c-n1 .c-ic", { rotation: -12, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 10.0);
  M.blink("c1", 10.9);

  // el ciclo
  const marca = (k, t, c) => {
    tl.to(`#c-n${k}`, { borderColor: c, duration: 0.25 }, t);
    tl.to(`#c-n${k}`, { scale: 1.04, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, t);
    M.sonido(t, "tic", { db: -6, tono: k });
  };
  marca(0, 11.9, "#d9653b");
  marca(1, 13.3, "#e2a535");
  tl.to("#c-n0", { borderColor: "#e4ded2", duration: 0.3 }, 13.3);
  tl.fromTo("#c-fl1", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 14.4);
  tl.fromTo("#c-n2", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: E }, 14.6);
  tl.to("#c-n1", { borderColor: "#e4ded2", duration: 0.3 }, 14.8);
  tl.to("#c-n2", { borderColor: "#d9653b", duration: 0.25 }, 15.0);
  tl.fromTo("#c-ok", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, 15.2);
  M.sonido(15.2, "aceptar", { db: -3 });
  // vuelta punteada de "Tú decides" a "Ejecuta"
  const p = document.querySelector("#c-ln");
  // centros finales de las tarjetas (fila centrada de 1694 px): 348 y 1572; borde de arriba en y = 270
  p.setAttribute("d", "M1572 256 C1572 150 348 150 348 256");
  tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 15.5);
  tl.fromTo(p, { strokeDashoffset: 0 }, { strokeDashoffset: -52, duration: 1.0, ease: "none" }, 15.5);
  M.exito(15.3);
});
