Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.2);
  tl.set("#tm-win", { opacity: 0 }, 0);
  M.dialogo("#tm-win", 1.15, 0.35);
  const T = M.terminal("tm-tm", { inicio: 1.3, mostrar: [] });
  // «escribe git clone»… «pega la dirección»… «dale Enter»
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-crm.git";
  const t0 = t(3) + 0.1, cmd = Array.from("git clone ");
  const ts = M.tiemposTecleo(cmd, t0);
  const fila = T.fila;
  const enter = t(10) + 0.05;
  T.escribir("git clone ", t0, { pausa: enter - ts[ts.length - 1] });
  const tx = fila.querySelector(".t-tx");
  [...URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, t(5) + 0.1); });
  M.sonido(t(5) + 0.1, "atajo");
  const p0 = T.punto(fila, 0, 0.5);
  M.cam("cam", 1.3, 1.45, { x: p0.x + 420, y: p0.y + 90 }, 1.0);
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-crm'...", cls: "" },
    "remote: Enumerating objects: 2481, done.",
    "remote: Counting objects: 100% (2481/2481), done.",
    "remote: Compressing objects: 100% (2399/2399), done.",
    "remote: Total 2481 (delta 54), reused 2481 (delta 54), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2481/2481), 8.65 MiB | 2.52 MiB/s, done.", pausa: 0.5 },
    "Resolving deltas: 100% (54/54), done.",
  ], enter + 0.3, { gap: 0.14 });
  T.resaltar(out.filas[6], out.fin + 0.15);
  // «ahora ábrelo en VS Code»
  T.prompt(out.fin + 0.4);
  const e2 = T.escribir("cd bizzgrowth-crm && code .", t(18) - 0.1, { velocidad: 0.035 });
  const tV = Math.max(e2 + 0.35, t(22) - 0.1);
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.35);
  M.camReset("cam", tV, 0.6);
  const ex = M.medir({ a: ["#x-agente-ia", 0, 0.5], r: ["#rd-l3", 0.2, 0.5] });
  M.cam("cam", tV + 0.6, 1.3, { x: ex.r.x - 60, y: ex.r.y + 120 }, 1.2);
});
