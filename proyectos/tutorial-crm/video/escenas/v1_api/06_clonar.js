const VOZ0 = 1.4, DUR = 10.71;
const PAL = [[0.0, 0.38, "Abre"], [0.38, 0.56, "la"], [0.56, 0.92, "terminal,"], [1.32, 1.52, "escribe"], [1.52, 2.14, "GitClone,"], [2.34, 2.5, "pega"], [2.5, 2.7, "la"], [2.7, 3.08, "dirección"], [3.08, 3.32, "y"], [3.32, 3.5, "dale"], [3.5, 3.94, "Enter."], [4.32, 4.42, "En"], [4.42, 4.8, "segundos"], [4.8, 5.04, "tienes"], [5.04, 5.24, "el"], [5.24, 5.52, "proyecto"], [5.52, 5.68, "en"], [5.68, 5.92, "tu"], [5.92, 6.5, "computador,"], [6.82, 6.92, "ahora"], [6.92, 7.46, "ábrelo"], [7.46, 7.74, "en"], [7.74, 7.94, "VS"], [7.94, 8.16, "Code."]];
const t = (i) => VOZ0 + PAL[i][0], tf = (i) => VOZ0 + PAL[i][1];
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
