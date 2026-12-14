const DUR = 18.2333;
const PAL = [[0.107, 0.487, "Abrimos"], [0.487, 0.787, "Claude"], [0.787, 1.067, "Code"], [1.067, 1.247, "y"], [1.247, 1.447, "le"], [1.447, 1.867, "pedimos:"], [2.127, 2.507, "«Instala"], [2.507, 2.727, "este"], [2.727, 3.087, "proyecto"], [3.087, 3.327, "con"], [3.327, 3.647, "Docker,"], [3.907, 4.007, "con"], [4.007, 4.167, "la"], [4.167, 4.387, "empresa"], [4.387, 4.587, "de"], [4.587, 4.907, "ejemplo,"], [5.207, 5.347, "el"], [5.347, 5.767, "simulador"], [5.767, 5.927, "de"], [5.927, 6.227, "WhatsApp"], [6.227, 6.507, "y"], [6.507, 6.687, "el"], [6.687, 7.267, "transcriptor"], [7.267, 7.407, "de"], [7.407, 7.707, "notas"], [7.707, 7.847, "de"], [7.847, 8.007, "voz»."], [8.307, 8.527, "Ese"], [8.527, 8.827, "último"], [8.827, 9.127, "detalle"], [9.127, 9.327, "es"], [9.327, 9.827, "importante,"], [9.827, 10.127, "porque"], [10.127, 10.207, "es"], [10.207, 10.367, "el"], [10.367, 10.587, "que"], [10.587, 10.947, "convierte"], [10.947, 11.227, "el"], [11.227, 11.427, "audio"], [11.427, 11.627, "del"], [11.627, 12.067, "maestro"], [12.067, 12.367, "en"], [12.367, 12.527, "un"], [12.527, 13.067, "presupuesto."], [13.067, 13.607, "Claude"], [13.607, 14.047, "revisa"], [14.047, 14.367, "todo"], [14.367, 14.527, "lo"], [14.527, 14.607, "que"], [14.607, 14.747, "hace"], [14.747, 15.167, "falta,"], [15.367, 15.547, "lo"], [15.547, 15.967, "levanta"], [15.967, 16.127, "y,"], [16.127, 16.347, "si"], [16.347, 16.547, "algo"], [16.547, 16.767, "no"], [16.767, 17.147, "arranca,"], [17.147, 17.407, "lo"], [17.407, 17.787, "arregla."], [17.907, 18.067, "Ya"], [18.067, 18.167, "en"], [18.167, 18.327, "el"]];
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
  // «Abrimos Claude Code y le pedimos: «Instala este proyecto con Docker, con la empresa de ejemplo, el simulador de
  //  WhatsApp y el transcriptor de notas de voz». Ese último detalle es importante, porque es el que convierte el audio
  //  del maestro en un presupuesto. Claude revisa todo lo que hace falta, lo levanta y, si algo no arranca, lo arregla.
  //  Ya en el…»
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5], l1: ["#rd-l1", 0, 0], l2: ["#rd-l2", 0, 0] });
  const LH = m.l2.y - m.l1.y;
  W.rotulo("#rot", 0.3, 4.3);
  // «Abrimos Claude Code»: la terminal integrada y claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.02, m.tg, 0.35);
  const tOpen = 0.4;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex", height: "330px" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.35, 0.05);
  M.enter(fc + 0.08); M.off("#zk", fc + 0.08);
  const tBan = Math.max(fc + 0.1, w("Code") - 0.1);
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // el pedido, al ritmo de la voz
  const tP = w("Instala") - 0.1;
  M.off("#in-vacio", tP - 0.05); M.on("#in-tx", tP - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", tP, (wf("voz") - 0.15 - tP) / largo);
  const tE = fp + 0.15;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, w("arregla") + 0.2);
  // «Ese último detalle es importante…»: lee el README; en el editor baja al párrafo del transcriptor y se resalta
  M.lineas(["#r1"], w("Ese") - 0.1);
  M.clase("#r1-d", w("Ese") + 0.3, "dot ok"); M.on("#r1-r", w("Ese") + 0.3);
  const oT = (n) => document.querySelector("#rd-l" + n).offsetTop;
  tl.to("#rd-code", { y: -(oT(119) - 4), duration: 1.0, ease: "sine.inOut" }, w("Ese") + 0.1);
  tl.set("#rd-box", { top: oT(122) - 3, left: 26, width: 590, height: oT(126) - oT(122) + 6, borderColor: "rgba(10,132,255,.85)", backgroundColor: "rgba(10,132,255,.06)", borderRadius: 6 }, 0);
  W.resalte("#rd-box", w("convierte") - 0.2, w("revisa"));
  M.respuesta("#x1", w("presupuesto") - 0.1);
  // «Claude revisa todo lo que hace falta»: Docker
  M.on("#b0", w("revisa") - 0.05);
  M.clase("#b0-d", w("todo") + 0.2, "dot ok"); M.on("#b0-r", w("todo") + 0.2);
  // «lo levanta»: el instalador
  M.on("#b1", w("falta") - 0.1);
  M.off("#sp-a", w("levanta") - 0.3); M.on("#sp-b", w("levanta") - 0.3, "inline");
  M.clase("#b1-d", w("levanta") + 0.1, "dot ok"); M.on("#b1-r", w("levanta") + 0.1);
  tl.to("#v-panel", { height: "470px", duration: 0.5, ease: "power2.inOut" }, w("levanta"));
  // «si algo no arranca»: el transcriptor no arrancó
  M.on("#b2", w("si", 1) - 0.15);
  const tErr = w("arranca") - 0.1;
  M.clase("#b2-d", tErr, "dot err"); M.on("#b2-r", tErr); M.error(tErr);
  // «lo arregla»: lo reinicia, queda en marcha y el resumen con las direcciones
  M.respuesta("#x2", w("arranca") + 0.3);
  M.on("#b3", w("arregla") - 0.1);
  const tOk = w("arregla") + 0.25;
  M.clase("#b3-d", tOk, "dot ok"); M.on("#b3-r", tOk);
  M.off("#t-spin", tOk + 0.2);
  M.respuesta("#x3", tOk + 0.2); M.exito(tOk + 0.2);
  // el resumen, a tamaño de lectura
  W.zoom(tOk - 0.1, 1.35, { x: 980, y: 700 }, 0.7);
});
