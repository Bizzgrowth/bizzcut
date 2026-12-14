const VOZ0 = 0, DUR = 6.8;
const PAL = [[0.26, 0.54, "Abrimos"], [0.54, 0.78, "la"], [0.78, 1.18, "terminal,"], [1.54, 1.88, "clonamos"], [1.88, 2.1, "el"], [2.1, 2.46, "proyecto"], [2.46, 2.68, "y"], [2.68, 2.88, "lo"], [2.88, 3.18, "llevamos"], [3.18, 3.32, "a"], [3.32, 3.54, "nuestro"], [3.54, 4.18, "computador."], [4.58, 4.9, "Después,"], [5.12, 5.32, "abrimos"], [5.32, 5.54, "la"], [5.54, 5.94, "carpeta"], [5.94, 6.18, "en"], [6.18, 6.48, "VS"], [6.48, 6.78, "Code"]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
// Ayudas comunes (se anteponen a cada escena dentro de Motor.iniciar).
const AY = (M) => {
  const { tl } = M;
  // punto de una captura (coordenadas lógicas de la captura) → coordenadas lógicas de la pantalla
  const pagina = (sid) => M.medir({ p: [`#${sid}-page`, 0, 0] }).p;
  const capa = (a, t, de = null, d = 0) => {
    if (d) { tl.to(a, { opacity: 1, duration: d }, t); if (de) tl.to(de, { opacity: 0, duration: d }, t); }
    else { tl.set(a, { opacity: 1 }, t); if (de) tl.set(de, { opacity: 0 }, t); }
  };
  const caja = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.25 }, t1);
  };
  // título de sección: aparece desde 0, se va en t1
  const titulo = (id, t1) => {
    tl.fromTo(`#${id}-k`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.05);
    tl.fromTo(`#${id}-t`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 0.15);
    tl.to(`#${id}`, { opacity: 0, duration: 0.35, ease: "power1.in" }, t1);
    tl.set(`#${id}`, { display: "none" }, t1 + 0.36);
    M.sonido(0.1, "whoosh", { db: -10 });
  };
  return { pagina, capa, caja, titulo };
};

// v3 · ayudas: resaltado sutil, rótulo discreto, scroll suave de una captura (como la rueda del trackpad)
const V3 = (M) => {
  const { tl } = M;
  const resalte = (id, t0, t1) => {
    tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.45, ease: "power1.in" }, t1);
  };
  const rotulo = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.4 }, t1);
  };
  // scroll de la página: y lógico (positivo hacia abajo), con suavizado de inercia
  const scroll = (sel, t0, y, d) => tl.to(sel, { y: -y, duration: d, ease: "sine.inOut" }, t0);
  // zoom moderado y lento, centrado en un punto lógico de la pantalla (máx. ×1,5)
  const zoom = (t0, s, p, d = 1.4) => M.cam("cam", t0, Math.min(1.5, s), p, d);
  const plano = (t0, d = 1.4) => M.camReset("cam", t0, d);
  return { resalte, rotulo, scroll, zoom, plano };
};

Motor.iniciar("escena", (M) => {
  // Abrimos(0) la(1) terminal(2) clonamos(3) el(4) proyecto(5) y(6) lo(7) llevamos(8) a(9) nuestro(10) computador(11)
  // Después(12) abrimos(13) la(14) carpeta(15) en(16) VS(17) Code(18)
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.3, 6.2);
  const T = M.terminal("tm-tm", { inicio: 0, mostrar: [] });
  const URL = "https://github.com/Bizzgrowth/bizzgrowth-crm.git";
  const t0 = 0.3, cmd = Array.from("git clone ");
  const ts = M.tiemposTecleo(cmd, t0);
  const pega = Math.max(ts[ts.length - 1] + 0.15, t(3) + 0.25);
  const enter = Math.max(pega + 0.45, t(5));
  const fila = T.fila;
  T.escribir("git clone ", t0, { pausa: enter - ts[ts.length - 1] });
  const tx = fila.querySelector(".t-tx");
  [...URL].forEach((ch) => { const s = document.createElement("span"); s.className = "c"; s.textContent = ch; tx.appendChild(s); tl.set(s, { display: "inline" }, pega); });
  M.sonido(pega, "atajo");
  const out = T.imprimir([
    { texto: "Cloning into 'bizzgrowth-crm'...", cls: "" },
    "remote: Enumerating objects: 2481, done.",
    "remote: Counting objects: 100% (2481/2481), done.",
    "remote: Compressing objects: 100% (2399/2399), done.",
    "remote: Total 2481 (delta 54), reused 2481 (delta 54), pack-reused 0 (from 0)",
    { texto: "Receiving objects: 100% (2481/2481), 8.65 MiB | 2.52 MiB/s, done.", pausa: 0.35 },
    "Resolving deltas: 100% (54/54), done.",
  ], enter + 0.25, { gap: 0.14 });
  T.prompt(Math.max(out.fin + 0.3, t(12) - 0.4));
  const e2 = T.escribir("cd bizzgrowth-crm && code .", Math.max(out.fin + 0.4, t(12) - 0.3), { velocidad: 0.04 });
  const tV = Math.max(e2 + 0.3, t(17) - 0.1);
  M.cambiarApp(tV, { app: "#tm-win", menubar: "#mb-t" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
});
