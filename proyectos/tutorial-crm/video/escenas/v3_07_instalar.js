const VOZ0 = 0, DUR = 15.1333;
const PAL = [[0.0, 0.26, "y"], [0.26, 0.88, "ejecutamos"], [0.88, 1.2, "Cloud"], [1.2, 1.56, "Code."], [1.9, 2.22, "Aquí"], [2.22, 2.34, "es"], [2.34, 2.58, "donde"], [2.58, 2.84, "empieza"], [2.84, 3.06, "la"], [3.06, 3.42, "magia."], [3.54, 3.74, "Le"], [3.74, 4.02, "pedimos"], [4.02, 4.22, "que"], [4.22, 4.42, "lea"], [4.42, 4.58, "el"], [4.58, 4.98, "proyecto,"], [5.48, 5.64, "instale"], [5.64, 5.88, "las"], [5.88, 6.48, "dependencias"], [6.48, 6.76, "y"], [6.76, 7.1, "ponga"], [7.1, 7.22, "a"], [7.22, 7.6, "funcionar"], [7.6, 7.9, "el"], [7.9, 8.46, "CRM"], [8.46, 9.08, "utilizando"], [9.08, 9.48, "Docker."], [9.8, 10.14, "Cloud"], [10.14, 10.6, "analiza"], [10.6, 10.84, "el"], [10.84, 11.12, "código,"], [11.12, 11.88, "identifica"], [11.88, 12.14, "los"], [12.14, 12.7, "requisitos"], [12.7, 12.86, "y"], [12.86, 13.04, "nos"], [13.04, 13.32, "ayuda"], [13.32, 13.5, "a"], [13.5, 13.76, "resolver"], [13.76, 14.06, "los"], [14.06, 14.36, "errores"], [14.36, 14.58, "de"], [14.58, 15.18, "instalación."]];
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
  // y(0) ejecutamos(1) Claude(2) Code(3) Aquí(4) … magia(9) Le(10) pedimos(11) … Docker(26) Claude(27) analiza(28) el(29)
  // código(30) identifica(31) los(32) requisitos(33) y(34) nos(35) ayuda(36) a(37) resolver(38) los(39) errores(40) de(41) instalación(42)
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  W.rotulo("#rot", 0.4, 4.4);
  // «y ejecutamos Claude Code»: abre la terminal integrada, la maximiza y arranca claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.05, m.tg, 0.5);
  const tOpen = 0.6;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  // vista natural: README arriba y la terminal abajo a media altura mientras hay poco texto
  tl.set("#v-panel", { height: "318px" }, tOpen + 0.05);
  M.fout("#cur", tOpen + 0.35, 0.2);
  const tMax = 99;
  const fc = M.type("#tw-cl", tOpen + 0.45, 0.06);
  M.enter(fc + 0.1);
  M.off("#zk", fc + 0.1);
  const tBan = fc + 0.12;
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // «Le pedimos que lea el proyecto, instale las dependencias y ponga a funcionar el CRM utilizando Docker»
  M.off("#in-vacio", t(10) - 0.2); M.on("#in-tx", t(10) - 0.2);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t(10) - 0.15, (t(26) - 0.1 - t(10)) / largo);
  const tE = fp + 0.25;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, t(42) + 0.3);
  // «Claude analiza el código, identifica los requisitos»
  const tR = Math.max(tE + 0.35, t(27));
  M.lineas(["#r1"], tR);
  M.clase("#r1-d", tR + 0.5, "dot ok"); M.on("#r1-r", tR + 0.5);
  M.respuesta("#x1", t(31));
  M.on("#b1", t(34) - 0.2);
  M.off("#sp-a", t(34)); M.on("#sp-b", t(34), "inline");
  // «y nos ayuda a resolver los errores de instalación»: falla la red de Docker → subred propia → en marcha
  const tErr = t(36) - 0.1;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.respuesta("#x2", t(38) - 0.1);
  M.on("#b2", t(40) - 0.2);
  const tOk = t(42) - 0.05;
  M.off("#t-spin", tOk);
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
});
