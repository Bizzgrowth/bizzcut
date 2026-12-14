const VOZ0 = 0, DUR = 9.9;
const PAL = [[0.18, 0.62, "Entramos."], [0.9, 1.26, "Esta"], [1.26, 1.6, "es"], [1.6, 1.9, "Aura,"], [2.1, 2.26, "la"], [2.26, 2.56, "clínica"], [2.56, 2.78, "de"], [2.78, 3.1, "ejemplo."], [3.32, 3.42, "La"], [3.42, 3.72, "dueña"], [3.72, 3.98, "empieza"], [3.98, 4.18, "el"], [4.18, 4.3, "día"], [4.3, 4.6, "viendo"], [4.6, 4.86, "sus"], [4.86, 5.28, "citas,"], [5.36, 5.54, "quién"], [5.54, 5.74, "tiene"], [5.74, 6.0, "una"], [6.0, 6.16, "seña"], [6.16, 6.36, "por"], [6.36, 6.86, "validar"], [6.86, 7.06, "y"], [7.06, 7.32, "qué"], [7.32, 7.78, "clientas"], [7.78, 8.02, "tienen"], [8.02, 8.24, "una"], [8.24, 8.56, "sesión"], [8.56, 9.0, "pendiente"], [9.0, 9.18, "de"], [9.18, 9.34, "su"], [9.34, 9.82, "paquete."]];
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
  const m = M.medir({ u: ["#url-panel", 0.4, 0.6], b: ["#btn0", 0.5, 0.55] }, { mostrar: ["#sf-app"] });
  // continúa el encuadre con que terminó el paso 3 (resumen de Claude Code acercado)
  tl.set("#cam", { scale: 1.4, x: 36 - 448 * 1.25 * 1.4, y: 540 - 560 * 1.25 * 1.4 }, 0);
  // «Entramos»: ⌘clic en la dirección del panel → Safari
  M.curIn("cur", 0, { x: m.u.x + 40, y: m.u.y + 50 });
  M.curTo("cur", 0.02, m.u, 0.3);
  M.clic("cur", 0.34);
  M.camReset("cam", 0.36, 0.32);
  M.cambiarApp(0.6, { menubar: "#mb-v", app: "#a-vs" }, { menubar: "#mb-s", app: "#sf-app" }, 0.3);
  M.cargar("sf", 0.6, 0.3);
  // el correo ya está; Entrar
  M.curTo("cur", 0.8, m.b, 0.42);
  M.clic("cur", 1.25);
  M.cargar("sf", 1.3, 0.35);
  tl.fromTo("#c1", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 1.6);
  tl.set("#c0", { opacity: 0 }, 1.85);
  M.curTo("cur", 1.7, { x: 1440, y: 800 }, 0.8);
  M.fout("#cur", 2.6, 0.3);
  W.rotulo("#rot", 1.9, DUR - 0.3);
  // «Esta es Aura» → «sus citas» → «una seña por validar» → «sesión pendiente de su paquete»
  W.resalte("#h0", w("aura") - 0.05, w("dueña") - 0.1);
  W.resalte("#h1", w("citas") - 0.15, w("seña") - 0.15);
  // acercamiento leve anclado arriba a la izquierda: la barra lateral y las cinco tarjetas siguen enteras
  W.zoom(w("dueña") - 0.2, 1.1, { x: 600, y: 260 }, 1.6);
  W.resalte("#h2", w("seña") - 0.1, w("clientas") - 0.05);
  W.resalte("#h3", w("sesion") - 0.25);
});
