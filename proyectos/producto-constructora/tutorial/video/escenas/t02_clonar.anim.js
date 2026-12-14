Motor.iniciar("escena", (M) => {
  // «…lo clonamos y abrimos la carpeta en VS Code.»
  const W = V3(M), A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  // GitHub detrás, en el mismo punto del README donde se copió; el encuadre ampliado de la escena anterior se abre
  const L = (v) => v * 1.25, Y = 4760, pg = A.pagina("sf"), S0 = 1.4;
  tl.set("#c2-s", { y: -L(Y) }, 0);
  const x0 = Math.min(0, Math.max(1920 - 1920 * S0, 36 - (pg.x + L(65) - 30) * 1.25 * S0));
  const y0 = Math.min(0, Math.max(1080 - 1080 * S0, 540 - (pg.y + L(4946 - Y) + 40) * 1.25 * S0));
  tl.set("#cam", { scale: S0, x: x0, y: y0 }, 0);
  tl.to("#cam", { scale: 1, x: 0, y: 0, duration: 0.45, ease: "power2.inOut" }, 0.02);
  tl.fromTo("#tm-win", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, 0.1);
  W.rotulo("#rot", 0.1, 2.2);
  const T = M.terminal("tm-tm", { inicio: 0, mostrar: [] });
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-constructora.git";
  const t0 = 0.05, cmd = Array.from("git clone ");
  const ts = M.tiemposTecleo(cmd, t0, 0.022);
  const pega = ts[ts.length - 1] + 0.08;
  const enter = Math.max(pega + 0.2, w("clonamos") + 0.05);
  const fila = T.fila;
  T.escribir("git clone ", t0, { velocidad: 0.022, pausa: enter - ts[ts.length - 1] });
  const tx = fila.querySelector(".t-tx");
  [...URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-constructora'...", cls: "" },
    "remote: Enumerating objects: 2594, done.",
    "remote: Counting objects: 100% (2594/2594), done.",
    "remote: Compressing objects: 100% (2311/2311), done.",
    "remote: Total 2594 (delta 187), reused 2594 (delta 187), pack-reused 0 (from 0)",
    "Receiving objects: 100% (2594/2594), 13.42 MiB | 9.80 MiB/s, done.",
    "Resolving deltas: 100% (187/187), done.",
  ], enter + 0.12, { gap: 0.07 });
  T.prompt(out.fin + 0.05);
  const e2 = T.escribir("cd bizzgrowth-constructora && code .", Math.max(out.fin + 0.1, w("abrimos") - 0.1), { velocidad: 0.018 });
  const tV = Math.max(e2 + 0.15, w("VS") - 0.15);
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
});
