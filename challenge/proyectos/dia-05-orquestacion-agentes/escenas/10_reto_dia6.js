// 10 · Reto y cierre (12 s)
// 0.3–2.8   RETO DEL DÍA 5: Brief → Tareas que no dependan entre sí → En paralelo
// 2.9–4.6   "#Día5" y Clawd cae a su lado y celebra
// 5.0       todo se va
// 5.4–6.6   MAÑANA · Día 6 · Conecta tu segundo cerebro
// 6.7–9.4   Notion · Obsidian · Graphify; Clawd cae encima y se conecta a las tres (líneas, 8.0–8.6)
// 9.6–12    salta; calma
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const K = [0, 1, 2];
  const pt = M.medir({
    hub: ["#r5-hub", 0.5, 1],
    h0: ["#r5-h0", 0.5, 0], h1: ["#r5-h1", 0.5, 0], h2: ["#r5-h2", 0.5, 0],
  });
  M.ocultar(["#s10-b", "#s10-cw", "#r5-hub", ...K.map((k) => `#r5-ln${k}`)], 0);

  // 1 · el reto
  M.up("#s10-k", 0.3);
  M.up("#r5-t0", 0.6);
  tl.fromTo("#r5-s0", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }, 1.25);
  M.up("#r5-t1", 1.4);
  tl.fromTo("#r5-s1", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }, 2.05);
  M.up("#r5-t2", 2.2);

  // 2 · #Día5 y Clawd que cae a su lado y celebra
  tl.fromTo("#s10-h", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.7, ease: "expo.out" }, 2.95);
  M.sonido(2.97, "pop");
  tl.set("#s10-cw", { opacity: 1 }, 3.25);
  M.aterriza("#s10-cw", "#ck10", 3.25, -760);
  M.salta("#s10-cw", 4.1, -60);
  M.fout("#s10-a", 5.0, 0.35);

  // 3 · mañana: Día 6 · Conecta tu segundo cerebro
  tl.set("#s10-b", { opacity: 1 }, 5.4);
  M.up("#s10-bk", 5.45);
  tl.fromTo("#s10-l1", { opacity: 0, scale: 0.93 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 5.7);
  M.up("#s10-l2", 6.15);

  // 4 · Notion · Obsidian · Graphify, y Clawd conectado a las tres
  K.forEach((k) => { M.up(`#r5-h${k}`, 6.7 + k * 0.15); M.sonido(6.72 + k * 0.15, "pop", { db: -5, tono: k }); });
  tl.set("#r5-hub", { opacity: 1 }, 7.3);
  M.aterriza("#r5-hub", "#ck6", 7.3, -900);
  K.forEach((k) => {
    const p = document.querySelector(`#r5-ln${k}`), a = pt.hub, b = pt[`h${k}`];
    const ay = a.y + 8, by = b.y - 6, my = (ay + by) / 2;
    p.setAttribute("d", `M${a.x} ${ay} C${a.x} ${my} ${b.x} ${my} ${b.x} ${by}`);
    const t = 8.0 + k * 0.25;
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.25 }, t);
    tl.to(`#r5-h${k}`, { borderColor: "#d9653b", duration: 0.2 }, t + 0.15);
    tl.to(`#r5-h${k}`, { scale: 1.04, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t + 0.15);
    M.sonido(t + 0.15, "tic", { db: -7, tono: k });
  });
  tl.fromTo(K.map((k) => `#r5-ln${k}`), { strokeDashoffset: 0 }, { strokeDashoffset: -104, duration: 4, ease: "none" }, 8.0);
  M.salta("#r5-hub", 9.6, -34);
  M.exito(9.6);
  M.blink("ck6", 10.6);
  M.blink("ck6", 11.5);
});
