const DUR = 7.5333;
const PAL = [[0.073, 0.333, "Cuando"], [0.333, 0.613, "estés"], [0.613, 1.093, "conforme,"], [1.093, 1.293, "le"], [1.293, 1.493, "pides"], [1.493, 1.753, "que"], [1.753, 1.993, "conecte"], [1.993, 2.153, "tu"], [2.153, 2.493, "WhatsApp"], [2.493, 2.833, "real"], [2.833, 3.133, "y"], [3.133, 3.313, "la"], [3.313, 3.593, "clave"], [3.593, 3.793, "del"], [3.793, 4.073, "modelo"], [4.073, 4.353, "de"], [4.353, 4.733, "IA."], [4.813, 5.193, "Mejor"], [5.193, 5.393, "sobre"], [5.393, 5.573, "una"], [5.573, 5.793, "base"], [5.793, 6.233, "limpia,"], [6.353, 6.473, "sin"], [6.473, 6.673, "los"], [6.673, 6.853, "datos"], [6.853, 7.053, "de"], [7.053, 7.373, "ejemplo."]];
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
  // «Cuando estés conforme, le pides que conecte tu WhatsApp real y la clave del modelo de IA. Mejor sobre una base
  //  limpia, sin los datos de ejemplo.»
  const A = AY(M), W = V3(M), { tl } = M;
  
// lo ya hecho de la sesión: visible, con sus puntos en verde (el error del transcriptor queda en rojo)
document.querySelectorAll(".prev .h").forEach((e) => e.classList.remove("h"));
document.querySelectorAll(".prev .dot.run").forEach((e) => (e.className = "dot ok"));
{ const e = document.querySelector(".prev #i-b2-d"); if (e) e.className = "dot err"; }

  tl.set("#v-panel", { height: "330px" }, 0);
  tl.set("#c0-s", { y: -1450 }, 0);
  M.ocultar("#cur", 0);
  // a VS Code: el pedido
  // estado inicial explícito: los fromTo posteriores sobre las mismas ventanas se pintan al construirse
  tl.set("#sf-app", { opacity: 1, scale: 1 }, 0); tl.set("#a-vs", { opacity: 0 }, 0);
  M.cambiarApp(0.05, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", 0.3, 4.2);
  M.off("#in-vacio", 0.3); M.on("#in-tx", 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", 0.35, (w("conecte") - 0.2 - 0.35) / largo);
  const tE = fp + 0.1;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-conectar", tE);
  M.spin("sp", tE + 0.05, w("Mejor") + 0.1);
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  // «tu WhatsApp real»: Evolution crea la instancia y el QR real se abre grande en el editor
  paso("c-b1", tE + 0.08, 0.2);
  paso("c-b2", tE + 0.3, 0.2);
  const tQ = Math.max(tE + 0.5, w("WhatsApp") - 0.15);
  tl.set("#tb-qr", { display: "" }, tQ);
  tl.set("#tb-svg", { className: "v-tab prev" }, tQ);
  tl.set("#iq", { display: "block" }, tQ);
  tl.fromTo("#iq img", { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power2.out" }, tQ);
  M.respuesta("#c-x0", tQ + 0.25);
  // el QR, grande: acerca el editor y vuelve al cambiar de app
  const iqEl = document.querySelector("#iq"); iqEl.style.display = "block";
  const qr = document.querySelector("#iq img").getBoundingClientRect(); iqEl.style.display = "none";
  W.zoom(tQ + 0.05, 1.4, { x: (qr.left + qr.width / 2) / 1.25, y: (qr.top + qr.height / 2) / 1.25 }, 0.5);
  // «y la clave del modelo de IA»: Safari, Inteligencia artificial › Modelo y claves, con DeepSeek elegido
  const tS = w("clave") - 0.3;
  W.plano(tS - 0.1, 0.4);
  A.capa("#c1", tS - 0.05, "#c0");
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  const pg = A.pagina("sf");
  M.curIn("cur", tS + 0.1, { x: pg.x + 1150, y: pg.y + 720 });
  M.curTo("cur", tS + 0.15, { x: pg.x + 1240, y: pg.y + 604 }, 0.6);
  W.resalte("#hm1", tS + 0.2, null);
  // «Mejor sobre una base limpia, sin los datos de ejemplo»: Claude lo recomienda y deja la clave en .env, enmascarada
  const tV = w("Mejor") - 0.15;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  M.fout("#cur", tV, 0.15);
  M.respuesta("#c-x1", tV + 0.25);
  paso("c-e1", w("sin") + 0.1, 0.3);
  M.respuesta("#c-x2", Math.min(w("ejemplo") + 0.3, DUR - 0.5));
});
