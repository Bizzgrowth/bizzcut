const VOZ0 = 0, DUR = 4.0333;
const PAL = [[0.007, 0.207, "y"], [0.207, 0.447, "lo"], [0.447, 0.807, "clonamos"], [0.807, 0.967, "en"], [0.967, 1.187, "el"], [1.187, 1.647, "computador."], [1.887, 2.167, "Abrimos"], [2.167, 2.387, "la"], [2.387, 2.867, "carpeta"], [2.867, 3.147, "en"], [3.147, 3.527, "VS"], [3.527, 3.907, "Code."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
const _n = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
function w(q, k = 1, fin = false) { const qq = _n(q); let c = 0; for (const p of PAL) { if (_n(p[2]).startsWith(qq) && ++c === k) return fin ? p[1] : p[0]; } throw new Error('palabra ' + q + ' #' + k); }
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
