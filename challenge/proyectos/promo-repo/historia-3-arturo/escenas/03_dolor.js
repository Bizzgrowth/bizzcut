Escena((M) => {
  const C = "#p3-in";
  const P = { btn: H_.LP("#bg3-btn", C, 0.5, 0.55), rec: H_.LP("#r3", C, 0.5, 0.5), ok: H_.LP("#dl3-ok", C, 0.5, 0.5),
              b3: H_.pCelda("h3", "B3", C), c5: H_.pCelda("h3", "C5", C), a6: H_.pCelda("h3", "A6", C), d2: H_.pCelda("h3", "D2", C), b6: H_.pCelda("h3", "B6", C) };
  // ---------- empieza donde terminó el gancho: pantalla entera, cursor junto a «Grabar» ----------
  M.curIn("p3-cur", 0, { x: P.btn.x - 46, y: P.btn.y + 12 });
  const kf = (n, a, s = 0.045) => { const o = []; for (let k = 0; k < n; k++) o.push({ x: a * Math.sin(k * 2.7) + a * 0.5 * Math.sin(k * 5.3), y: a * 0.85 * Math.cos(k * 3.1), duration: s, ease: "sine.inOut" }); o.push({ x: 0, y: 0, duration: s }); return o; };
  M.tl.to("#p3-curw", { keyframes: kf(14, 2.6) }, 0);
  // «aprieta grabar…»: llega, clic, la barra se va y empieza a grabar
  M.curTo("p3-cur", B.aprieta, { x: P.btn.x - 8, y: P.btn.y - 2 }, 0.38);
  M.clic("p3-cur", B.grabar);
  M.tl.to("#bg3", { opacity: 0, y: 10, duration: 0.2, ease: "power2.in" }, B.grabar + 0.06);
  M.tl.fromTo("#r3", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, B.grabar + 0.1);
  // el cronómetro de la grabación (barra de menús): corre de 00:00 a 01:16 hasta «video» (pasa el tiempo)
  const fmt = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
  for (let k = 0; k <= 38; k++) M.tl.set("#r3-t", { innerHTML: fmt(Math.round(76 * k / 38)) }, B.grabar + 0.1 + (B.video - 0.12 - B.grabar) * k / 38);
  // «le tiembla el pulso»: el cursor tiembla y la selección salta de celda en celda (ninguna era)
  M.curTo("p3-cur", B.grabar + 0.5, P.b3, 0.6);
  M.tl.to("#p3-curw", { keyframes: kf(34, 7, 0.04) }, B.tiembla - 0.2);
  [["B3", P.b3], ["C5", P.c5], ["A6", P.a6], ["D2", P.d2], ["B6", P.b6]].forEach(([c, p], k) => {
    const t = B.tiembla + 0.08 + k * 0.22;
    M.curTo("p3-cur", t - 0.12, p, 0.12);
    M.clic("p3-cur", t);
    H_.sel(M, "h3", c, t);
  });
  // «se le cuela una ventana que no era»
  M.tl.fromTo("#ch3", { opacity: 0, y: 30, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(1.7)" }, B.ventana - 0.05);
  M.tl.fromTo("#ch3 .ch-b", { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.2, stagger: 0.2, ease: "power3.out", immediateRender: false }, B.ventana + 0.15);
  M.tl.set("#ch3 .ch-b", { opacity: 0 }, 0);
  // «el video dura cuarenta minutos»: SIN zoom (la pantalla queda entera); el cronómetro crece como píldora propia
  M.tl.to("#ch3", { opacity: 0, scale: 0.96, duration: 0.2, ease: "power2.in" }, B.video - 0.2);
  M.tl.fromTo("#pil", { opacity: 0, scale: 0.35, y: -380 }, { opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(1.5)" }, B.video - 0.12);
  B.race.forEach(([t, s]) => { M.tl.set("#pil-t", { innerHTML: fmt(s) }, t); M.tl.set("#r3-t", { innerHTML: fmt(s) }, t); });
  M.tl.fromTo("#pil", { scale: 1 }, { scale: 1.08, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.cuarenta);
  M.tl.fromTo("#pil", { scale: 1 }, { scale: 1.1, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.minutos);
  M.tl.to("#pil", { opacity: 0, scale: 0.6, y: -380, duration: 0.3, ease: "power2.in" }, B.arturo - 0.6);
  // «Arturo lo borra»
  M.tl.fromTo("#dl3", { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, B.arturo - 0.25);
  M.curTo("p3-cur", B.arturo - 0.2, P.ok, 0.55);
  M.clic("p3-cur", B.borra);
  M.tl.set("#dl3-ok", { filter: "brightness(.85)" }, B.borra);
  M.tl.to("#dl3", { opacity: 0, scale: 0.97, duration: 0.18, ease: "power2.in" }, B.borra + 0.12);
  M.tl.to("#r3", { opacity: 0, duration: 0.15 }, B.borra + 0.12);
  M.tl.set("#h3-sel", { opacity: 0 }, B.borra + 0.12);
  // ---------- «Otra vez.»: la sala, suspira ----------
  H_.corte(M, "#v-ins", "#v-sala", B.corte);
  H_.setCam(M, "c", { s: 1.0 });
  H_.cam(M, "c", B.corte, DUR - B.corte, { s: 1.05, y: 36 }, "sine.out");
  H_.respira(M, "ca", DUR, 1.4);
  H_.vapor(M, "#c-taza-vap", DUR); H_.hojas(M, "#c-planta .hoja", DUR); H_.hojas(M, "#c-pp .band", DUR);
  M.tl.set("#ca-glow", { opacity: 0.75 }, 0);
  H_.cejas(M, "ca", 0, { y: 4, rL: -14, rR: 14 }, 0.01);
  H_.parpados(M, "ca", 0.45, B.corte + 0.05, 0.2);
  H_.cabeza(M, "ca", B.otra, { r: -4, y: 12 }, 0.6, "power2.inOut");
  H_.parpados(M, "ca", 1.0, B.vez - 0.05, 0.25);
  H_.boca(M, "ca", "o", B.vez);
  M.tl.to("#ca-sudor", { y: 18, duration: 1.0, ease: "power1.in" }, B.corte);
});
