Motor.iniciar("escena", (M) => {
  // Abrimos(0) la(1) terminal(2) clonamos(3) el(4) proyecto(5) y(6) lo(7) llevamos(8) a(9) nuestro(10) computador(11)
  // Después(12) abrimos(13) la(14) carpeta(15) en(16) VS(17) Code(18)
  const { tl } = M;
  M.ocultar("#cur", 0);
  tl.set("#tm-win", { opacity: 0 }, 0);
  M.dialogo("#tm-win", Math.max(0.05, t(0) - 0.1), 0.35);
  const T = M.terminal("tm-tm", { inicio: t(0) + 0.2, mostrar: [] });
  // «clonamos el proyecto»: git clone + la dirección pegada + Enter
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-crm.git";
  const t0 = t(2) + 0.1, cmd = Array.from("git clone ");
  const ts = M.tiemposTecleo(cmd, t0);
  const fila = T.fila;
  const pega = Math.max(ts[ts.length - 1] + 0.12, t(3) + 0.25);
  const enter = Math.max(pega + 0.35, t(5));
  T.escribir("git clone ", t0, { pausa: enter - ts[ts.length - 1] });
  const tx = fila.querySelector(".t-tx");
  [...URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");
  const p0 = T.punto(fila, 0, 0.5);
  M.cam("cam", t(0) + 0.2, 1.45, { x: p0.x + 420, y: p0.y + 90 }, 0.8);
  // «y lo llevamos a nuestro computador»: la salida real del clon
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-crm'...", cls: "" },
    "remote: Enumerating objects: 2481, done.",
    "remote: Counting objects: 100% (2481/2481), done.",
    "remote: Compressing objects: 100% (2399/2399), done.",
    "remote: Total 2481 (delta 54), reused 2481 (delta 54), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2481/2481), 8.65 MiB | 2.52 MiB/s, done.", pausa: 0.25 },
    "Resolving deltas: 100% (54/54), done.",
  ], enter + 0.2, { gap: 0.1 });
  T.resaltar(out.filas[6], Math.max(out.fin + 0.1, t(11)));
  // «Después abrimos la carpeta en VS Code»
  T.prompt(Math.max(out.fin + 0.2, t(12) - 0.3));
  const e2 = T.escribir("cd bizzgrowth-crm && code .", Math.max(out.fin + 0.3, t(12) - 0.2), { velocidad: 0.03 });
  const tV = Math.max(e2 + 0.25, t(17) - 0.15);
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  M.camReset("cam", tV, 0.5);
});
