Escena((M) => {
  // ---------- la mesa de noche, desde arriba: el celular vibra ----------
  M.tl.fromTo("#ms", { scale: 1.0 }, { scale: 1.05, transformOrigin: "540px 960px", duration: B.c1, ease: "sine.inOut" }, 0);
  const vib = (t, n) => { const k = []; for (let i = 0; i < n; i++) k.push({ x: (i % 2 ? -4 : 4), rotation: (i % 2 ? -0.8 : 0.8), duration: 0.035, ease: "sine.inOut" }); k.push({ x: 0, rotation: 0, duration: 0.04 }); M.tl.to("#ms-cel", { keyframes: k }, t); };
  vib(B.suena, 12); vib(B.suena + 0.6, 12); vib(B.suena + 1.2, 6);
  document.querySelectorAll("#ms .onda").forEach((o, k) => M.tl.fromTo(o, { opacity: 0.4, scale: 1 }, { opacity: 0, scale: 1.18, transformOrigin: "540px 960px", duration: 0.9, ease: "power2.out", immediateRender: false }, B.suena + k * 0.3));
  M.tl.fromTo("#ll-si", { scale: 1 }, { scale: 1.1, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, B.suena);
  // ---------- videollamada: «¡Abuelo, saliste en mi feed!» ----------
  H_.corte(M, "#v-mesa", "#v-vid", B.c1);
  H_.setCam(M, "vl", { s: 1.03 });
  H_.cam(M, "vl", B.c1, B.c2 - B.c1, { s: 1.0 }, "sine.out");
  H_.respira(M, "so", DUR, 1.3); H_.parpadeos(M, "so", B.c1 + 0.5, B.c2);
  H_.habla(M, "so", B.abuelo, B.feed + 0.4, "risa");
  H_.cejas(M, "so", 0, { y: -3, rL: -7, rR: 7 }, 0.01);
  H_.cejas(M, "so", B.abuelo, { y: -9, rL: -9, rR: 9 });
  M.tl.fromTo("#vl-cel, #ms8-d, #ms8-f", { y: 60, rotation: 0 }, { y: 0, duration: 0.45, ease: "back.out(1.5)", immediateRender: false }, B.saliste - 0.1);
  M.tl.set("#vl-cel, #ms8-d, #ms8-f", { y: 60 }, 0);
  M.tl.fromTo("#tm8 .tm-v", { scale: 1 }, { scale: 1.2, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.feed);
  M.tl.fromTo(".fd-co", { scale: 1 }, { scale: 1.3, duration: 0.16, yoyo: true, repeat: 1, ease: "back.out(2)", immediateRender: false }, B.feed + 0.1);
  H_.respira(M, "tm8-a", DUR); H_.respira(M, "pp8", DUR); H_.parpadeos(M, "pp8", B.c1 + 0.8, B.c2);
  H_.boca(M, "pp8", "o", B.feed);
  H_.cejas(M, "pp8", B.feed, { y: -6 });
  for (let s = 0; s <= 3; s++) M.tl.set("#vc-t", { innerHTML: `00:0${s}` }, B.c1 + s);
  // ---------- la sala, de noche: Arturo sonríe ----------
  H_.corte(M, "#v-vid", "#v-sala", B.c2);
  H_.setCam(M, "n", { s: 1.0 });
  H_.cam(M, "n", B.c2, DUR - B.c2, { s: 1.05, y: 34 }, "sine.inOut");
  M.tl.set("#n-lap-tapa", { scaleY: 0.17 }, 0);
  M.tl.set("#n-lap-tapa path:first-child", { fill: "#9ea5b0" }, 0);
  M.tl.set("#n-lap-luz", { opacity: 0 }, 0);
  H_.respira(M, "na", DUR); H_.vapor(M, "#n-taza-vap", DUR); H_.hojas(M, "#n-planta .hoja", DUR); H_.hojas(M, "#n-pp .band", DUR);
  M.tl.set("#na-ojos", { x: 6, y: 8 }, 0);
  H_.cabeza(M, "na", 0, { r: 4, y: 6 }, 0.01);
  M.tl.to("#na-ojos", { x: 0, y: 0, duration: 0.25 }, B.sonrie - 0.1);
  H_.cabeza(M, "na", B.sonrie - 0.1, { r: -2, y: 0 }, 0.5);
  H_.parpados(M, "na", 0.4, B.sonrie, 0.3);
  H_.cejas(M, "na", B.sonrie, { y: -6 });
  H_.parpadea(M, "na", B.nunca + 0.4);
  H_.asiente(M, "na", B.boton, 1, 5);
});
