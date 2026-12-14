// HOOK Día 2 — sigue la narración de Dayanne:
//  0–5    "Tu IA es brillante. Te escribe un correo perfecto, te arma un plan, te resume un documento en segundos."
//  5–10.5 "Pero hazle una prueba: pregúntale qué tienes mañana en tu calendario."
// 10.5–15 "No tiene idea. No ve tu correo, no ve tu agenda, no ve tus archivos. Es un genio encerrado en un cuarto sin ventanas."
// 15–21   "Hoy le abrimos las puertas. Hoy tu IA se conecta con tu mundo."  (calma desde 18.6)
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const APPS = ["gmail", "gcal", "gdrive", "notion", "slack"];

  // placeholder de la conversación ya empezada (claude.ai lo cambia tras el primer mensaje)
  const ph2 = document.createElement("span");
  ph2.className = "cw-ph"; ph2.id = "cc-ph2"; ph2.textContent = "Reply to Claude…";
  document.querySelector("#cc-ph").after(ph2);

  // ---------- medir (antes de animar) ----------
  const g = M.medir({
    ck1: "#ck1", ck2: "#ck2",
    c0: "#card0", c1: "#card1", c2: "#card2",
    ...Object.fromEntries(APPS.map((k) => [k, `#tl-${k}`])),
  });
  const s = M.medir({
    input: ["#cc-comp", 0.3, 0.3], comp: ["#cc-comp", 0.5, 0], greetB: ["#greet", 0.5, 1],
    msgs: ["#cc-msgs", 0.5, 0], main: [".cw-main", 0.5, 0.5],
  });
  const dyComp = s.greetB.y + 34 - s.comp.y;          // composer centrado bajo el saludo (chat nuevo de claude.ai)
  const pIn = { x: s.input.x, y: s.input.y + dyComp };

  // ---------- estado inicial ----------
  M.ocultar(["#cc-ph2", "#b2", "#b3", "#sp1", "#card0", "#card1", "#card2", "#cur", "#cc-car", "#qm", "#kw",
    "#m-send", ...[0, 1, 2, 3, 4].map((k) => `#m-b${k}`), ...[0, 1, 2].map((k) => `#r-p${k}`),
    ...APPS.map((k) => `#ap-${k}`), ".hk-w", "#floor"], 0);
  tl.set("#cc-comp", { y: dyComp }, 0);
  tl.set(APPS.map((k) => `#tl-${k}`), { filter: "grayscale(1)", opacity: 0.4 }, 0);

  // ================= BEAT 1 · Clawd brillante (0–5) =================
  M.aterriza("#cw1", "#ck1", 0.05, -620);
  M.fin("#sp1", 0.7, 0.2);
  M.spin("sp1", 0.7, 4.4);
  M.walk("ck1", 0.9, 4.2);
  M.blink("ck1", 2.5);
  const nace = (i, t) => {   // cada tarjeta sale disparada desde Clawd
    const c = g[`c${i}`];
    tl.fromTo(`#card${i}`, { opacity: 0, scale: 0.2, x: g.ck1.x - c.x, y: g.ck1.y - c.y, rotation: -8 },
      { opacity: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: 0.5, ease: "back.out(1.4)" }, t);
    tl.to("#ck1", { scaleY: 0.86, scaleX: 1.06, transformOrigin: "50% 100%", duration: 0.08, yoyo: true, repeat: 1 }, t - 0.05);
    M.sonido(t, "whip");
  };
  // correo
  nace(0, 1.0);
  [0, 1, 2, 3, 4].forEach((k) => tl.fromTo(`#m-b${k}`, { opacity: 1, scaleX: 0, transformOrigin: "0 50%" },
    { scaleX: 1, duration: 0.14, ease: "none" }, 1.45 + k * 0.13));
  M.pop("#m-send", 2.15, 0.25);
  // plan
  nace(1, 2.0);
  [0, 1, 2, 3].forEach((k) => {
    const t = 2.5 + k * 0.17;
    tl.to(`#p-c${k}`, { backgroundColor: "#3f8f6b", borderColor: "#3f8f6b", duration: 0.08 }, t);
    tl.to(`#p-c${k} svg`, { opacity: 1, duration: 0.08 }, t);
  });
  // resumen: las páginas se comprimen en tres puntos
  nace(2, 3.0);
  tl.to("#r-pages", { scaleY: 0, opacity: 0, duration: 0.3, ease: "power2.in" }, 3.55);
  [0, 1, 2].forEach((k) => tl.fromTo(`#r-p${k}`, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.2, ease: M.E }, 3.8 + k * 0.13));
  M.fout("#sp1", 4.4, 0.15);
  M.salta("#cw1", 4.35, -60);

  // ================= BEAT 2 · la prueba en claude.ai (5–10.5) =================
  M.fout("#b1", 4.85, 0.3);
  M.cambiarApp(5.0, {}, { app: "#b2" }, 0.35);
  M.curIn("cur", 5.35, { x: 1150, y: 690 });
  M.cam("cam", 5.4, 1.55, { x: s.main.x, y: pIn.y - 30 }, 0.9);
  M.curTo("cur", 5.55, pIn, 0.75);
  M.clic("cur", 6.4);
  tl.set("#cc-car", { opacity: 1 }, 6.45);
  tl.set("#cc-ph", { opacity: 0 }, 6.55);
  const fq = M.type("#cc-tw", 6.55, 0.034);
  M.fout("#cur", fq + 0.05, 0.2);
  const tEnv = fq + 0.3;                                  // ≈ 8.1
  M.enter(tEnv);
  tl.to("#cc-send", { scale: 0.88, duration: 0.07, yoyo: true, repeat: 1 }, tEnv);
  tl.set(["#cc-tw", "#cc-car"], { opacity: 0 }, tEnv + 0.05);
  tl.set("#cc-ph2", { opacity: 1 }, tEnv + 0.05);
  M.fout("#greet", tEnv, 0.2);
  tl.to("#cc-comp", { y: 0, duration: 0.45, ease: "power2.inOut" }, tEnv);
  M.on("#u1", tEnv + 0.1, "flex");
  tl.fromTo("#u1", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.25, ease: M.E }, tEnv + 0.1);
  M.cam("cam", tEnv, 1.75, { x: s.msgs.x, y: s.msgs.y + 120 }, 0.65);
  M.on("#think", tEnv + 0.4);
  tl.fromTo("#think-b", { rotation: 0 }, { rotation: 360, duration: 0.7, ease: "none" }, tEnv + 0.4);
  M.off("#think", tEnv + 1.05);
  M.respuesta("#a1", tEnv + 1.05);
  document.querySelectorAll("#a1 .c").forEach((c, i) => tl.set(c, { display: "inline" }, tEnv + 1.05 + i * 0.006));
  M.error(tEnv + 1.15);

  // ================= BEAT 3 · encerrado en un cuarto sin ventanas (10.5–15) =================
  M.fout("#b2", 10.45, 0.35);
  M.fin("#b3", 10.45, 0.01);
  M.aterriza("#cw2", "#ck2", 10.55, -640);
  M.fin("#floor", 11.0, 0.3);
  const muros = ["t1", "t2", "r1", "r2", "b2", "b1", "l2", "l1"];
  muros.forEach((w, i) => tl.fromTo(`#w-${w}`, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2)" }, 11.05 + i * 0.05));
  M.sonido(11.1, "pop");
  tl.fromTo("#qm", { opacity: 0, scale: 0.3, y: 10 }, { opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(3)" }, 11.35);
  // "no ve tu correo, no ve tu agenda, no ve tus archivos…": las apps aparecen afuera, apagadas
  [11.7, 12.2, 12.7, 13.1, 13.4].forEach((t, i) => tl.fromTo(`#ap-${APPS[i]}`, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: M.E }, t));
  // Clawd mira hacia afuera sin ver nada
  tl.to("#ck2-e", { x: -0.6, duration: 0.15 }, 11.8);
  tl.to("#ck2-e", { x: 0.6, duration: 0.2 }, 12.6);
  tl.to("#ck2-e", { x: 0, y: -0.4, duration: 0.15 }, 13.2);
  tl.to("#ck2-e", { y: 0, duration: 0.15 }, 14.0);
  M.blink("ck2", 14.3);
  M.fout("#qm", 14.4, 0.25);
  tl.to("#floor", { backgroundColor: "#e2d9c7", duration: 0.6 }, 13.8);

  // ================= BEAT 4 · le abrimos las puertas (15–21) =================
  const sal = 70;
  const mover = { t1: { x: -sal }, t2: { x: sal }, b1: { x: -sal }, b2: { x: sal }, l1: { y: -sal }, l2: { y: sal }, r1: { y: -sal }, r2: { y: sal } };
  Object.entries(mover).forEach(([w, v]) => tl.to(`#w-${w}`, { ...v, duration: 0.6, ease: "power2.inOut" }, 15.0));
  M.sonido(15.0, "whoosh");
  tl.to([".hk-w", "#floor"], { opacity: 0, duration: 0.4 }, 15.45);
  const c0 = g.ck2;
  APPS.forEach((k, i) => {
    const p = g[k], L = Math.hypot(p.x - c0.x, p.y - c0.y);
    const ln = document.getElementById(`ln-${k}`);
    ["x1", "y1", "x2", "y2"].forEach((a, j) => ln.setAttribute(a, [c0.x, c0.y, p.x, p.y][j]));
    ln.setAttribute("stroke-dasharray", L);
    tl.set(ln, { attr: { "stroke-dashoffset": L } }, 0);
    const t = 15.5 + i * 0.22;
    tl.to(ln, { attr: { "stroke-dashoffset": 0 }, duration: 0.4, ease: "power2.out" }, t);
    tl.to(`#tl-${k}`, { filter: "grayscale(0)", opacity: 1, duration: 0.25 }, t + 0.35);
    tl.to(`#tl-${k}`, { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out" }, t + 0.35);
    tl.to(`#ap-${k}`, { color: "#1e2229", duration: 0.25 }, t + 0.35);
    M.sonido(t + 0.35, "pop", { tono: i, serie: true });
    // datos que viajan de cada app a Clawd (calma viva hasta el final)
    tl.set(`#pu-${k}`, { attr: { cx: p.x, cy: p.y } }, 0);
    tl.fromTo(`#pu-${k}`, { attr: { cx: p.x, cy: p.y }, opacity: 1 },
      { attr: { cx: c0.x, cy: c0.y }, duration: 1.1, ease: "none", repeat: 4, repeatDelay: 0.15, immediateRender: false }, 16.9 + i * 0.17);
  });
  M.salta("#cw2", 16.75, -80);
  M.exito(16.75);
  M.up("#kw", 17.3);
  M.blink("ck2", 18.4);
  M.salta("#cw2", 19.2, -36);
  M.blink("ck2", 20.3);
});
