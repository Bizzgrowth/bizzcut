Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.set("#r2", { opacity: 1 }, 0);
  const Tm = M.terminal("tr-tm", { inicio: 0 });
  const prog = (id, pref, pasos) => pasos.map((p, i) => `<span id="${id}${i}" style="display:${i ? "none" : "inline"}">${pref}${p}</span>`).join("");
  const REC = ["  0% (1/4123)", " 23% (949/4123), 6.94 MiB | 2.64 MiB/s", " 56% (2309/4123), 11.51 MiB", " 89% (3670/4123), 13.85 MiB",
    " 100% (4123/4123), 15.84 MiB, listo."];
  const RES = ["   0% (0/226)", "  52% (118/226)", " 100% (226/226), listo."];
  // pega la dirección copiada de GitHub (⌘V)
  const enter = Tm.escribir("git clone https://github.com/Bizzgrowth/bizzgrowth-arm.git", w("terminal") - 0.1, { pegar: true, pausa: 0.45 });
  const t0 = Math.max(enter + 0.1, w("clonamos") - 0.05);
  const out = Tm.imprimir([
    { texto: "Clonando en 'bizzgrowth-arm'...", cls: "" },
    { texto: "remote: Enumerating objects: 4123, done.", cls: "" },
    { texto: "remote: Counting objects: 100% (10/10), done.", cls: "" },
    { texto: "remote: Total 4123 (delta 0), pack-reused 4113", cls: "" },
    { html: prog("rc", "Recibiendo objetos:", REC) },
    { html: prog("rs", "Resolviendo deltas:", RES), pausa: 0.5 },
  ], t0, { gap: 0.12 });
  const tR = out.filas[4].__t;
  REC.forEach((_, i) => { if (i) { tl.set(`#rc${i - 1}`, { display: "none" }, tR + i * 0.16); tl.set(`#rc${i}`, { display: "inline" }, tR + i * 0.16); } });
  const tD = out.filas[5].__t;
  RES.forEach((_, i) => { if (i) { tl.set(`#rs${i - 1}`, { display: "none" }, tD + i * 0.1); tl.set(`#rs${i}`, { display: "inline" }, tD + i * 0.1); } });
  Tm.prompt(tD + 0.35);
  Tm.escribir("cd bizzgrowth-arm", tD + 0.55, { pausa: 0.25 });
});
