const VOZ0 = 0, DUR = 19.7667;
const PAL = [[0.16, 0.44, "Ahora,"], [0.44, 0.66, "a"], [0.66, 0.8, "lo"], [0.8, 0.96, "que"], [0.96, 1.42, "vinimos:"], [1.76, 2.32, "convertirla"], [2.32, 2.58, "en"], [2.58, 2.8, "otra"], [2.8, 3.28, "tienda."], [3.42, 3.76, "Digamos"], [3.76, 3.92, "que"], [3.92, 4.18, "vendes"], [4.18, 4.6, "zapatos"], [4.6, 4.76, "y"], [4.76, 4.86, "tu"], [4.86, 5.26, "negocio"], [5.26, 5.44, "se"], [5.44, 5.7, "llama"], [5.7, 6.32, "Calzado"], [6.32, 6.7, "Rivera."], [6.92, 7.1, "Le"], [7.1, 7.46, "pedimos"], [7.46, 7.74, "a"], [7.74, 7.94, "Claude:"], [8.12, 8.38, "«Cambia"], [8.38, 8.58, "la"], [8.58, 8.86, "marca"], [8.86, 9.06, "a"], [9.06, 9.54, "Calzado"], [9.54, 9.9, "Rivera,"], [9.9, 10.26, "con"], [10.26, 10.56, "este"], [10.56, 10.82, "logo"], [10.82, 11.18, "y"], [11.18, 11.42, "estos"], [11.42, 11.86, "colores."], [12.06, 12.26, "Las"], [12.26, 12.58, "tallas"], [12.58, 12.74, "van"], [12.74, 12.94, "del"], [12.94, 13.127, "treinta"], [13.127, 13.313, "y"], [13.313, 13.5, "cinco"], [13.5, 13.64, "al"], [13.64, 13.86, "cuarenta"], [13.86, 14.08, "y"], [14.08, 14.3, "dos,"], [14.3, 14.76, "sin"], [14.76, 15.12, "colores"], [15.12, 15.32, "de"], [15.32, 15.56, "ropa»."], [15.82, 15.86, "En"], [15.86, 16.02, "un"], [16.02, 16.16, "par"], [16.16, 16.32, "de"], [16.32, 16.62, "minutos"], [16.62, 16.88, "el"], [16.88, 17.16, "panel"], [17.16, 17.46, "ya"], [17.46, 17.66, "tiene"], [17.66, 17.88, "tu"], [17.88, 18.2, "nombre,"], [18.42, 18.58, "tu"], [18.58, 18.78, "logo"], [18.78, 19.02, "y"], [19.02, 19.24, "tus"], [19.24, 19.7, "tallas."]];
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
  // Ahora, a lo que vinimos: convertirla en otra tienda. Digamos que vendes zapatos y tu negocio se llama Calzado Rivera.
  // Le pedimos a Claude: «Cambia la marca a Calzado Rivera, con este logo y estos colores. Las tallas van del treinta y
  // cinco al cuarenta y dos, sin colores de ropa». En un par de minutos el panel ya tiene tu nombre, tu logo y tus tallas.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // «convertirla en otra tienda»: de Safari (Nativa Moda) a VS Code, con el logo de la marca abierto
  const tV = w("vinimos") + 0.25;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.4, w("Cambia"));
  // «tu negocio se llama Calzado Rivera»: el logo, de cerca
  // de cerca, sin cortar el explorador: el borde izquierdo del plano es el del editor
  const lg = M.medir({ p: ["#lg img", 0.5, 0.5], ed: ["#lg", 0, 0.5] });
  const sL = 1.42;
  M.camL("cam", w("Digamos") - 0.1, sL, lg.ed.x + 4 + 36 / (1.25 * sL), lg.p.y, 1.3);
  M.camReset("cam", w("Le") - 0.2, 1.0);
  // el pedido, al ritmo de la voz
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("Cambia") - 0.15;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (wf("ropa") - 0.05 - t0) / largo);
  const e1 = f1 + 0.12;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, w("panel") + 0.4);
  const paso = (id, tt, d = 0.22) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  // «En un par de minutos…»: los archivos que cambia de verdad
  paso("r1", e1 + 0.1, 0.15);
  paso("e1", Math.max(e1 + 0.22, w("par") + 0.0), 0.18);
  paso("e2", w("minutos") + 0.0, 0.18);
  paso("e3", w("el", 1) - 0.05, 0.15);
  paso("w1", w("el", 1) + 0.12, 0.15);
  paso("b1", w("panel") + 0.0, 0.2);
  M.off("#t-spin", w("panel") + 0.25);
  M.respuesta("#x1", w("panel") + 0.25); M.exito(w("panel") + 0.25);
  // «el panel ya tiene tu nombre, tu logo…»: el inicio de sesión de Calzado Rivera → Inicio con su día
  const A = AY(M), pg = A.pagina("sf");
  const Q = (k) => ({ x: pg.x + POS[k][0] + POS[k][2] / 2, y: pg.y + POS[k][1] + POS[k][3] / 2 });
  const tS = w("nombre") - 0.25;
  A.volverApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  tl.set("#n0", { opacity: 0 }, tS); tl.set("#r1", { opacity: 1 }, tS);
  tl.set("#sf-addr .sf-fav img", { attr: { src: "assets/fav-rivera.svg" } }, tS);
  const entrar = { x: pg.x + 791 + 300, y: pg.y + 527 + 35 };
  M.curIn("cur", tS + 0.2, { x: entrar.x + 120, y: entrar.y + 150 });
  M.curTo("cur", tS + 0.22, entrar, 0.35);
  const tE = w("logo", 2) - 0.25;
  M.clic("cur", tE);
  M.cargar("sf", tE + 0.05, 0.25);
  A.capa("#r2", tE + 0.12, "#r1");
  // «y tus tallas»: Calzado e inventario › Tallas y colores, las tallas 35 a 42 de cada referencia
  M.curTo("cur", tE + 0.15, { x: pg.x + 170, y: pg.y + 402 }, 0.35);
  const tT = w("tallas", 2) - 0.25;
  M.clic("cur", tT);
  A.capa("#r3", tT + 0.1, "#r2");
  W.scroll("#r3-s", tT + 0.2, 380 * 1.25, 0.45);            // del título «(35 a 42)» a la columna de tallas
  M.curTo("cur", tT + 0.15, { x: pg.x + 1250, y: pg.y + 640 }, 0.4);
  W.resalte("#hl-talla", tT + 0.55);
});
