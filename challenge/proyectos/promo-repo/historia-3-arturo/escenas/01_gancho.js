Escena((M) => {
  // ---------- la sala: todo junto, empuje suave hacia su cara (escala máx. 1.05) ----------
  H_.setCam(M, "a", { s: 1.0, y: 0 });
  H_.cam(M, "a", 0, B.corte, { s: 1.05, y: 34 }, "sine.inOut");
  H_.respira(M, "aa", DUR);
  H_.parpadeos(M, "aa", 0.7, B.corte, [B.miedo + 0.35]);
  H_.vapor(M, "#a-taza-vap", DUR);
  H_.hojas(M, "#a-planta .hoja", DUR);
  H_.hojas(M, "#a-pp .band", DUR);
  H_.nubes(M, "#a .nube", DUR);
  M.tl.set("#aa-glow", { opacity: 0.75 }, 0);
  // «sesenta y tres años»: orgulloso, sonrisa amplia
  H_.boca(M, "aa", "feliz", 0.15);
  H_.cejas(M, "aa", 0.15, { y: -4 });
  // «miedo»: cejas de preocupación, boca torcida
  H_.cejas(M, "aa", B.miedo - 0.08, { y: 3, rL: -12, rR: 12 });
  H_.boca(M, "aa", "preocupada", B.miedo);
  H_.cabeza(M, "aa", B.miedo - 0.05, { r: -3, y: 5 }, 0.4);
  // «una sola cosa»: mira hacia la pantalla, aparece la gota de sudor, aprieta los dientes
  M.tl.to("#aa-ojos", { y: 5, duration: 0.25, ease: "power2.out" }, B.sola - 0.1);
  M.tl.fromTo("#aa-sudor", { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, B.sola);
  M.tl.to("#aa-sudor", { y: 16, duration: 1.2, ease: "power1.in" }, B.sola + 0.3);
  H_.boca(M, "aa", "dientes", B.cosa);

  // ---------- CORTE al inserto: la pantalla real con la barra de grabación ----------
  H_.corte(M, "#v-sala", "#v-ins", B.corte);
  const C = "#p1-in";
  const P = { btn: H_.LP("#bg1-btn", C, 0.5, 0.55), cel: H_.LP("#h1-A4", C, 0.6, 0.5) };
  M.tl.set("#p1-cam", { scale: 1, x: 0, y: 0 }, 0);
  // sin zoom: la pantalla queda entera (nada de texto partido en los bordes); el foco lo da el botón que late
  M.curIn("p1-cur", B.corte, { x: P.cel.x, y: P.cel.y });
  M.curTo("p1-cur", B.corte + 0.2, { x: P.btn.x - 60, y: P.btn.y - 26 }, 0.75);
  M.curTo("p1-cur", B.grabar + 0.1, { x: P.btn.x - 10, y: P.btn.y - 4 }, 0.55);
  M.curTo("p1-cur", B.pantalla + 0.3, { x: P.btn.x - 46, y: P.btn.y + 12 }, 0.6);   // no se atreve: se aleja
  // el pulso le tiembla (envoltorio del cursor)
  const kf = [];
  for (let k = 0; k < 40; k++) kf.push({ x: 2.6 * Math.sin(k * 2.7) + 1.4 * Math.sin(k * 5.3), y: 2.2 * Math.cos(k * 3.1), duration: 0.045, ease: "sine.inOut" });
  M.tl.to("#p1-curw", { keyframes: kf }, B.corte + 0.2);
  // el botón «Grabar» late en rojo: lo que le da miedo
  M.tl.fromTo("#bg1-btn i", { boxShadow: "0 0 0 0 rgba(255,59,48,.0)" }, { boxShadow: "0 0 0 5px rgba(255,59,48,.35)", duration: 0.45, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, B.grabar - 0.1);
  M.tl.fromTo("#bg1-btn", { scale: 1 }, { scale: 1.12, transformOrigin: "50% 50%", duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, B.boton);
});
