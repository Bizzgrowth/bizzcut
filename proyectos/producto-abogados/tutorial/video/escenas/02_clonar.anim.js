Motor.iniciar("escena", (M) => {
  // Lo(46) clonamos(47) y(48) abrimos(49) la(50) carpeta(51) en(52) VS(53) Code(54)
  const { tl } = M;
  M.ocultar("#cur", 0);
  const T = M.terminal("tm-tm", { inicio: 0, mostrar: [] });
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-abogados.git";
  // «Lo clonamos»: Cmd+V de la línea copiada del README («git clone https://….git»), enter
  const fila = T.fila;
  const pega = 0.08, enter = 0.4;
  T.escribir("", 0.0, { velocidad: 0.008, pausa: enter - 0.02 });
  const tx = fila.querySelector(".t-tx");
  [..."git clone " + URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");
  // salida real de git clone del repositorio
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-abogados'...", cls: "" },
    "remote: Enumerating objects: 2511, done.",
    "remote: Counting objects: 100% (2511/2511), done.",
    "remote: Compressing objects: 100% (2427/2427), done.",
    "remote: Total 2511 (delta 57), reused 2511 (delta 57), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2511/2511), 9.46 MiB | 2.48 MiB/s, done.", pausa: 0.1 },
    "Resolving deltas: 100% (57/57), done.",
  ], enter + 0.08, { gap: 0.06 });
  T.prompt(out.fin + 0.05);
  const e2 = T.escribir("cd bizzgrowth-abogados && code .", out.fin + 0.1, { velocidad: 0.024 });
  const tV = Math.min(DUR - 0.45, Math.max(e2 + 0.15, t(53) - 0.15));
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
});
