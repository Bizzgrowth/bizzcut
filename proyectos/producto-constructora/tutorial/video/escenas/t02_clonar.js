const DUR = 3.0667;
const PAL = [[0.213, 0.353, "lo"], [0.353, 0.853, "clonamos"], [0.853, 1.073, "y"], [1.073, 1.373, "abrimos"], [1.373, 1.593, "la"], [1.593, 2.053, "carpeta"], [2.053, 2.353, "en"], [2.353, 2.613, "VS"], [2.613, 2.933, "Code."]];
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

const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → su final. */
function w(q, k = 1, fin = false) {
  const qq = _n(q); let c = 0;
  const exacta = PAL.some((p) => _n(p[2]) === qq);   // si la palabra existe tal cual, solo cuenta esa (no «si» → «simulador»)
  for (const p of PAL) { const n = _n(p[2]); if (exacta ? n === qq : n.startsWith(qq)) { c++; if (c === k) return fin ? p[1] : p[0]; } }
  throw new Error("palabra no encontrada: " + q + " #" + k);
}
const wf = (q, k = 1) => w(q, k, true);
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
