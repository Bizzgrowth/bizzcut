// v2_01 · La pregunta (10.30 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  0     armada: nube con la propuesta que imaginabas · chat genérico vacío · "tú"
//  0.68  "¿Alguna" ✓ · 1.14 "vez" ✓ · 1.58 "le" ✓
//  1.84  "han pedido algo": se escribe el pedido → 2.72 enviado ("algo" 2.42–2.68)
//  2.94  "inteligencia artificial": la IA piensa hasta 6.29
//  6.29  "les ha entregado algo": la respuesta línea a línea; ámbar en 6.83 · 7.05 · 7.29 · 7.50
//  7.57  "completamente diferente": ≠ grande entre la nube y el chat
//  9.47  "tenían en mente": la nube late · quieta hasta 10.30
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // ---------------- medir antes de animar: el ≠ va justo entre la nube y el chat
  const m = M.medir({
    nubeR: ["#e01-nube .e01-nsvg path", 1, 0.5],
    chatL: ["#e01-chat", 0, 0.5],
    doc: ["#e01-doc", 0.5, 0.5],
  });
  tl.set("#e01-neq", { left: (m.nubeR.x + m.chatL.x) / 2, top: m.doc.y }, 0);

  const popc = (sel, t, s = 0.4) => tl.fromTo(sel, { opacity: 0, scale: s }, { opacity: 1, scale: 1, duration: 0.38, ease: "back.out(2.4)" }, t);

  // =============================== 1 · lo que imaginabas: los ✓ se encienden
  [0.68, 1.14, 1.58].forEach((t, k) => {
    popc(`#e01-oki${k}`, t);
    M.sonido(t + 0.02, "pop", { db: -8 });
  });

  // =============================== 2 · el pedido
  tl.set("#e01-ph", { opacity: 0 }, 1.84);
  tl.set("#e01-car", { opacity: 1 }, 1.84);
  tl.to("#e01-send", { backgroundColor: "#5a63e8", duration: 0.15 }, 1.9);
  const finTx = M.type("#e01-tx", 1.86, 0.024);
  const ENTER = Math.max(finTx + 0.06, 2.7);
  tl.set(["#e01-tx", "#e01-car"], { opacity: 0 }, ENTER);
  tl.set("#e01-ph", { opacity: 1 }, ENTER);
  tl.to("#e01-send", { backgroundColor: "#d8d3c8", duration: 0.15 }, ENTER);
  tl.fromTo("#e01-um", { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)", transformOrigin: "100% 100%" }, ENTER + 0.02);
  M.sonido(ENTER, "envio", { db: -6 });
  tl.to("#e01-hola", { opacity: 0, y: -16, duration: 0.12, ease: "power2.in" }, ENTER - 0.04);

  // =============================== 3 · la IA piensa
  tl.fromTo("#e01-pens", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 2.94);
  const dots = document.querySelectorAll("#e01-pens i");
  for (let t = 3.1; t < 6.05; t += 0.5) {
    dots.forEach((d, k) => tl.to(d, { y: -9, duration: 0.16, ease: "power1.out", yoyo: true, repeat: 1 }, t + k * 0.11));
  }
  tl.to("#e01-pens", { opacity: 0, duration: 0.12 }, 6.29);

  // =============================== 4 · llega la respuesta: otra cosa
  M.sonido(6.32, "respuesta", { db: -6 });
  tl.set("#e01-resp", { borderLeftColor: "#ece7dd" }, 6.33);
  ["#e01-r0", "#e01-r1", "#e01-r2", "#e01-r3"].forEach((sel, k) => {
    tl.fromTo(sel, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.28, ease: E }, 6.33 + k * 0.2);
  });
  tl.fromTo("#e01-r4", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 7.15);
  [6.83, 7.05, 7.29, 7.5].forEach((t, k) => {
    tl.to(`#e01-c${k}`, { backgroundColor: "#fbeed3", borderColor: "#d98a1c", color: "#9a5a0a", duration: 0.2, ease: "power2.out" }, t);
    tl.fromTo(`#e01-c${k}`, { scale: 1 }, { scale: 1.08, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1 }, t);
    M.sonido(t + 0.01, "tic", { db: -9 });
  });
  tl.to("#e01-resp", { borderLeftColor: "#d98a1c", duration: 0.25 }, 7.57);

  // =============================== 5 · ≠
  tl.fromTo("#e01-neq", { opacity: 0, scale: 0.2, rotation: -25 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.2)" }, 7.6);
  M.sonido(7.6, "whip", { db: -5 });
  tl.fromTo("#e01-neq span", { scale: 1 }, { scale: 1.1, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1 }, 8.45);

  // =============================== 6 · "tenían en mente": la nube late y queda quieta
  tl.fromTo("#e01-nube", { scale: 1 }, { scale: 1.025, duration: 0.22, ease: "power2.out", yoyo: true, repeat: 1, transformOrigin: "50% 50%" }, 9.47);
  M.sonido(9.48, "pop", { db: -9 });
});
