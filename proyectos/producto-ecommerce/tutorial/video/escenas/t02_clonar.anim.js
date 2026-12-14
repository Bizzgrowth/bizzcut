Motor.iniciar("escena", (M) => {
  // lo clonamos desde la terminal y abrimos la carpeta en VS Code
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  tl.set("#c2-s", { y: -4880 * 1.25 }, 0);
  W.rotulo("#rot", 0.2, DUR - 0.5);
  const T = M.terminal("tm-tm", { inicio: 0, mostrar: [] });
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-ecommerce.git";
  const t0 = 0.12, cmd = Array.from("git clone ");
  const ts = M.tiemposTecleo(cmd, t0, 0.035);
  const pega = Math.max(ts[ts.length - 1] + 0.1, w("clonamos") + 0.05);
  const enter = Math.max(pega + 0.3, w("terminal") - 0.1);
  const fila = T.fila;
  T.escribir("git clone ", t0, { velocidad: 0.035, pausa: enter - ts[ts.length - 1] });
  const tx = fila.querySelector(".t-tx");
  [...URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-ecommerce'...", cls: "" },
    "remote: Enumerating objects: 2534, done.",
    "remote: Counting objects: 100% (2534/2534), done.",
    "remote: Compressing objects: 100% (2449/2449), done.",
    "remote: Total 2534 (delta 56), reused 2534 (delta 56), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2534/2534), 10.48 MiB | 2.92 MiB/s, done.", pausa: 0.2 },
    "Resolving deltas: 100% (56/56), done.",
  ], enter + 0.15, { gap: 0.08 });
  T.prompt(out.fin + 0.1);
  const e2 = T.escribir("cd bizzgrowth-ecommerce && code .", out.fin + 0.15, { velocidad: 0.025 });
  const tV = Math.max(e2 + 0.2, w("VS") - 0.15);
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
});
