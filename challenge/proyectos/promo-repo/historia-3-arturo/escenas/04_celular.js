Escena((M) => {
  // ---------- la sala: se rinde y cierra la laptop ----------
  H_.setCam(M, "d", { s: 1.0 });
  H_.cam(M, "d", 0, B.c1, { s: 1.04, y: 30 }, "sine.inOut");
  H_.respira(M, "da", DUR); H_.parpadeos(M, "da", 0.5, B.c1);
  H_.vapor(M, "#d-taza-vap", DUR); H_.hojas(M, "#d-planta .hoja", DUR); H_.hojas(M, "#d-pp .band", DUR); H_.nubes(M, "#d .nube", DUR);
  M.tl.set("#da-glow", { opacity: 0.75 }, 0);
  H_.cejas(M, "da", 0, { y: 3, rL: -10, rR: 10 }, 0.01);
  // «se rinde»: baja la tapa (gira desde la bisagra hacia él), la luz de la pantalla se apaga
  M.tl.to("#d-lap-tapa", { scaleY: 0.17, duration: 0.55, ease: "power2.inOut" }, B.rinde - 0.05);
  M.tl.to("#d-lap-tapa path:first-child", { fill: "#9ea5b0", duration: 0.55 }, B.rinde - 0.05);
  M.tl.to(["#da-glow", "#d-lap-luz"], { opacity: 0, duration: 0.4 }, B.rinde + 0.1);
  H_.parpados(M, "da", 1, B.rinde + 0.05, 0.2);
  H_.parpados(M, "da", 0, B.pantalla + 0.1, 0.2);
  H_.boca(M, "da", "neutra", B.rinde + 0.1);
  // y se le ocurre algo: cejas arriba, media sonrisa
  H_.cejas(M, "da", B.pantalla + 0.25, { y: -7 });
  H_.boca(M, "da", "sonrisa", B.pantalla + 0.35);
  H_.cabeza(M, "da", B.pantalla + 0.2, { r: 3, y: -4 }, 0.4, "back.out(1.6)");
  // ---------- primer plano: apoya el celular en el frutero (mano y celular bajan juntos) ----------
  H_.corte(M, "#v-sala", "#v-cerca", B.c1);
  M.tl.fromTo("#cc", { scale: 1.0 }, { scale: 1.04, transformOrigin: "540px 1200px", duration: B.c2 - B.c1, ease: "sine.inOut" }, B.c1);
  const tA = B.frutero - 0.05;   // apoya en «frutero»
  M.tl.fromTo(["#cc-celg", "#cc-mano"], { y: -760, rotation: 0 }, { y: 0, duration: tA - B.c1, ease: "power3.out", immediateRender: true }, B.c1);
  M.tl.set("#cc-cel ellipse", { opacity: 0 }, 0);
  M.tl.to("#cc-cel ellipse", { opacity: 0.38, duration: 0.15 }, tA - 0.12);
  M.tl.fromTo("#cc-celg", { y: 0 }, { y: -4, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.out", immediateRender: false }, tA);
  M.tl.to("#cc-mano", { y: -900, duration: 0.6, ease: "power2.in" }, tA + 0.25);   // la mano se va; el celular se queda
  M.tl.set("#cb-ojos", { y: 6 }, 0);
  // ---------- lo que ve el celular: Arturo mira a la cámara y explica ----------
  H_.corte(M, "#v-cerca", "#v-pov", B.c2);
  H_.setCam(M, "pv", { s: 1.03, y: 10 });
  H_.cam(M, "pv", B.c2, DUR - B.c2, { s: 1.0 }, "sine.out");
  H_.respira(M, "pa", DUR); H_.parpadeos(M, "pa", B.c2 + 0.6, DUR);
  H_.hojas(M, "#pv-planta .hoja", DUR); H_.hojas(M, "#pv-pp .band", DUR);
  M.tl.set("#pa-ojos", { x: -6, y: 4 }, 0);
  M.tl.to("#pa-ojos", { x: 0, y: 0, duration: 0.2, ease: "power2.out" }, B.mira + 0.05);   // ahora mira a la cámara
  H_.cejas(M, "pa", B.camara, { y: -6 });
  H_.boca(M, "pa", "feliz", B.camara);
  H_.cabeza(M, "pa", B.explica - 0.1, { r: -3 }, 0.5);
  H_.habla(M, "pa", B.explica, B.fin, "sonrisa");
  H_.cabeza(M, "pa", B.persona - 0.2, { r: 2, y: 2 }, 0.5);
  // el grabador del celular corre desde 00:00
  for (let s = 0; s <= 4; s++) M.tl.set("#uc4-t", { innerHTML: `00:0${s}` }, B.c2 + s);
  for (let t = B.c2, on = 1; t < DUR; t += 0.5, on = 1 - on) M.tl.set("#uc4-dot", { opacity: on ? 1 : 0.3 }, t);
  M.tl.set("#uc4-btn", { borderRadius: "50%", scale: 1 }, 0);
  M.tl.to("#uc4-btn", { borderRadius: "16px", scale: 0.48, duration: 0.2, ease: "power2.out" }, B.c2 - 0.05);
});
