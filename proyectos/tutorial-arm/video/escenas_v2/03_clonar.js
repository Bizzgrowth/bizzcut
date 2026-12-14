Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.set("#tt", { opacity: 0 }, w("terminal") - 0.1);
  const Tm = M.terminal("tr-tm", { inicio: 0 });
  const prog = (id, pref, pasos) => pasos.map((p, i) => `<span id="${id}${i}" style="display:${i ? "none" : "inline"}">${pref}${p}</span>`).join("");
  const REC = ["  0% (1/4123)", " 23% (949/4123), 6.94 MiB | 2.64 MiB/s", " 56% (2309/4123), 11.51 MiB | 2.47 MiB/s",
    " 89% (3670/4123), 13.85 MiB | 2.46 MiB/s", " 100% (4123/4123), 15.84 MiB | 2.44 MiB/s, listo."];
  const RES = ["   0% (0/226)", "  52% (118/226)", " 100% (226/226), listo."];
  // pega la dirección copiada de GitHub
  const enter = Tm.escribir("git clone https://github.com/Bizzgrowth/bizzgrowth-arm.git", w("terminal") - 0.05, { pegar: true, pausa: 0.25 });
  const t0 = Math.max(enter + 0.1, w("clonamos") - 0.1);
  const out = Tm.imprimir([
    { texto: "Clonando en 'bizzgrowth-arm'...", cls: "" },
    { texto: "remote: Enumerating objects: 4123, done.", cls: "" },
    { texto: "remote: Counting objects: 100% (10/10), done.", cls: "" },
    { texto: "remote: Compressing objects: 100% (10/10), done.", cls: "" },
    { texto: "remote: Total 4123 (delta 0), reused 0 (delta 0), pack-reused 4113 (from 1)", cls: "" },
    { html: prog("rc", "Recibiendo objetos:", REC) },
    { html: prog("rs", "Resolviendo deltas:", RES), pausa: 0.75 },
  ], t0, { gap: 0.08 });
  const tR = out.filas[5].__t;
  REC.forEach((_, i) => { if (i) { tl.set(`#rc${i - 1}`, { display: "none" }, tR + i * 0.16); tl.set(`#rc${i}`, { display: "inline" }, tR + i * 0.16); } });
  const tD = out.filas[6].__t;
  RES.forEach((_, i) => { if (i) { tl.set(`#rs${i - 1}`, { display: "none" }, tD + i * 0.1); tl.set(`#rs${i}`, { display: "inline" }, tD + i * 0.1); } });
  Tm.resaltar(out.filas[5], w("computador") - 0.1);
  Tm.prompt(tD + 0.4);
  const pC = Tm.punto(out.filas[0], 0, 0);
  const yM = (pC.y + Tm.punto(out.filas[6]).y) / 2;
  M.camL("cam", 0, 1.75, pC.x - 6, yM, 0);
  M.camL("cam", t0 + 0.3, 1.82, pC.x - 6, yM, 2.5);
});
