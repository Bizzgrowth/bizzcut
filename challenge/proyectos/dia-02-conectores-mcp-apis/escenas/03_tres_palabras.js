// 03 · Tres palabras — tres partes recortables (tiempos desde 0):
//  0.0–6.1   API: Clawd chef pasa pedidos por la ventanilla a Correo / Banco / Tienda y le vuelven sobre, moneda y caja
//  6.1–12.0  MCP: cinco herramientas con conectores distintos no encajan; con MCP todas usan el mismo enchufe y se conectan
// 12.0–18.0  Conectores: tres toggles (Gmail, Google Calendar, Google Drive) se encienden con un clic; Clawd ya "ve" las tres
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const pt = M.medir({
    mano: ["#tp-ck", 0.98, 0.66], clawd: ["#tp-ck", 0.5, 0.72], win: "#tp-open",
    sv0: ["#tp-sv0", 0.17, 0.5], sv1: ["#tp-sv1", 0.17, 0.5], sv2: ["#tp-sv2", 0.17, 0.5],
    tg0: "#tp-tg0", tg1: "#tp-tg1", tg2: "#tp-tg2",
  });
  // centra un elemento volador (.tp-fly, en 0,0) sobre un punto
  const en = (sel, p, dy = 0) => {
    const el = document.querySelector(sel);
    return { x: p.x - el.offsetWidth / 2, y: p.y + dy - el.offsetHeight / 2 };
  };
  const vuela = (sel, t, p, d = 0.45, dy = 0) => tl.to(sel, { ...en(sel, p, dy), duration: d, ease: "power2.inOut" }, t);
  const aparece = (sel, t, p) => {
    tl.set(sel, { ...en(sel, p), scale: 0.4 }, 0);
    tl.to(sel, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, t);
  };
  const entrega = (sel, t) => tl.to(sel, { opacity: 0, scale: 0.4, duration: 0.18, ease: "power2.in" }, t);
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.out" }, t);

  // =============================================================== 1 · API (0–6.1)
  M.aterriza("#tp-cw", "#tp-ck", 0.15, -820);
  M.up("#tp-win", 0.35);
  ["#tp-sv0", "#tp-sv1", "#tp-sv2"].forEach((s, i) => M.up(s, 0.55 + i * 0.15));
  M.up("#tp-k1", 0.9);
  M.blink("tp-ck", 1.1);

  // pedido al correo: sale por la ventanilla, vuelve un sobre
  aparece("#tp-t0", 1.35, pt.mano); M.sonido(1.35, "pop", { db: -4 });
  M.walk("tp-ck", 1.35, 1.95);
  vuela("#tp-t0", 1.55, pt.win, 0.45);
  vuela("#tp-t0", 2.1, pt.sv0, 0.45);
  entrega("#tp-t0", 2.55);
  latido("#tp-sv0", 2.6);
  tl.to("#tp-sv0", { borderColor: "#d9653b", duration: 0.15 }, 2.6);
  aparece("#tp-i0", 2.8, pt.sv0); M.sonido(2.8, "pop", { db: -4 });
  vuela("#tp-i0", 2.95, pt.win, 0.45);
  vuela("#tp-i0", 3.5, pt.clawd, 0.45);
  entrega("#tp-i0", 3.95);
  M.salta("#tp-cw", 4.0, -34);

  // pedidos al banco y a la tienda: misma ventanilla, vuelven moneda y caja
  aparece("#tp-t1", 4.25, pt.mano); aparece("#tp-t2", 4.32, pt.mano);
  M.walk("tp-ck", 4.25, 4.8);
  vuela("#tp-t1", 4.4, pt.win, 0.4, -26); vuela("#tp-t2", 4.47, pt.win, 0.4, 26);
  vuela("#tp-t1", 4.9, pt.sv1, 0.4); vuela("#tp-t2", 4.97, pt.sv2, 0.4);
  entrega("#tp-t1", 5.3); entrega("#tp-t2", 5.37);
  latido("#tp-sv1", 5.33); latido("#tp-sv2", 5.4);
  tl.to("#tp-sv1", { borderColor: "#3f8f6b", duration: 0.15 }, 5.33);
  tl.to("#tp-sv2", { borderColor: "#e2a535", duration: 0.15 }, 5.4);
  aparece("#tp-i1", 5.5, pt.sv1); aparece("#tp-i2", 5.55, pt.sv2);
  vuela("#tp-i1", 5.62, pt.win, 0.38, -26); vuela("#tp-i2", 5.67, pt.win, 0.38, 26);
  vuela("#tp-i1", 6.05, pt.clawd, 0.38); vuela("#tp-i2", 6.1, pt.clawd, 0.38);
  entrega("#tp-i1", 6.43); entrega("#tp-i2", 6.48);
  M.blink("tp-ck", 6.55);
  tl.to(["#tp-win", "#tp-sv0", "#tp-sv1", "#tp-sv2", "#tp-k1"], { opacity: 0, duration: 0.35 }, 6.6);

  // =============================================================== 2 · MCP (6.9–12.4)
  M.pop("#tp-hub", 6.95, 0.35);
  const cc = document.querySelector("#tp-cc"), L = cc.getTotalLength();
  tl.set("#tp-cc", { attr: { "stroke-dasharray": L, "stroke-dashoffset": L } }, 0);
  tl.set("#tp-ccw", { opacity: 1 }, 7.1);
  tl.to("#tp-cc", { attr: { "stroke-dashoffset": 0 }, duration: 0.45, ease: "power2.inOut" }, 7.1);

  // cada herramienta llega con su propio conector… y no encaja
  for (let k = 0; k < 5; k++) {
    const t = 7.45 + k * 0.12;
    tl.fromTo(`#tp-r${k}`, { opacity: 0, x: 380 }, { opacity: 1, x: 130, duration: 0.5, ease: "power3.out" }, t);
    M.sonido(t + 0.05, "whip", { db: -8 });
    tl.to(`#tp-r${k}`, { x: 112, duration: 0.08, yoyo: true, repeat: 3, ease: "power1.inOut" }, 8.35 + k * 0.04);
  }
  M.blink("tp-ck", 8.2);

  // MCP: el mismo enchufe para todas, y se conectan
  M.up("#tp-k2", 8.85);
  for (let k = 0; k < 5; k++) {
    tl.to(`#tp-pa${k}`, { opacity: 0, duration: 0.25 }, 9.0 + k * 0.05);
    tl.to(`#tp-pb${k}`, { opacity: 1, duration: 0.25 }, 9.0 + k * 0.05);
    const t = 9.45 + k * 0.14;
    tl.to(`#tp-r${k}`, { x: 0, duration: 0.32, ease: "power2.in" }, t);
    tl.to(`#tp-led${k}`, { backgroundColor: "#3f8f6b", duration: 0.1 }, t + 0.32);
    latido(`#tp-led${k}`, t + 0.32, 1.5);
    M.sonido(t + 0.32, "clic", { db: -3 });
  }
  // la información fluye: herramientas → enchufe → Clawd
  const dash = (sel, t, d) => {
    const p = document.querySelector(sel), l = p.getTotalLength(), seg = 70;
    tl.set(sel, { opacity: 1, attr: { "stroke-dasharray": `${seg} ${l + seg}`, "stroke-dashoffset": seg } }, 0);
    tl.to(sel, { attr: { "stroke-dashoffset": -l }, duration: d, ease: "power1.in" }, t);
  };
  for (let k = 0; k < 5; k++) dash(`#tp-p${k}`, 10.45, 0.45);
  dash("#tp-ccp", 10.85, 0.5);
  latido("#tp-hub", 10.85, 1.04);
  M.salta("#tp-cw", 11.35, -40);
  M.exito(11.35);
  tl.to(["#tp-hub", "#tp-rows", "#tp-ccw", "#tp-k2"], { opacity: 0, duration: 0.35 }, 12.05);

  // =============================================================== 3 · Conectores (12.3–18)
  M.up("#tp-k3", 12.35);
  M.up("#tp-panel", 12.5);
  M.blink("tp-ck", 12.9);
  M.curIn("tp-cur", 12.85, { x: 1660, y: 960 });
  const toggles = [[13.0, 0.65], [14.0, 0.45], [14.85, 0.45]];
  toggles.forEach(([t, d], k) => {
    M.curTo("tp-cur", t, pt[`tg${k}`], d);
    const tc = t + d + 0.12;
    M.clic("tp-cur", tc);
    tl.to(`#tp-tg${k}`, { backgroundColor: "#3f8f6b", duration: 0.18 }, tc + 0.05);
    tl.to(`#tp-kn${k}`, { x: 46, duration: 0.2, ease: "power2.out" }, tc + 0.05);
    tl.fromTo(`#tp-vi${k}`, { opacity: 0, y: 24, scale: 0.5 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2.2)" }, tc + 0.15);
    M.sonido(tc + 0.17, "pop", { db: -5 });
  });
  M.curTo("tp-cur", 15.75, { x: 1700, y: 900 }, 0.5);
  M.fout("#tp-cur", 16.0, 0.25);
  M.salta("#tp-cw", 15.9, -48);
  M.blink("tp-ck", 16.9);
});
