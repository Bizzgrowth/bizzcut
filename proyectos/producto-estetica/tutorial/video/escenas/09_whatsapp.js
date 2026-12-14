const VOZ0 = 0, DUR = 11.9667;
const PAL = [[0.133, 0.333, "Para"], [0.333, 0.593, "salir"], [0.593, 0.813, "en"], [0.813, 1.013, "vivo,"], [1.153, 1.273, "le"], [1.273, 1.493, "pides"], [1.493, 1.653, "a"], [1.653, 1.793, "Claude"], [1.793, 2.093, "que"], [2.093, 2.393, "conecte"], [2.393, 2.593, "tu"], [2.593, 2.973, "WhatsApp,"], [3.193, 3.373, "por"], [3.373, 3.713, "código"], [3.713, 4.133, "QR"], [4.133, 4.413, "o"], [4.413, 4.673, "con"], [4.673, 4.893, "la"], [4.893, 5.213, "API"], [5.213, 5.613, "oficial"], [5.613, 5.853, "de"], [5.853, 6.033, "Meta,"], [6.033, 6.333, "y"], [6.333, 6.653, "que"], [6.653, 6.773, "active"], [6.773, 6.973, "el"], [6.973, 7.233, "modelo"], [7.233, 7.513, "de"], [7.513, 7.733, "IA"], [7.733, 7.953, "con"], [7.953, 8.153, "tu"], [8.153, 8.433, "clave."], [8.613, 8.953, "Hazlo"], [8.953, 9.113, "sobre"], [9.113, 9.313, "una"], [9.313, 9.553, "base"], [9.553, 9.893, "nueva,"], [10.053, 10.233, "sin"], [10.233, 10.513, "los"], [10.513, 10.693, "datos"], [10.693, 10.873, "de"], [10.873, 11.013, "la"], [11.013, 11.333, "clínica"], [11.333, 11.513, "de"], [11.513, 11.793, "ejemplo."]];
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
  tl.set("#c0-s", { y: -SCR.c0 }, 0);
  // continúa el acercamiento con que terminó la prueba y vuelve al plano
  tl.set("#cam", { scale: 1.12, x: 0, y: -129.6 }, 0);
  W.plano(0.35, 0.6);
  const aVS = (t) => { M.sonido(t + 0.15, "cambiar_app"); tl.set("#mb-s", { opacity: 0 }, t); tl.set("#mb-v", { opacity: 1 }, t);
    tl.to("#sf-app", { opacity: 0, duration: 0.3 }, t); tl.to("#a-vs", { opacity: 1, scale: 1, duration: 0.3 }, t); };
  const aSF = (t) => { M.sonido(t + 0.15, "cambiar_app"); tl.set("#mb-v", { opacity: 0 }, t); tl.set("#mb-s", { opacity: 1 }, t);
    tl.to("#a-vs", { opacity: 0, duration: 0.3 }, t); tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3 }, t); };
  // «le pides a Claude que conecte tu WhatsApp…»
  aVS(w("pides") - 0.2);
  W.rotulo("#rot", w("pides") + 0.2, DUR - 0.3);
  const tP = w("claude") - 0.1;
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  M.type("#tw-p", tP, 0.004); M.sonido(tP, "atajo");
  const tE = w("conecte") + 0.2;
  M.enter(tE); M.off("#in-tx", tE); M.on("#in-vacio", tE); M.on("#u9", tE);
  [["#b91", tE + 0.1, tE + 0.35], ["#b92", tE + 0.45, tE + 0.65], ["#b93", tE + 0.75, w("codigo") - 0.05]].forEach(([p, a, b]) => {
    M.on(p, a); M.clase(p + "-d", b, "dot ok"); M.on(p + "-r", b); });
  // «por código QR»: el QR real se abre en VS Code
  const tQ = w("codigo") - 0.05;
  tl.set("#x-ms-qr", { display: "flex" }, tQ - 0.3);
  M.clase("#x-ms-carta", tQ, "ex-r f1"); M.clase("#x-ms-qr", tQ, "ex-r f1 act");
  M.on("#tb-qr", tQ, "flex"); M.clase("#tb-carta", tQ, "v-tab"); M.clase("#tb-qr", tQ, "v-tab on");
  tl.set("#vi-carta", { opacity: 0 }, tQ); tl.set("#vi-qr", { opacity: 1 }, tQ); M.sonido(tQ, "clic");
  // «o con la API oficial de Meta»: CRM › Conexiones
  const tM = w("api") - 0.2;
  aSF(tM); M.cargar("sf", tM - 0.05, 0.25);
  tl.set("#c1", { opacity: 1 }, tM); tl.set("#c0", { opacity: 0 }, tM + 0.05);
  W.resalte("#h-meta", w("oficial") - 0.1, w("active") - 0.1);
  // «y que active el modelo de IA con tu clave»: IA › Proveedores y claves
  const tK = w("modelo") - 0.2;
  M.cargar("sf", tK - 0.25, 0.25);
  tl.set("#c2", { opacity: 1 }, tK); tl.set("#c1", { opacity: 0 }, tK + 0.05);
  tl.set("#c2-s", { y: -SCR.clave }, 0);
  W.resalte("#h-clave", w("clave") - 0.25, w("hazlo") - 0.1);
  // «Hazlo sobre una base nueva»: el resumen de Claude
  aVS(w("hazlo") - 0.15);
  M.respuesta("#x9", w("hazlo") - 0.1);
  M.camL("cam", w("base") + 0.2, 1.3, 440, 660, 1.2);
});
