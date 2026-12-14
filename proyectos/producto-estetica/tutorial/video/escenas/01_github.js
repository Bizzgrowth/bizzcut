const VOZ0 = 0, DUR = 14.6333;
const PAL = [[0.5, 0.9, "¿Tienes"], [0.9, 1.1, "un"], [1.1, 1.36, "spa"], [1.36, 1.62, "o"], [1.62, 1.8, "un"], [1.8, 2.02, "centro"], [2.02, 2.24, "de"], [2.24, 2.54, "estética"], [2.54, 2.88, "y"], [2.88, 3.26, "quieres"], [3.26, 3.44, "que"], [3.44, 3.66, "tus"], [3.66, 3.96, "clientas"], [3.96, 4.28, "puedan"], [4.28, 4.68, "agendar"], [4.68, 4.82, "y"], [4.82, 5.12, "pagar"], [5.12, 5.28, "la"], [5.28, 5.46, "seña"], [5.46, 5.68, "por"], [5.68, 6.04, "WhatsApp,"], [6.04, 6.54, "a"], [6.54, 6.92, "cualquier"], [6.92, 7.18, "hora?"], [7.38, 7.66, "Vamos"], [7.66, 7.82, "a"], [7.82, 8.22, "montarlo"], [8.22, 8.48, "con"], [8.48, 8.98, "Bizzgrowth"], [8.98, 9.52, "Estética"], [9.52, 9.86, "y"], [9.86, 10.14, "Claude"], [10.14, 10.48, "Code."], [10.74, 11.06, "Primero,"], [11.3, 11.46, "el"], [11.46, 11.84, "proyecto."], [12.1, 12.26, "Lo"], [12.26, 12.64, "encontramos"], [12.64, 12.84, "en"], [12.84, 13.14, "nuestro"], [13.14, 13.54, "GitHub,"], [13.78, 14.04, "copiamos"], [14.04, 14.26, "la"], [14.26, 14.64, "dirección"]];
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
  const W = V3(M), { tl } = M;
  const E = 1.25, L = (v) => v * E;
  M.ocultar("#cur", 0);
  // abre ya en el README (título y lema), sin la raíz del repo
  tl.set("#c1-s", { y: -L(1300) }, 0);
  W.resalte("#h1", w("agendar") - 0.2, w("cualquier") - 0.1);           // «agendar y pagar la seña por WhatsApp»
  W.scroll("#c1-s", w("cualquier") - 0.3, L(1990), 1.5);                  // Qué dolores resuelve
  W.resalte("#h2", w("cualquier") + 0.9, w("montarlo") + 0.2);
  // «Vamos a montarlo con Bizzgrowth Estética y Claude Code»: baja hasta la instalación rápida
  W.scroll("#c1-s", w("montarlo") + 0.1, L(4400), 2.2);
  W.resalte("#h3", w("montarlo") + 2.2, w("primero") + 0.2);
  // «Primero, el proyecto… copiamos la dirección»: acerca el bloque y selecciona la URL del git clone
  W.rotulo("#rot", w("primero"));
  M.camL("cam", w("primero") + 0.1, 1.4, 60, 330, 1.2);
  const ini = { x: 203, y: 76 + 187 }, fin = { x: 745, y: 76 + 189 };
  M.curIn("cur", w("encontramos"), { x: 520, y: 470 });
  M.curTo("cur", w("encontramos") + 0.05, { x: ini.x - 2, y: ini.y }, 0.9);
  const tD = Math.max(w("encontramos") + 1.05, w("copiamos") - 0.35);
  tl.to("#sel", { width: L(433), duration: 0.75, ease: "power1.inOut" }, tD);
  M.curTo("cur", tD, fin, 0.75);
  M.sonido(w("direccion") + 0.05, "atajo");                              // ⌘C
});
