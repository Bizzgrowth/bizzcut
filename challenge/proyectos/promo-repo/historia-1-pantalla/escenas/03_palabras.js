// 03 · Las palabras se vuelven pantallas. T0 = 19,6. W(k) = inicio de la palabra k en la escena.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  fondoV(M);
  subsV(M);
  const L = (p) => ({ x: p.x * 1.25, y: p.y * 1.25 });   // lógico de la .screen → px reales (cámara en reposo)
  const pt = M.medir({ t3: ["#t3-win", 0.5, 0.5], n3: ["#n3-win", 0.5, 0.5], ccin: ["#c3-in", 0.06, 0.25], code: ["#c3-code", 0.5, 0.4],
    nombre: ["#rfL-nombre", 0.35, 0.5], btn: "#rfL-btn", url: ["#n3-addr", 0.32, 0.5], dom: ["#n3-addr", 0.25, 0.5] },
    { mostrar: ["#t3-ccl", "#c3-code"] });
  const T = M.terminal("t3-tm");

  // ---------- A · «Explicaba algo, como lo harías tú en una llamada» ----------
  bocaV(M, "av", 0, DUR);
  ondaV(M, "ondc", 0, 3.6);
  ondaV(M, "ondl", 3.0, DUR);
  for (let s = 20, t = 0.4; t < 3.4; t += 1, s++) tl.set("#tc-tc", { innerHTML: "00:00:" + String(s).padStart(2, "0") }, t);
  for (let t = 0.3, k = 0; t < DUR; t += 0.5, k++) tl.set("#tc-rec i", { opacity: k % 2 ? 1 : 0.25 }, t);
  tl.to("#tc", { scale: 1.03, duration: 2.4, ease: "sine.inOut" }, 0);
  $$(".p3-b").forEach((b, i) => tl.fromTo(b, { opacity: 0, y: 24, scale: 0.7 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }, W(50) - 0.2 + i * 0.08));
  sfx(M, W(50) - 0.15, "llamada");
  // la persona pasa al dock de arriba; su onda sigue saliendo a la derecha
  const tD = W(51) + 0.3;
  tl.to(".p3-b", { opacity: 0, duration: 0.25 }, tD);
  tl.to("#tc", { x: 182 - 486, y: 401 - 640, scale: 0.4, duration: 0.75, ease: "power3.inOut" }, tD);
  tl.to("#tc-glow", { x: 182 - 486, y: 401 - 640, scale: 0.45, opacity: 0.7, duration: 0.75, ease: "power3.inOut" }, tD);
  tl.to("#p3-onda", { opacity: 0, y: -60, duration: 0.35, ease: "power2.in" }, tD);
  tl.fromTo("#p3-ond2", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.45, ease: "power2.out" }, tD + 0.4);
  sfx(M, tD, "mover");

  // ---------- píldora: la frase sale de la onda y vuela a su destino ----------
  const salir = (id, t0, destino, tLlega, s1 = 1) => {
    tl.set(id, { xPercent: -50, yPercent: -50 }, 0);
    tl.fromTo(id, { x: 420, y: 401, opacity: 0, scale: 0.45 }, { x: 560, y: 470, opacity: 1, scale: 0.9, duration: 0.45, ease: "power2.out", immediateRender: false }, t0);
    tl.to(id, { x: destino.x, duration: tLlega - t0 - 0.45, ease: "power2.inOut" }, t0 + 0.45);
    tl.to(id, { y: destino.y, scale: s1, duration: tLlega - t0 - 0.45, ease: "power3.inOut" }, t0 + 0.45);
    sfx(M, t0, "pildora");
  };
  const disolver = (id, t, d = 0.3) => { tl.to(id, { opacity: 0, scale: "+=0.25", filter: "blur(6px)", duration: d, ease: "power2.out" }, t); };
  const FRENTE = { x: 486, y: 860 };
  const ponerFrente = (win, dim, t, desde) => {
    tl.fromTo(win, { opacity: 0, scale: 0.28, y: (desde.y - FRENTE.y) / 1.25 },
      { opacity: 1, scale: 1, y: 0, duration: 0.6, ease: "power3.out", immediateRender: false }, t);
    sfx(M, t, "pantalla");
  };
  const alFondo = (win, dim, t) => { tl.to(win, { y: -96, scale: 0.9, duration: 0.6, ease: "power3.inOut" }, t); tl.to(dim, { opacity: 0.6, duration: 0.6 }, t); };
  const alFrente = (win, dim, t) => { tl.to(win, { y: 0, scale: 1, duration: 0.6, ease: "power3.inOut" }, t); tl.to(dim, { opacity: 0, duration: 0.6 }, t); };
  const zSwap = (arriba, abajo, t) => { tl.set(arriba, { zIndex: 22 }, t); tl.set(abajo, { zIndex: 20 }, t); };

  // ---------- B · «abre la terminal» → la terminal se abre ----------
  salir("#pl0", W(53) - 0.08, FRENTE, W(56) - 0.25);
  disolver("#pl0", W(56) - 0.2);
  zSwap("#t3-win", "#n3-win", 0);
  ponerFrente("#t3-win", "#t3-dim", W(56) - 0.2, FRENTE);
  const a = T.ejecutar("cd reservas-nube", [], W(58) + 0.1, { velocidad: 0.04, resaltar: false, carpeta: "reservas-nube", promptTras: 0.1 });
  const b = T.escribir("claude", a.fin + 0.2, { velocidad: 0.06 });
  // Claude Code toma la terminal
  const tCC = b + 0.2;
  M.on("#t3-ccl", tCC);
  tl.to("#t3-title", { opacity: 0, duration: 0.1 }, tCC); tl.to("#t3-title2", { opacity: 1, duration: 0.1 }, tCC);
  M.parpadeo("#c3-k", tCC, null, 1);

  // ---------- C · «Crea una página de reservas» → Claude Code escribe el código ----------
  const pIn = L(pt.ccin);
  salir("#pl1", W(61) - 0.08, { x: Math.max(330, pIn.x + 300), y: pIn.y }, W(65) + 0.5, 0.82);
  disolver("#pl1", W(65) + 0.5, 0.22);
  const fT = M.type("#c3-pt", W(65) + 0.52, 0.014, { cursor: false });
  const tEnv = fT + 0.18;
  M.enter(tEnv);
  tl.set("#c3-pt", { visibility: "hidden" }, tEnv);
  M.on("#c3-u", tEnv); M.on("#c3-sp", tEnv + 0.05);
  for (let k = 0, t = tEnv + 0.05; t < W(66) - 0.05; t += 0.12, k++) tl.set("#c3-sg", { innerHTML: "·✢✳✶✻✽"[k % 6] }, t);
  M.off("#c3-sp", W(66) - 0.05);
  M.on("#c3-w", W(66) - 0.05);
  M.on("#c3-code", W(66));
  const lineas = $$("#c3-code .cc-cl");
  const tL0 = W(66) + 0.08, gapL = (W(71) + 0.45 - tL0) / lineas.length;
  lineas.forEach((l, i) => tl.set(l, { visibility: "visible" }, tL0 + i * gapL));
  sfx(M, tL0, "codigo", { dur: lineas.length * gapL });
  M.on("#c3-r", tL0 + lineas.length * gapL + 0.08);
  // el código sube mientras se escribe (la ventana es más baja que el archivo)
  tl.to("#c3-cc", { y: -150, duration: lineas.length * gapL, ease: "sine.inOut" }, tL0 + 6 * gapL);

  // ---------- D · «Pruébala con un cliente» → el formulario se llena solo ----------
  salir("#pl2", W(72) - 0.08, FRENTE, W(75) + 0.45);
  disolver("#pl2", W(75) + 0.45);
  const tN = W(75) + 0.45;
  alFondo("#t3-win", "#t3-dim", tN - 0.1);
  zSwap("#n3-win", "#t3-win", tN);
  ponerFrente("#n3-win", "#n3-dim", tN, FRENTE);
  M.curIn("cur", tN + 0.55, { x: 560, y: 930 });
  M.curTo("cur", tN + 0.6, pt.nombre, 0.5);
  const tAF = W(76) + 0.05;
  M.clic("cur", tAF);
  // autocompletar: los campos se llenan uno tras otro, con el fondo azul de autofill
  ["nombre", "servicio", "fecha"].forEach((k, i) => {
    const t = tAF + 0.22 + i * 0.2;
    tl.set(`#rfL-${k} .wf-ph`, { display: "none" }, t);
    tl.set(`#rfL-${k} .c`, { display: "inline" }, t);
    tl.set(`#rfL-${k}`, { attr: { class: "wf-in af" } }, t);
    tl.fromTo(`#rfL-${k}`, { boxShadow: "inset 0 0 0 1px #8ab4f8, 0 0 0 4px rgba(138,180,248,.45)" },
      { boxShadow: "inset 0 0 0 1px #d6d3df, 0 0 0 0px rgba(138,180,248,0)", duration: 0.5, immediateRender: false }, t);
    sfx(M, t, "autofill", { i });
  });
  const tBtn = tAF + 0.95;
  M.curTo("cur", tAF + 0.7, pt.btn, 0.4);
  M.mano("cur", tAF + 1.05);
  M.clic("cur", Math.max(tBtn + 0.15, W(80)));
  const tOk = M.enviar("rfL", Math.max(tBtn + 0.15, W(80)), { espera: 0.35 });
  M.mano("cur", tOk + 0.1, false);
  M.fout("cur", tOk + 0.3, 0.2);
  tl.set("#cur", { display: "none" }, tOk + 0.55);
  M.exito(tOk);

  // ---------- E · «Publícalo» → Claude Code lo publica ----------
  const tP = W(82) - 0.08;
  alFondo("#n3-win", "#n3-dim", tP + 0.15);
  zSwap("#t3-win", "#n3-win", tP + 0.45);
  alFrente("#t3-win", "#t3-dim", tP + 0.15);
  salir("#pl3", tP, { x: Math.max(330, pIn.x + 160), y: pIn.y - 150 * 1.25 }, tP + 1.0, 0.82);
  disolver("#pl3", tP + 1.0, 0.2);
  tl.set("#c3-pt", { innerHTML: "publícalo", visibility: "visible" }, tP + 1.02);
  M.enter(tP + 1.2);
  tl.set("#c3-pt", { visibility: "hidden" }, tP + 1.2);
  M.on("#c3-dep", tP + 1.3);
  M.on("#c3-dep-r", tP + 1.62);
  sfx(M, tP + 1.62, "listo");
  tl.to("#c3-cc", { y: -210, duration: 0.4, ease: "power2.out" }, tP + 1.25);

  // ---------- F · «Y el navegador la puso en línea, con su propia dirección» ----------
  const tB = W(83) - 0.15;
  alFondo("#t3-win", "#t3-dim", tB);
  zSwap("#n3-win", "#t3-win", tB + 0.3);
  alFrente("#n3-win", "#n3-dim", tB);
  M.curIn("cur2", tB + 0.35, { x: 600, y: 760 });
  M.curTo("cur2", tB + 0.38, pt.url, 0.35);
  M.clic("cur2", tB + 0.78);
  const nv = M.navegar("n3", tB + 0.78, "reservas-nube.app", { sale: "#pgL", entra: "#pgP", velocidad: 0.022, espera: 0.12, pausa: 0.12, carga: 0.45, cambio: 0.6 });
  M.fout("cur2", nv.cambio, 0.2);
  tl.fromTo("#rnP-live", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2.2)", immediateRender: false }, Math.max(nv.cambio + 0.05, W(89)));
  sfx(M, Math.max(nv.cambio + 0.05, W(89)), "en_linea");
  // «con su propia dirección»: zoom a la barra
  camV(M, W(90) - 0.2, 1.15, { x: pt.n3.x, y: pt.dom.y }, 0.9, 480, 486);
  tl.fromTo("#n3-addr", { boxShadow: "0 0 0 0px rgba(108,92,255,0)" }, { boxShadow: "0 0 0 4px rgba(108,92,255,.55)", duration: 0.35, ease: "power2.out" }, W(93) - 0.1);
});
