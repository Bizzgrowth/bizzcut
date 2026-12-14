// v2_15 · No solo texto: procesos (13.56 s; tiempos = palabras de Dayanne)
//  0.0  burbuja de chat escribiendo (tres puntos)              "Generar texto"
//  4.3  "generar texto": se llena de líneas · 4.7 "Solo texto"
//  5.6  "sino…": la burbuja estalla; título "Procesos del negocio"; salen 5 pasos encadenados a todo el ancho (6.0–7.3)
//  7.64 "optimizables" → Optimizar · 8.82 "automatizados" → Automatizar
//  9.7  "los procesos": la vuelta punteada cierra el ciclo y el proceso corre solo
// 11.7  "repetibles": contador de vueltas · 12.66 "nos repetimos mucho": acelera
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const DUR = 13.56;
  const pt = M.medir({
    bw: ["#p-bw", 0, 0], s0: "#p-s0", s4: "#p-s4",
    s0b: ["#p-s0", 0.5, 1], s4b: ["#p-s4", 0.5, 1],
  });

  // --- la burbuja escribe (0–4.3)
  for (let c = 0; c < 6; c++) {
    [0, 1, 2].forEach((k) => tl.to(`#p-d${k}`, { y: -12, backgroundColor: "#9d8fe0", duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0.15 + c * 0.66 + k * 0.14));
  }
  tl.to("#p-dots", { opacity: 0, duration: 0.15 }, 4.25);
  [0, 1, 2, 3].forEach((k) => tl.to(`#p-ln${k}`, { scaleX: 1, duration: 0.3, ease: "power2.out" }, 4.3 + k * 0.12));
  M.sonido(4.3, "teclado", { dur: 0.6, db: -12 });
  tl.fromTo("#p-tag", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 4.7);

  // --- sino: la burbuja estalla en un proceso de cinco pasos (5.57)
  const bc = M.medir({ b: "#p-bw" }).b;
  tl.to("#p-tag", { opacity: 0, duration: 0.2 }, 5.5);
  tl.to("#p-bw", { x: 960 - bc.x, y: pt.s0.y - bc.y, scale: 0.22, opacity: 0, duration: 0.5, ease: "power3.in" }, 5.55);
  M.sonido(5.55, "whoosh", { db: -10 });
  tl.to("#p-t0", { opacity: 0, y: -16, duration: 0.25 }, 5.57);
  tl.fromTo("#p-t1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 5.7);
  const cx = [0, 1, 2, 3, 4].map((k) => M.medir({ c: `#p-s${k}` }).c.x);
  [0, 1, 2, 3, 4].forEach((k) => {
    const t = 6.0 + k * 0.2;
    tl.fromTo(`#p-s${k}`, { opacity: 0, x: (960 - cx[k]) * 0.85, scale: 0.6 }, { opacity: 1, x: 0, scale: 1, duration: 0.55, ease: "back.out(1.3)" }, t);
    M.sonido(t, "pop", { db: -7, tono: k });
    if (k < 4) tl.fromTo(`#p-fl${k}`, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }, 7.0 + k * 0.08);
  });

  // --- optimizar · automatizar
  tl.fromTo("#p-op", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.5)" }, 7.6);
  M.sonido(7.62, "pop", { db: -4 });
  tl.fromTo("#p-op .p-pi svg", { rotation: -70 }, { rotation: 0, duration: 0.6, ease: "back.out(2)" }, 7.7);
  tl.fromTo("#p-au", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.5)" }, 8.8);
  M.sonido(8.82, "pop", { db: -4, tono: 2 });
  tl.fromTo("#p-au .p-pi svg", { scale: 0.4 }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, 8.9);

  // --- el ciclo: la vuelta punteada de Registro a Pedido (9.7)
  const yb = pt.s0b.y, yl = yb + 50, r = 22, x0 = pt.s0b.x, x4 = pt.s4b.x;
  const p = document.querySelector("#p-path");
  p.setAttribute("d", `M${x4} ${yb + 8} V${yl - r} Q${x4} ${yl} ${x4 - r} ${yl} H${x0 + r} Q${x0} ${yl} ${x0} ${yl - r} V${yb + 8}`);
  const punta = document.querySelector("#p-punta");
  punta.setAttribute("d", `M${x0 - 11} ${yb + 22} L${x0} ${yb + 9} L${x0 + 11} ${yb + 22}`);
  tl.fromTo([p, punta], { opacity: 0 }, { opacity: 1, duration: 0.45 }, 9.7);
  tl.fromTo(p, { strokeDashoffset: 0 }, { strokeDashoffset: -140, duration: DUR - 9.7, ease: "none" }, 9.7);
  const cnt = document.querySelector("#p-cnt");
  tl.set("#p-cnt", { left: (x0 + x4) / 2 - cnt.offsetWidth / 2, top: yl - cnt.offsetHeight / 2 }, 0);

  // el proceso corre solo: cada paso se enciende en orden y la vuelta empieza otra vez
  const enciende = (k, t, d) => {
    tl.to(`#p-s${k}`, { borderColor: "#5b3fd9", duration: 0.05 }, t);
    tl.to(`#p-i${k}`, { backgroundColor: "#5b3fd9", color: "#ffffff", duration: 0.05 }, t);
    tl.to(`#p-s${k}`, { borderColor: "#ebe5da", duration: 0.1 }, t + d);
    tl.to(`#p-i${k}`, { backgroundColor: "#ece8ff", color: "#5b3fd9", duration: 0.1 }, t + d);
  };
  // ritmo: 1 s por vuelta y, desde "nos repetimos mucho" (12.4), cada vez más rápido
  let t = 10.0, paso = 0.2;
  while (t < DUR - 0.12) {
    for (let k = 0; k < 5 && t < DUR - 0.12; k++) {
      enciende(k, t, Math.min(paso * 0.9, 0.2));
      if (paso > 0.1) M.sonido(t, "tic", { db: -15, tono: k });
      t += paso;
      if (t > 12.3) paso = Math.max(0.05, paso * 0.86);
    }
  }
  // contador de vueltas desde "repetibles" (11.7): ya van 2, y luego se dispara
  tl.fromTo("#p-cnt", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, 11.65);
  M.sonido(11.7, "pop", { db: -4 });
  tl.set("#p-n2", { opacity: 1 }, 11.65);
  let n = 2, tc = 12.1, gap = 0.2;
  while (tc < DUR - 0.25 && n < 40) {
    tl.set(`#p-n${n}`, { opacity: 0 }, tc);
    n++;
    tl.set(`#p-n${n}`, { opacity: 1 }, tc);
    M.sonido(tc, "contador", { tono: Math.min(4, n / 8) });
    tc += gap; gap = Math.max(0.03, gap * 0.78);
  }
  tl.to("#p-cl", { rotation: 1080, duration: DUR - 12.1, ease: "power2.in" }, 12.1);
});
