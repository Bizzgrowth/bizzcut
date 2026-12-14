// 02 · La persona. T0 = 13,4.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  fondoV(M);
  subsV(M);
  // estado inicial = último fotograma de la escena 1 (capas explotadas)
  ["w1", "w2", "w3"].forEach((w) => { const [x, y, s] = WIRE_FIN[w]; tl.set(`#${w}`, { opacity: 1, x, y, scale: s, ...WIRE_ROT }, 0); });
  // «Debajo de todo esto»: las capas se levantan y se van, una a una
  ["w3", "w2", "w1"].forEach((w, i) => {
    const t = W(30) + 0.05 + i * 0.16;
    tl.to(`#${w}`, { y: `-=${620 + i * 90}`, rotationX: 38, opacity: 0, duration: 0.85, ease: "power3.in" }, t);
  });
  sfx(M, W(30), "levantar");
  // debajo: la persona (aparece desde la profundidad, con luz)
  const tP = W(33) - 0.1;
  tl.fromTo("#tc-glow", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 1.4, ease: "power2.out" }, tP - 0.3);
  tl.fromTo("#tc", { opacity: 0, scale: 0.86, y: 40, filter: "blur(10px)" },
    { opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 1.0, ease: "power3.out" }, tP);
  sfx(M, tP, "aparece");
  // «persona»: pequeño asentimiento
  tl.to("#av", { y: -8, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, W(37));
  bocaV(M, "av", tP, DUR);
  // «Una cámara»: el visor se dibuja y empieza a grabar
  const tC = W(38) - 0.05;
  $$("#tc-esq .tc-e").forEach((e, i) => {
    const dx = i % 2 ? 40 : -40, dy = i < 2 ? -40 : 40;
    tl.fromTo(e, { opacity: 0, x: dx, y: dy }, { opacity: 1, x: 0, y: 0, duration: 0.45, ease: "power3.out", immediateRender: false }, tC + i * 0.04);
  });
  sfx(M, W(39), "obturador");
  tl.fromTo("#tc-rec", { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, W(39));
  tl.fromTo("#tc-tc", { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, W(39));
  for (let t = W(39) + 0.5, k = 0; t < DUR; t += 0.5, k++) tl.set("#tc-rec i", { opacity: k % 2 ? 1 : 0.25 }, t);
  for (let s = 14, t = W(39); t < DUR; t += 1, s++) tl.set("#tc-tc", { innerHTML: "00:00:" + String(s % 60).padStart(2, "0") }, t);
  // «Y su voz»: la onda real nace de la persona
  const tV = W(40) - 0.15;
  tl.fromTo("#p2-onda", { opacity: 0, scaleX: 0.3 }, { opacity: 1, scaleX: 1, duration: 0.6, ease: "power3.out" }, tV);
  ondaV(M, "ond", 0, DUR);
  sfx(M, tV, "voz");
});
