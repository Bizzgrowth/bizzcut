// 10 · Reto y cierre (12 s)
// 0.3–2.8   RETO DEL DÍA 4: Tu pedido → 5 piezas → CLAUDE.md
// 2.9–4.6   "#Día4" y Clawd cae a su lado y celebra
// 5.0       todo se va
// 5.4–6.6   MAÑANA · Día 5 · Orquestación de agentes en paralelo
// 6.8–9.7   cuatro Clawd caen en sus tarjetas y trabajan a la vez; cada uno termina a su ritmo (✓ y salto)
// 9.7–12    calma
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const N = 4;
  const ags = [...Array(N).keys()];
  M.ocultar(["#s10-b", "#s10-cw", ...ags.map((k) => `#r4-acl${k}`), ...ags.map((k) => `#r4-ok${k}`)], 0);

  // 1 · el reto: tu pedido de siempre → las 5 piezas → CLAUDE.md
  M.up("#s10-k", 0.3);
  M.up("#r4-t0", 0.6);
  tl.fromTo("#r4-s0", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }, 1.25);
  M.up("#r4-t1", 1.4);
  tl.fromTo("#r4-s1", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }, 2.05);
  M.up("#r4-t2", 2.2);

  // 2 · #Día4 y Clawd que cae a su lado (por detrás de las tarjetas) y celebra
  tl.fromTo("#s10-h", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.7, ease: "expo.out" }, 2.95);
  M.sonido(2.97, "pop");
  tl.set("#s10-cw", { opacity: 1 }, 3.25);
  M.aterriza("#s10-cw", "#ck10", 3.25, -760);
  M.salta("#s10-cw", 4.1, -60);
  M.fout("#s10-a", 5.0, 0.35);

  // 3 · mañana: Día 5 · Orquestación de agentes en paralelo
  tl.set("#s10-b", { opacity: 1 }, 5.4);
  M.up("#s10-bk", 5.45);
  tl.fromTo("#s10-l1", { opacity: 0, scale: 0.93 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 5.7);
  M.up("#s10-l2", 6.15);

  // 4 · el equipo: las tarjetas suben, los Clawd caen casi juntos y trabajan a la vez
  ags.forEach((k) => M.up(`#r4-ac${k}`, 6.6 + k * 0.08));
  ags.forEach((k) => {
    const t = 7.0 + k * 0.1;
    tl.set(`#r4-acl${k}`, { opacity: 1 }, t);
    M.aterriza(`#r4-acl${k}`, `#ca${k}`, t, -760);
  });
  const fin = [9.0, 9.6, 8.7, 9.3];          // cada uno termina a su ritmo
  ags.forEach((k) => {
    const t0 = 7.85;
    M.walk(`ca${k}`, t0, fin[k]);
    tl.to(`#r4-bf${k}`, { scaleX: 1, duration: fin[k] - t0, ease: "power1.inOut" }, t0);
    tl.to(`#r4-bf${k}`, { backgroundColor: "#3f8f6b", duration: 0.2 }, fin[k]);
    tl.fromTo(`#r4-ok${k}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, fin[k]);
    M.salta(`#r4-acl${k}`, fin[k] + 0.05, -50);
  });
  M.exito(9.6);
  ags.forEach((k) => M.blink(`ca${k}`, 10.6 + k * 0.25));
  // calma: 10,1 → 12 s
});
