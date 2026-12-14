Motor.iniciar("escena", (M) => {
  // «y lo clonamos en el computador. Abrimos la carpeta en VS Code.»
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // continúa el encuadre con que terminó el paso 1 (Safari acercado) y se abre la Terminal
  tl.set("#cam", { scale: 1.4, x: 36 - 60 * 1.25 * 1.4, y: 540 - 330 * 1.25 * 1.4 }, 0);
  M.camReset("cam", 0.03, 0.4);
  M.sonido(0.08, "cambiar_app");
  tl.fromTo("#tm-win", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power2.out" }, 0.08);
  tl.set("#sel2", { background: "#dcdcdc" }, 0.08);
  tl.set("#mb-s", { opacity: 0 }, 0.08); tl.set("#mb-t", { opacity: 1 }, 0.08);
  W.rotulo("#rot", 0.15);
  const T = M.terminal("tm-tm", { inicio: 0, mostrar: [] });
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-estetica.git";
  const t0 = 0.3, cmd = Array.from("git clone ");
  const ts = M.tiemposTecleo(cmd, t0, 0.035);
  const pega = Math.max(ts[ts.length - 1] + 0.1, w("clonamos") + 0.1);
  const enter = pega + 0.3;
  const fila = T.fila;
  T.escribir("git clone ", t0, { velocidad: 0.035, pausa: enter - ts[ts.length - 1] });
  const tx = fila.querySelector(".t-tx");
  [...URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");                                                 // ⌘V
  const out = T.imprimir([
    "Cloning into 'bizzgrowth-estetica'...",
    "remote: Enumerating objects: 2514, done.",
    "remote: Counting objects: 100% (2514/2514), done.",
    "remote: Compressing objects: 100% (2400/2400), done.",
    "remote: Total 2514 (delta 88), reused 2514 (delta 88), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2514/2514), 9.59 MiB | 2.57 MiB/s, done.", pausa: 0.2 },
    "Resolving deltas: 100% (88/88), done.",
  ], enter + 0.2, { gap: 0.09 });
  T.prompt(out.fin + 0.15);
  const e2 = T.escribir("cd bizzgrowth-estetica && code .", Math.max(out.fin + 0.2, w("abrimos") - 0.1), { velocidad: 0.028 });
  const tV = Math.max(e2 + 0.25, w("vs") - 0.1);
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
});
