Escena((M) => {
  H_.setCam(M, "pw", { s: 1.0 });
  H_.cam(M, "pw", 0, DUR, { s: 1.04, y: 20 }, "sine.inOut");
  H_.respira(M, "pb", DUR); H_.parpadeos(M, "pb", 0.9, DUR, [B.sale_f + 0.1]);
  H_.hojas(M, "#pw-planta .hoja", DUR); H_.hojas(M, "#pw-pp .band", DUR);
  // habla de verdad: boca abierta en cada palabra, cerrada en las pausas
  H_.hablaPal(M, "pb", PALS, 0, DUR, "sonrisa");
  // la mano: entra desde abajo y señala cada «aquí» (gira desde el codo, fuera de cuadro)
  const O = "330 560";
  M.tl.set("#pb-brazoT", { x: 0, y: 330 }, 0);
  M.tl.set("#pb-brazo", { rotation: 0 }, 0);
  const pose = (t, x, y, r, d = 0.42) => {
    M.tl.to("#pb-brazoT", { x, y, duration: d, ease: "power3.out" }, t);
    M.tl.to("#pb-brazo", { rotation: r, duration: d, ease: "power3.out" }, t);
  };
  const toque = (t, y) => M.tl.to("#pb-brazoT", { y: y + 12, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut" }, t);
  pose(Math.max(0.02, B.aqui1 - 0.3), -60, 30, -26, 0.45);   // «aquí… lo que entra»: a un lado
  toque(B.entra - 0.05, 20);
  pose(B.aqui2 - 0.15, 20, 0, 18);          // «aquí, lo que sale»: al otro
  toque(B.sale - 0.05, 0);
  pose(B.y3 - 0.1, -10, 110, -4, 0.45);     // «y aquí abajo»: más abajo
  toque(B.abajo, 110);
  pose(B.queda_f + 0.1, 0, 330, 0, 0.5);    // baja la mano
  // la cabeza acompaña cada gesto
  H_.cabeza(M, "pb", Math.max(0.02, B.aqui1 - 0.1), { r: -5, x: -4 }, 0.45);
  M.tl.to("#pb-ojos", { x: -5, duration: 0.2 }, B.aqui1);
  H_.cabeza(M, "pb", B.aqui2 - 0.1, { r: 4, x: 4 }, 0.45);
  M.tl.to("#pb-ojos", { x: 5, duration: 0.2 }, B.aqui2);
  H_.cabeza(M, "pb", B.y3, { r: 0, y: 6 }, 0.45);
  M.tl.to("#pb-ojos", { x: 0, y: 5, duration: 0.2 }, B.y3 + 0.1);
  M.tl.to("#pb-ojos", { x: 0, y: 0, duration: 0.2 }, B.queda - 0.1);
  H_.cabeza(M, "pb", B.queda - 0.1, { r: 0, y: 0 }, 0.4);
  H_.cejas(M, "pb", B.queda, { y: -6 });
  // grabador
  for (let s = 0; s <= 7; s++) { const t = s - (B.seg0 % 1); if (t >= 0 && t < DUR) M.tl.set("#uc5-t", { innerHTML: `00:0${Math.floor(B.seg0) + s}` }, t); }
  M.tl.set("#uc5-t", { innerHTML: `00:0${Math.floor(B.seg0)}` }, 0);
  for (let t = 0, on = 1; t < DUR; t += 0.5, on = 1 - on) M.tl.set("#uc5-dot", { opacity: on ? 1 : 0.3 }, t);
  M.tl.set("#uc5-btn", { borderRadius: "16px", scale: 0.48 }, 0);
});
