const VOZ0 = 0, DUR = 8.7667;
const PAL = [[0.287, 0.767, "Segundo,"], [1.107, 1.527, "configuramos"], [1.527, 1.807, "nuestro"], [1.807, 2.147, "agente"], [2.147, 2.307, "de"], [2.307, 2.787, "inteligencia"], [2.787, 3.267, "artificial"], [3.267, 3.567, "para"], [3.567, 3.807, "que"], [3.807, 4.067, "conozca"], [4.067, 4.747, "negocio,"], [5.027, 5.327, "entienda"], [5.327, 5.547, "los"], [5.547, 5.987, "servicios"], [5.987, 6.267, "y"], [6.267, 6.527, "tenga"], [6.527, 7.067, "instrucciones"], [7.067, 7.347, "para"], [7.347, 7.687, "atender"], [7.687, 7.827, "a"], [7.827, 8.107, "nuestros"], [8.107, 9.847, "clientes."]];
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

Motor.iniciar("escena", (M) => {
  // Segundo(0) configuramos(1) nuestro(2) agente(3) de(4) inteligencia(5) artificial(6) para(7) que(8) conozca(9) negocio(10)
  // entienda(11) los(12) servicios(13) y(14) tenga(15) instrucciones(16) para(17) atender(18) a(19) nuestros(20) clientes(21)
  const A = AY(M), W = V3(M), { tl } = M;
  // la sesión de Claude Code tal como terminó en el paso 4 (todo a la vista, sin el cursor de escritura)
  document.querySelectorAll("#flow .h").forEach((e) => { if (!["t-spin", "in-tx"].includes(e.id)) e.classList.remove("h"); });
  document.querySelectorAll("#flow .dot.run").forEach((e) => (e.className = "dot ok"));
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  // «Segundo»: a Safari, al panel ya personalizado → Inteligencia artificial › Comportamiento
  const tS = t(0) + 0.35;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  W.rotulo("#rot", tS + 0.3, tS + 4.3);
  M.curIn("cur", tS + 0.4, P(1250, 420));
  // «configuramos nuestro agente de inteligencia artificial»: Luz, su tono y su identidad
  W.resalte("#h1", t(3) - 0.1, t(8));
  M.curTo("cur", t(5), P(1000, 470), 0.9);
  // «para que conozca el negocio»
  M.curTo("cur", t(8) - 0.2, P(530, 282), 0.8);
  M.clic("cur", t(10) - 0.25);
  A.capa("#c2", t(10) - 0.1, "#c1");
  // «entienda los servicios y tenga instrucciones para atender a nuestros clientes»: lo que Luz sabe
  M.curTo("cur", t(11) + 0.1, P(530, 326), 0.6);
  M.clic("cur", t(13) - 0.2);
  A.capa("#c3", t(13) - 0.05, "#c2");
  M.curTo("cur", t(16), P(1200, 700), 1.0);
});
