const VOZ0 = 0, DUR = 18.3333;
const PAL = [[0.153, 0.453, "Ahora"], [0.453, 0.653, "le"], [0.653, 0.793, "damos"], [0.793, 1.033, "el"], [1.033, 1.293, "trabajo"], [1.293, 1.453, "a"], [1.453, 1.733, "Claude"], [1.733, 2.093, "Code:"], [2.473, 2.753, "«Instala"], [2.753, 2.933, "este"], [2.933, 3.313, "proyecto"], [3.313, 3.573, "con"], [3.573, 3.893, "Docker,"], [4.113, 4.193, "con"], [4.193, 4.373, "la"], [4.373, 4.653, "clínica"], [4.653, 4.853, "de"], [4.853, 5.113, "ejemplo"], [5.113, 5.333, "y"], [5.333, 5.513, "su"], [5.513, 6.053, "asistente,"], [6.053, 6.313, "y"], [6.313, 6.513, "dime"], [6.513, 6.913, "cómo"], [6.913, 7.173, "entro"], [7.173, 7.353, "al"], [7.353, 7.633, "panel»."], [7.853, 8.133, "Claude"], [8.133, 8.393, "se"], [8.393, 8.753, "encarga"], [8.753, 9.073, "de"], [9.073, 9.273, "todo:"], [9.273, 9.833, "revisa"], [9.833, 10.033, "qué"], [10.033, 10.593, "necesita,"], [10.833, 11.133, "levanta"], [11.133, 11.353, "el"], [11.353, 11.953, "CRM,"], [12.113, 12.373, "la"], [12.373, 12.813, "asistente"], [12.813, 12.993, "y"], [12.993, 13.133, "la"], [13.133, 13.493, "bandeja"], [13.493, 13.693, "del"], [13.693, 14.013, "equipo,"], [14.013, 14.433, "y"], [14.433, 14.753, "resuelve"], [14.753, 14.933, "lo"], [14.933, 15.013, "que"], [15.013, 15.193, "se"], [15.193, 15.693, "atraviese."], [15.853, 16.033, "Al"], [16.033, 16.253, "final"], [16.253, 16.453, "nos"], [16.453, 16.593, "da"], [16.593, 16.773, "la"], [16.773, 17.153, "dirección"], [17.153, 17.333, "y"], [17.333, 17.573, "las"], [17.573, 18.153, "contraseñas."]];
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
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  W.rotulo("#rot", 0.3, 5.5);
  // «Ahora le damos el trabajo a Claude Code»: abre la terminal integrada y arranca claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.05, m.tg, 0.45);
  const tOpen = 0.55;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  tl.set("#v-panel", { height: "318px" }, tOpen + 0.05);
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.35, 0.05);
  M.enter(fc + 0.08); M.off("#zk", fc + 0.08);
  const tBan = fc + 0.1;
  M.on("#ban", tBan); M.on("#inw", tBan); M.sonido(tBan, "respuesta");
  // el pedido, escrito mientras la voz lo dice
  const tP = Math.max(tBan + 0.2, w("instala") - 0.1);
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", tP, (w("panel") + 0.35 - tP) / largo);
  const tE = Math.max(fp + 0.2, w("claude", 2) - 0.2);
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  tl.set("#v-panel", { height: "560px" }, tE);                         // más espacio para lo que hace Claude
  M.spin("sp", tE, w("contrasenas") + 0.2);
  // «revisa qué necesita»
  M.lineas(["#r1"], w("revisa") - 0.1);
  M.clase("#r1-d", w("revisa") + 0.3, "dot ok"); M.on("#r1-r", w("revisa") + 0.3);
  M.on("#b0", w("necesita"));
  M.clase("#b0-d", w("necesita") + 0.45, "dot ok"); M.on("#b0-r", w("necesita") + 0.45);
  // «levanta el CRM, la asistente y la bandeja del equipo»: el instalador falla por la red de Docker
  M.on("#b1", w("levanta"));
  M.off("#sp-a", w("levanta")); M.on("#sp-b", w("levanta"), "inline");
  const tErr = w("bandeja") - 0.1;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  // «y resuelve lo que se atraviese»
  M.respuesta("#x2", w("resuelve") - 0.15);
  M.on("#b2", w("atraviese"));
  const tOk = w("final") - 0.05;
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
  M.on("#b3", tOk + 0.15);
  M.clase("#b3-d", w("direccion") - 0.1, "dot ok"); M.on("#b3-r", w("direccion") - 0.1);
  // «Al final nos da la dirección y las contraseñas»
  M.off("#t-spin", w("contrasenas") + 0.2);
  M.respuesta("#x3", w("direccion") + 0.15);
  // acerca el resumen final para leer la dirección y dónde están las contraseñas
  M.camL("cam", w("direccion") - 0.3, 1.4, 448, 560, 1.0);   // borde izquierdo justo en el panel de la terminal
});
