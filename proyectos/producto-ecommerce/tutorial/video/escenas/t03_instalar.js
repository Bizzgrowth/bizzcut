const VOZ0 = 0, DUR = 20.0333;
const PAL = [[0.127, 0.327, "Ahí"], [0.327, 0.707, "mismo"], [0.707, 1.187, "abrimos"], [1.187, 1.527, "Claude"], [1.527, 1.767, "Code"], [1.767, 1.947, "y"], [1.947, 2.167, "le"], [2.167, 2.527, "decimos"], [2.527, 2.807, "qué"], [2.807, 3.227, "queremos:"], [3.627, 3.847, "«Instala"], [3.847, 4.047, "este"], [4.047, 4.407, "proyecto"], [4.407, 4.687, "con"], [4.687, 5.007, "Docker,"], [5.267, 5.447, "carga"], [5.447, 5.647, "la"], [5.647, 5.907, "tienda"], [5.907, 6.127, "de"], [6.127, 6.387, "ejemplo"], [6.387, 6.707, "y"], [6.707, 7.127, "avísame"], [7.127, 7.387, "cuando"], [7.387, 7.587, "esté"], [7.587, 8.087, "listo»."], [8.087, 8.527, "Mientras"], [8.527, 8.787, "Claude"], [8.787, 9.447, "trabaja,"], [9.567, 9.827, "revisa"], [9.827, 10.107, "qué"], [10.107, 10.487, "necesita"], [10.487, 10.707, "el"], [10.707, 11.127, "proyecto,"], [11.367, 11.707, "levanta"], [11.707, 11.887, "el"], [11.887, 12.147, "panel,"], [12.387, 12.527, "el"], [12.527, 12.927, "agente"], [12.927, 13.107, "y"], [13.107, 13.247, "la"], [13.247, 13.607, "bandeja"], [13.607, 13.807, "del"], [13.807, 14.127, "equipo,"], [14.127, 14.427, "y"], [14.427, 14.587, "si"], [14.587, 14.887, "algo"], [14.887, 15.227, "falla,"], [15.347, 15.527, "lo"], [15.527, 15.887, "corrige"], [15.887, 16.247, "él"], [16.247, 16.567, "mismo."], [16.687, 16.927, "Cuando"], [16.927, 17.467, "termina,"], [17.607, 17.687, "nos"], [17.687, 17.867, "deja"], [17.867, 18.067, "el"], [18.067, 18.367, "enlace"], [18.367, 18.567, "del"], [18.567, 18.867, "panel"], [18.867, 19.067, "y"], [19.067, 19.327, "las"], [19.327, 19.907, "contraseñas."]];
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
  // Ahí mismo abrimos Claude Code y le decimos qué queremos: «Instala este proyecto con Docker, carga la tienda de ejemplo
  // y avísame cuando esté listo». Mientras Claude trabaja, revisa qué necesita el proyecto, levanta el panel, el agente y
  // la bandeja del equipo, y si algo falla, lo corrige él mismo. Cuando termina, nos deja el enlace del panel y las contraseñas.
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  W.rotulo("#rot", 0.3, w("Mientras"));
  // «Ahí mismo abrimos Claude Code»: abre la terminal integrada y arranca claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.05, m.tg, 0.4);
  const tOpen = w("abrimos") - 0.2;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex", height: "318px" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.3, 0.06);
  M.enter(fc + 0.08);
  M.off("#zk", fc + 0.08);
  const tBan = fc + 0.1;
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // el pedido, al ritmo de la voz
  M.off("#in-vacio", w("Instala") - 0.15); M.on("#in-tx", w("Instala") - 0.15);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", w("Instala") - 0.1, (wf("listo") - 0.05 - w("Instala")) / largo);
  const tE = fp + 0.2;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, w("termina") + 0.9);
  tl.to("#v-panel", { height: "520px", duration: 0.6, ease: "power2.inOut" }, tE + 0.1);
  // «revisa qué necesita el proyecto»
  M.lineas(["#r1"], w("revisa") - 0.1);
  M.clase("#r1-d", w("revisa") + 0.35, "dot ok"); M.on("#r1-r", w("revisa") + 0.35);
  M.respuesta("#x1", w("proyecto", 2) - 0.05);
  // «levanta el panel, el agente y la bandeja del equipo»
  M.on("#b1", w("levanta") - 0.05);
  M.off("#sp-a", w("levanta")); M.on("#sp-b", w("levanta"), "inline");
  // «y si algo falla, lo corrige él mismo»
  const tErr = w("falla") - 0.05;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.respuesta("#x2", w("corrige") - 0.1);
  M.on("#b2", w("mismo", 2) - 0.05);
  // «Cuando termina»: en marcha y con la tienda de ejemplo cargada
  const tOk = w("Cuando", 2) - 0.05;
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
  M.on("#b3", tOk + 0.3);
  M.off("#sp-b", tOk + 0.3); M.on("#sp-c", tOk + 0.3, "inline");
  M.clase("#b3-d", w("termina") + 0.55, "dot ok"); M.on("#b3-r", w("termina") + 0.55);
  M.off("#t-spin", w("termina") + 0.9);
  // «nos deja el enlace del panel y las contraseñas»
  M.respuesta("#x3", w("deja") - 0.05);
  // acercamiento al resumen: el borde izquierdo es el del panel (la barra lateral queda fuera entera, sin cortar rótulos)
  const pn = { x: 425 };   // borde izquierdo del panel (lógico), medido en la foto
  const sZ = 1536 / (1536 - pn.x + 4);
  M.camL("cam", w("enlace") - 0.25, sZ, pn.x - 2 + 36 / (1.25 * sZ), 700, 1.1);
});
