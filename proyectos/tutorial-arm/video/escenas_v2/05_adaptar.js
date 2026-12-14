Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.set("#tt", { opacity: 0 }, w("Le") - 0.3);
  M.ocultar(["#mb-s", "#a-sf"], 0);
  M.on("#g-ban", 0);
  const p0 = M.medir({ inp: "#t-in", u: ["#t-umsg", 0, 0.5] }, { mostrar: ["#g-ban"] });
  const p = M.medir({ u2: "#t-u2", up: "#g-up-1", upF: "#g-up-r7", sql: "#g-sql-1", sqlF: "#g-sql-r0", a0: "#a-0", inp: "#t-in" },
    { mostrar: ["#g-ban", "#t-u2", "#g-up", "#g-up-res", "#g-sql", "#g-sql-res", "#g-ans"] });
  const L = p0.u.x - 2;
  // le pide a Claude que lo adapte: nombre, colores y zona
  M.camL("cam", 0, 2.0, L, (p0.u.y + p0.inp.y) / 2 + 30, 0);
  const tA = M.type("#t-ask", w("pedimos"), 0.038);
  const tE = Math.max(tA + 0.15, w("trabajamos") + 0.45);
  M.enter(tE);
  M.off("#t-ask", tE); M.on("#t-u2", tE); M.on("#t-spin", tE);
  // cambia la marca en el código (diff real)
  const tU = Math.max(tE + 0.2, w("cambia") - 0.2);
  M.lineas(["#g-up"], tU);
  M.lineas(["#g-up-res"], w("marca") - 0.05); M.clase("#d-up", w("marca") - 0.05, "dot ok");
  M.camL("cam", tU - 0.1, 1.8, L, (p.up.y + p.upF.y) / 2, 0.5);
  // y ajusta los textos del portal (UPDATE real)
  const tS = w("ajusta") - 0.3;
  M.lineas(["#g-sql"], tS); M.lineas(["#g-sql-res"], tS + 0.3); M.clase("#d-sql", tS + 0.3, "dot ok");
  M.spin("sp", tE, tS + 0.3); M.off("#t-spin", tS + 0.3);
  M.camL("cam", tS - 0.1, 1.8, L, (p.sql.y + p.sqlF.y) / 2 + 10, 0.4);
  // antes y después (capturas reales del portal)
  const tV = w("textos") - 0.05;
  tl.set(["#mb-c", "#a-vs"], { opacity: 0 }, tV); tl.set(["#mb-s", "#a-sf"], { opacity: 1 }, tV);
  M.camReset("cam", tV, 0);
  M.fin("#et1", tV + 0.05, 0.15);
  const tW = w("portal") - 0.15, dW = DUR - tW - 0.05;
  tl.set("#lin", { opacity: 1 }, tW);
  tl.fromTo("#dd", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: dW, ease: "power2.inOut", immediateRender: false }, tW);
  tl.fromTo("#lin", { left: 0 }, { left: 1536, duration: dW, ease: "power2.inOut", immediateRender: false }, tW);
  tl.set("#lin", { opacity: 0 }, tW + dW);
  M.fout("#et1", tW + 0.2, 0.15);
  M.fin("#et2", tW + 0.3, 0.15);
  M.sonido(tW, "zoom_suave", { db: -8 });
});
