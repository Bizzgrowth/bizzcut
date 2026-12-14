// v2_03 · ¿Y si le das contexto? (15.57 s; tiempos = palabras de Dayanne, relativos al segundo 0)
//   0.0   armada: título, Clawd y cuatro huecos de contexto vacíos
//   1.53  "misma (inteligencia artificial)": misma IA
//   3.71  "mismo objetivo": tarjeta Objetivo · Propuesta para el hotel
//   5.96  "el negocio": empresa.md · 6.45 "la tarifa": tarifas.md · 7.13 "el cliente": notas_reunion.md
//   7.69  "lo que realmente necesitamos": propuesta_ejemplo.md
//   8.35  las tarjetas viajan a Clawd; lee (✻ Thinking…, 8.7–9.35)
//   9.4   "el resultado": Chrome se abre desde Clawd con la propuesta real de Casa Marea
//  10.45  "una propuesta comercial": leve zoom a la portada (sostenido)
//  12.85  "lista para enviar": sello ✓ · quieto hasta el final
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const E = "power3.out";
  const SC = M.SC;

  const pt = M.medir({
    cl: "#e03-cl", f0: "#e03-f0", f1: "#e03-f1", f2: "#e03-f2", f3: "#e03-f3",
  });
  // página real (captura a 2×: px lógicos = px de la imagen / 2). Puntos de la portada medidos en la captura.
  const PG = { kickerY: 100, pillsY: 450, x0: 400, titR: 907, titY0: 220, titY1: 270 };   // v4: encabezado de la propuesta clara
  const pg = M.medir({ a: ["#e03-pg", 0, 0] }).a;           // esquina de la página con scroll 0 (lógico)

  // ================= 0–5.9 · misma IA, mismo objetivo =================
  M.blink("e03-cl", 0.8);
  M.bob("e03-cl", 0.2, 8.3, -6, 0.42);
  tl.fromTo("#e03-ia", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 1.5);
  M.sonido(1.5, "pop", { db: -8 });
  M.blink("e03-cl", 2.9);
  tl.fromTo("#e03-obj", { opacity: 0, y: 24, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, 3.68);
  M.sonido(3.7, "pop", { db: -5 });
  // "esta vez conoce": los huecos se encienden
  tl.to(".e03-slot", { borderColor: "#9cc9b4", duration: 0.35, stagger: 0.06 }, 5.1);
  M.blink("e03-cl", 5.3);

  // ================= 5.9–8.1 · las cuatro tarjetas, al nombrarlas =================
  [5.92, 6.42, 7.08, 7.65].forEach((t, k) => {
    tl.fromTo(`#e03-f${k}`, { opacity: 0, x: -50, scale: 0.96 }, { opacity: 1, x: 0, scale: 1, duration: 0.45, ease: "back.out(1.5)" }, t);
    M.sonido(t, "pop", { db: -5, tono: k });
    tl.to(`#e03-h${k} > *`, { opacity: 0, duration: 0.15 }, t);      // el hueco se llena: su contenido tenue se va
  });

  // ================= 8.35–9.35 · viajan a Clawd y las lee =================
  [0, 1, 2, 3].forEach((k) => {
    const p = pt[`f${k}`], t = 8.35 + k * 0.09;
    tl.to(`#e03-f${k}`, { x: pt.cl.x - p.x, y: pt.cl.y - p.y, scale: 0.12, opacity: 0, duration: 0.55, ease: "power2.in" }, t);
    M.sonido(t, "whoosh", { db: -14 });
  });
  tl.to("#e03-cl", { scaleY: 0.86, scaleX: 1.07, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 3 }, 8.85);
  tl.to("#e03-ia", { opacity: 0, duration: 0.2 }, 8.55);
  tl.fromTo("#e03-spw", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.25 }, 8.7);
  M.spin("e03-sp", 8.7, 9.45);
  tl.to("#e03-cl-e", { x: 0.5, duration: 0.14, yoyo: true, repeat: 3, ease: "sine.inOut" }, 8.95);   // los ojos recorren el texto
  M.salta("#e03-clw", 9.2, -40);

  // ================= 9.4 · Chrome se abre desde Clawd, ya pintado =================
  const tC = 9.4;
  tl.set("#e03-l2", { transformOrigin: `${pt.cl.x}px ${pt.cl.y}px` }, 0);
  tl.fromTo("#e03-l2", { scale: 0.08, borderRadius: 120 },
    { scale: 1, borderRadius: 0, duration: 0.5, ease: "power3.inOut", immediateRender: false }, tC);
  tl.fromTo("#e03-l2", { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, tC);
  M.sonido(tC + 0.1, "cambiar_app");
  tl.set("#e03-g", { opacity: 0 }, tC + 0.55);

  // ================= 10.45 · leve zoom a la portada (sube un poco la página para que entren las pastillas) =================
  const S = 20;                                              // scroll de la página (px lógicos)
  const s = 1.75;
  const fh = 864 / s;                                         // alto del encuadre (lógico)
  const top = pg.y + PG.kickerY - S - (fh - (PG.pillsY - PG.kickerY)) / 2;
  const left = pg.x + PG.x0 - 96 / (SC * s);                  // el titular arranca a 96 px reales del borde
  const tZ = 10.45;
  tl.to("#e03-pg", { y: -S, duration: 1.1, ease: "power2.inOut" }, tZ);
  M.cam("e03-c2", tZ, s, { x: left + 768 / s, y: top + fh / 2 }, 1.1);

  // ================= 12.85 · ✓ lista para enviar =================
  // a la derecha del titular, por encima de la esquina BR (y < 698)
  const titRreal = (pg.x + PG.titR - left) * SC * s;
  tl.set("#e03-sello", { left: Math.round(titRreal + 70), top: 130, rotation: -6 }, 0);
  tl.fromTo("#e03-sello", { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, 12.85);
  M.sonido(12.85, "exito");
});
