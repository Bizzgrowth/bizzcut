// 14 · Mañana, Día 6 (15.6 s; sincronizada con el corte de Dayanne a partir de 7:53.9)
//  0.2  "mañana vamos a conectar algo que va a potencializar…"   MAÑANA · Día 6
//  5.3  "y va a ser nuestro segundo cerebro"                      Conecta tu segundo cerebro
//  6.6  "con Notion"   8.8 "con Obsidian"
// 10.9  "para que la IA pueda consultar y conectar toda la información"   Clawd cae y se conecta a las dos
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const K = [0, 1];
  const pt = M.medir({ hub: ["#d6-hub", 0.5, 1], h0: ["#d6-h0", 0.5, 0], h1: ["#d6-h1", 0.5, 0] });
  M.ocultar(["#d6-hub", "#d6-l2", "#d6-h0", "#d6-h1", ...K.map((k) => `#d6-ln${k}`)], 0);

  M.up("#d6-k", 0.2);
  tl.fromTo("#d6-l1", { opacity: 0, scale: 0.93 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.5);
  M.sonido(0.55, "pop", { db: -4 });
  M.up("#d6-l2", 5.3);

  [6.6, 8.8].forEach((t, k) => { M.up(`#d6-h${k}`, t); M.sonido(t + 0.02, "pop", { db: -5, tono: k }); });

  tl.set("#d6-hub", { opacity: 1 }, 10.6);
  M.aterriza("#d6-hub", "#c6", 10.6, -900);
  K.forEach((k) => {
    const p = document.querySelector(`#d6-ln${k}`), a = pt.hub, b = pt[`h${k}`];
    const ay = a.y + 8, by = b.y - 6, my = (ay + by) / 2;
    p.setAttribute("d", `M${a.x} ${ay} C${a.x} ${my} ${b.x} ${my} ${b.x} ${by}`);
    const t = 11.3 + k * 0.3;
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.25 }, t);
    tl.to(`#d6-h${k}`, { borderColor: "#d9653b", duration: 0.2 }, t + 0.15);
    tl.to(`#d6-h${k}`, { scale: 1.04, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t + 0.15);
    M.sonido(t + 0.15, "tic", { db: -7, tono: k });
  });
  tl.fromTo(K.map((k) => `#d6-ln${k}`), { strokeDashoffset: 0 }, { strokeDashoffset: -104, duration: 4.3, ease: "none" }, 11.3);
  M.salta("#d6-hub", 12.6, -34);
  M.exito(12.6);
  M.blink("c6", 14.0);
  M.blink("c6", 15.2);
});
