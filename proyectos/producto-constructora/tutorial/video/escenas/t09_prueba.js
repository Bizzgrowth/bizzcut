const DUR = 16.5333;
const PAL = [[0.093, 0.213, "Ahora"], [0.213, 0.453, "lo"], [0.453, 0.833, "probamos"], [0.833, 1.013, "como"], [1.013, 1.153, "lo"], [1.153, 1.313, "haría"], [1.313, 1.473, "tu"], [1.473, 1.993, "maestro:"], [2.173, 2.293, "desde"], [2.293, 2.473, "el"], [2.473, 2.933, "simulador"], [2.933, 3.373, "mandamos"], [3.373, 3.573, "una"], [3.573, 3.813, "nota"], [3.813, 4.033, "de"], [4.033, 4.273, "voz,"], [4.653, 4.753, "«Sala"], [4.753, 4.973, "de"], [5.013, 5.356, "cuatro"], [5.396, 5.567, "por"], [5.607, 5.893, "cinco,"], [5.933, 6.273, "muros"], [6.273, 6.433, "y"], [6.433, 6.733, "techo,"], [6.913, 7.013, "hay"], [7.013, 7.133, "que"], [7.133, 7.493, "resanar"], [7.493, 7.673, "una"], [7.673, 8.113, "pared…»."], [8.353, 8.493, "El"], [8.493, 8.733, "sistema"], [8.733, 9.013, "la"], [9.013, 9.473, "transcribe,"], [9.813, 9.953, "arma"], [9.953, 10.133, "el"], [10.133, 10.573, "presupuesto"], [10.573, 10.793, "con"], [10.793, 11.033, "tus"], [11.033, 11.353, "precios"], [11.353, 11.693, "y"], [11.693, 11.973, "pregunta"], [11.973, 12.173, "lo"], [12.173, 12.353, "que"], [12.353, 12.593, "falta."], [12.953, 13.313, "Escribes"], [13.313, 13.953, "«Aprobar»"], [13.953, 14.213, "y"], [14.213, 14.453, "sale"], [14.453, 14.693, "el"], [14.693, 14.993, "PDF"], [14.993, 15.313, "con"], [15.313, 15.413, "tu"], [15.413, 15.673, "logo."], [15.913, 16.113, "Para"], [16.113, 16.233, "el"], [16.113, 16.453, "agente"], [16.453, 16.633, "que"]];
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
  // «Ahora lo probamos como lo haría tu maestro: desde el simulador mandamos una nota de voz, «Sala de cuatro por cinco,
  //  muros y techo, hay que resanar una pared…». El sistema la transcribe, arma el presupuesto con tus precios y pregunta
  //  lo que falta. Escribes «Aprobar» y sale el PDF con tu logo. Para el agente que…»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const POS = {"wilson": [230, 412], "clip": [464, 750], "nota": [585, 618], "audio": [1294, 182], "texto": [520, 741], "doc": [560, 642], "entendi": [490, 206, 645, 72], "precios": [490, 355, 645, 275], "preguntas": [492, 530, 520, 92], "caja": [506, 731]};
  const P = (k, dx = 0, dy = 0) => ({ x: pg.x + POS[k][0] + dx, y: pg.y + POS[k][1] + dy });
  // «Ahora lo probamos»: el simulador en Safari
  M.curIn("cur", 0, { x: pg.x + 760, y: pg.y + 400 });
  M.curTo("cur", 0.05, { x: pg.x + 520, y: pg.y - 30 }, 0.4);
  M.clic("cur", 0.45);
  const nv = M.navegar("sf", 0.5, "localhost:4301", { dominio: "localhost", velocidad: 0.035, carga: 0.5 });
  A.capa("#s0", nv.cambio, "#p0");
  W.rotulo("#rot", nv.cambio + 0.1, 4.6);
  // «tu maestro»: el chat de Wilson Rincón
  M.curTo("cur", nv.cambio + 0.05, P("wilson"), 0.45);
  const tW = Math.max(nv.cambio + 0.55, w("maestro"));
  M.clic("cur", tW);
  A.capa("#s1", tW + 0.08, "#s0");
  // «mandamos una nota de voz»: clip → la nota de voz de la sala
  M.curTo("cur", tW + 0.2, P("clip"), 0.45);
  const tC = Math.max(tW + 0.7, w("simulador"));
  M.clic("cur", tC);
  A.capa("#s1b", tC + 0.08, "#s1");
  M.curTo("cur", tC + 0.25, P("nota"), 0.45);
  const tN = Math.max(tC + 0.75, w("voz", 1));
  M.clic("cur", tN);
  A.capa("#s2", tN + 0.1, "#s1b");
  M.sonido(tN + 0.1, "enviar");
  M.curTo("cur", tN + 0.3, P("audio", 60, 70), 0.6);
  // «Sala de cuatro por cinco…»: acercamiento lento a la nota de voz enviada
  // (sin cortar la lista de clientes: el borde izquierdo del zoom queda en el chat)
  M.camL("cam", w("Sala") - 0.3, 1.4, pg.x + 455, pg.y + 250, 2.2);
  W.plano(wf("pared") - 0.2, 0.8);
  // «El sistema la transcribe, arma el presupuesto con tus precios»
  const tR = w("sistema") - 0.1;
  A.capa("#s3a", tR, "#s2");
  M.sonido(tR, "recibir");
  W.resalte("#hen", w("transcribe") - 0.2, w("precios") - 0.5);
  W.resalte("#hpr", w("precios") - 0.3, w("pregunta") - 0.2);
  // «y pregunta lo que falta»
  A.capa("#s3", w("pregunta") - 0.1, "#s3a");
  W.resalte("#hpq", w("pregunta") + 0.15, w("Escribes") - 0.35);
  // la respuesta del maestro y el borrador ajustado
  A.capa("#s5", w("Escribes") - 0.3, "#s3");
  // «Escribes «Aprobar»»
  M.curTo("cur", w("Escribes") - 0.35, P("texto", 90, 8), 0.3);
  M.clic("cur", w("Escribes") - 0.02);
  tl.set("#tk", { opacity: 1 }, w("Escribes"));
  const fA = M.type("#tw-ap", w("Escribes") + 0.05, Math.max(0.04, (wf("Aprobar") - 0.15 - w("Escribes")) / 7));
  const tE = fA + 0.12;
  M.enter(tE);
  tl.set("#tk", { opacity: 0 }, tE + 0.02);
  A.capa("#s6", tE + 0.02, "#s5");
  M.sonido(tE + 0.05, "enviar");
  // «y sale el PDF»: llega el presupuesto con su PDF; clic en el documento
  const tP = Math.max(tE + 0.4, w("sale") - 0.15);
  A.capa("#s7", tP, "#s6");
  M.sonido(tP, "recibir");
  M.curTo("cur", tP + 0.05, P("doc"), 0.4);
  const tD = Math.max(tP + 0.5, w("PDF") - 0.1);
  M.clic("cur", tD);
  M.cargar("sf", tD + 0.05, 0.3);
  tl.to("#pdf", { opacity: 1, duration: 0.3 }, tD + 0.25);
  M.fout("#cur", tD + 0.3, 0.2);
  // «con tu logo»
  W.resalte("#hpdf", w("logo") - 0.2, null);
  W.zoom(w("logo") - 0.1, 1.3, { x: pg.x + 600, y: pg.y + 260 }, DUR - w("logo") - 0.1);
});
