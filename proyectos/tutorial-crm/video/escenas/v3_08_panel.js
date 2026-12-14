const VOZ0 = 0, DUR = 10.6;
const PAL = [[0.307, 0.387, "Una"], [0.387, 0.547, "vez"], [0.547, 0.847, "tenemos"], [0.847, 1.027, "el"], [1.027, 1.307, "sistema"], [1.307, 2.027, "funcionando,"], [2.327, 2.507, "entramos"], [2.507, 2.647, "al"], [2.647, 2.987, "panel."], [3.387, 3.547, "Aquí"], [3.547, 3.947, "podemos"], [3.947, 4.547, "visualizar"], [4.547, 4.747, "los"], [4.747, 5.127, "leads,"], [5.507, 5.987, "organizarlos"], [5.987, 6.227, "según"], [6.227, 6.407, "su"], [6.407, 6.687, "etapa"], [6.687, 7.227, "comercial,"], [7.607, 7.987, "gestionar"], [7.987, 8.687, "conversaciones"], [8.687, 9.007, "y"], [9.007, 9.547, "administrar"], [9.547, 9.747, "las"], [9.747, 9.947, "citas"], [9.947, 10.167, "del"], [10.167, 10.467, "equipo."]];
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
  // Una(0) vez(1) tenemos(2) el(3) sistema(4) funcionando(5) entramos(6) al(7) panel(8) Aquí(9) podemos(10) visualizar(11)
  // los(12) leads(13) organizarlos(14) según(15) su(16) etapa(17) comercial(18) gestionar(19) conversaciones(20) y(21)
  // administrar(22) las(23) citas(24) del(25) equipo(26)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.4, 4.4);
  // «Una vez tenemos el sistema funcionando»: localhost:3000 en Safari
  const nv = M.navegar("sf", 0.05, "localhost:3000", { dominio: "localhost", velocidad: 0.04, espera: 0.2, carga: 0.5 });
  tl.set("#c0", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  // «entramos al panel»: Safari autocompleta el usuario de prueba y se entra
  M.curIn("cur", nv.cambio + 0.05, P(1180, 230));
  M.curTo("cur", nv.cambio + 0.1, P(1080, 327), 0.45);
  M.clic("cur", nv.cambio + 0.55);
  tl.set("#c1", { opacity: 1 }, nv.cambio + 0.65);
  M.curTo("cur", nv.cambio + 0.7, P(1080, 557), 0.5);
  M.mano("cur", nv.cambio + 1.1);
  const tIn = Math.max(nv.cambio + 1.25, t(8) + 0.1);
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.45);
  A.capa("#c2", tIn + 0.4, ["#c0", "#c1"]);
  M.mano("cur", tIn + 0.4, false);
  // «Aquí podemos visualizar los leads»
  M.curTo("cur", t(10) - 0.2, P(93, 203), 0.8);
  M.clic("cur", t(13) - 0.25);
  A.capa("#c3", t(13) - 0.1, "#c2");
  // «organizarlos según su etapa comercial»
  M.curTo("cur", t(14), P(101, 243), 0.6);
  M.clic("cur", t(17) - 0.3);
  A.capa("#c4", t(17) - 0.15, "#c3");
  // «gestionar conversaciones»: las columnas del pipeline son la conversación de cada lead
  M.curTo("cur", t(18) + 0.3, P(900, 690), 0.9);
  // «y administrar las citas del equipo»
  M.curTo("cur", t(21), P(101, 325), 0.8);
  M.clic("cur", t(24) - 0.35);
  A.capa("#c5", t(24) - 0.2, "#c4");
});
