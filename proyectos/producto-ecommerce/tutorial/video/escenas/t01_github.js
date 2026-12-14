const VOZ0 = 0, DUR = 16.7667;
const PAL = [[0.5, 0.72, "Si"], [0.72, 1.08, "vendes"], [1.08, 1.26, "por"], [1.26, 1.62, "WhatsApp"], [1.62, 1.94, "y"], [1.94, 2.2, "quieres"], [2.2, 2.56, "tu"], [2.56, 2.84, "propia"], [2.84, 3.44, "plataforma,"], [3.44, 3.82, "con"], [3.82, 4.1, "tu"], [4.1, 4.36, "marca"], [4.36, 4.6, "y"], [4.6, 4.81, "un"], [4.81, 5.02, "agente"], [5.02, 5.38, "que"], [5.38, 5.7, "conozca"], [5.7, 5.88, "tu"], [5.88, 6.5, "inventario,"], [6.82, 6.84, "aquí"], [6.84, 7.04, "te"], [7.04, 7.4, "muestro"], [7.4, 7.7, "cómo"], [7.7, 8.12, "montarla"], [8.12, 8.24, "en"], [8.24, 8.44, "tu"], [8.44, 8.92, "computador"], [8.92, 9.22, "en"], [9.22, 9.42, "unos"], [9.42, 9.86, "minutos."], [10.08, 10.26, "Sin"], [10.26, 10.84, "programar:"], [11.06, 11.22, "el"], [11.22, 11.5, "trabajo"], [11.5, 11.78, "lo"], [11.78, 11.92, "hace"], [11.92, 12.24, "Claude"], [12.24, 12.5, "Code."], [12.86, 13.18, "Este"], [13.18, 13.46, "es"], [13.46, 13.92, "Bizzgrowth"], [13.92, 14.38, "Ecommerce"], [14.38, 14.6, "en"], [14.6, 14.88, "nuestro"], [14.88, 15.3, "GitHub."], [15.52, 15.92, "Copiamos"], [15.92, 16.14, "la"], [16.14, 16.64, "dirección,"]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
const _n = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9ñ]/g, '');
const wi = (x, k = 1) => { let c = 0; for (let i = 0; i < PAL.length; i++) if (_n(PAL[i][2]) === _n(x) && ++c === k) return i; throw new Error('palabra ' + x + ' #' + k); };
const w = (x, k = 1) => PAL[wi(x, k)][0], wf = (x, k = 1) => PAL[wi(x, k)][1];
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
  // volver a una app que ya se vio al principio: como M.cambiarApp, pero sin fijar su opacidad en 0 desde el segundo 0
  // (un fromTo de GSAP pinta su «desde» de inmediato y escondería la app que abre la escena)
  const volverApp = (t, sale, entra, d = 0.3) => {
    M.sonido(t + d * 0.5, "cambiar_app");
    if (sale.menubar) tl.set(sale.menubar, { opacity: 0 }, t);
    if (entra.menubar) tl.set(entra.menubar, { opacity: 1 }, t);
    if (sale.app) tl.to(sale.app, { opacity: 0, duration: d }, t);
    tl.fromTo(entra.app, { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: d, ease: "power2.out", immediateRender: false }, t);
  };
  return { pagina, capa, caja, titulo, volverApp };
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
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const L = (v) => v * 1.25;
  M.ocultar("#cur", 0);
  // Safari ya en el README (nunca la raíz con la fila del commit): título, lema y qué es
  tl.set("#c1-s", { y: -L(1236) }, 0);
  M.camL("cam", 0.5, 1.3, 64, 470, 1.8);                     // el README a tamaño de lectura
  W.resalte("#h1", w("WhatsApp") - 0.25, w("marca") + 0.2);    // «tiendas online que venden por WhatsApp e Instagram»
  W.scroll("#c1-s", w("marca") - 0.1, L(1600), 1.5);          // Qué es: el agente que consulta el stock real
  W.resalte("#h2", w("agente") - 0.1, w("aqui") - 0.1);
  W.scroll("#c1-s", w("aqui") - 0.2, L(2770), 1.7);           // «aquí te muestro cómo montarla»: las capturas del panel
  W.scroll("#c1-s", w("Sin") - 0.25, L(4880), 1.3);           // «sin programar»: la instalación son cuatro líneas
  W.resalte("#h3", w("programar") + 0.3, w("Este") - 0.1);
  // «Este es Bizzgrowth Ecommerce en nuestro GitHub»: vuelve al título del README (nunca a la lista de archivos)
  W.scroll("#c1-s", w("Este") - 0.15, L(1236), 1.1);
  M.camReset("cam", w("Este") - 0.15, 1.1);
  W.rotulo("#rot", w("Este") + 0.3);
  // «Copiamos la dirección»: baja a «Instalación rápida», acerca el bloque y selecciona la URL del git clone (⌘C)
  const tB = w("GitHub") + 0.05, Y = L(4880);
  W.scroll("#c1-s", tB, Y, 0.6);
  const lin = P(L(162.5), L(5031) - Y);
  M.camL("cam", tB, 1.35, 64, lin.y + 60, 0.6);
  M.curIn("cur", tB + 0.3, P(L(330), L(5031) - Y + 90));
  M.curTo("cur", tB + 0.32, { x: lin.x - 2, y: lin.y }, 0.4);
  const tD = w("Copiamos") - 0.05;
  tl.to("#sel", { width: L(440.3), duration: 0.6, ease: "power1.inOut" }, tD);
  M.curTo("cur", tD, P(L(162.5 + 440.3), L(5031) - Y), 0.6);
  M.sonido(w("direccion") + 0.1, "atajo");                              // ⌘C
});
