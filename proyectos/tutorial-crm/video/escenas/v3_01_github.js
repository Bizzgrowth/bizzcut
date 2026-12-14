const VOZ0 = 0, DUR = 42.1;
const PAL = [[0.0, 0.18, "Y"], [0.18, 0.34, "si"], [0.34, 0.76, "pudieras"], [0.76, 1.08, "tener"], [1.08, 1.22, "tu"], [1.22, 1.8, "propio"], [1.8, 2.4, "CRM"], [2.4, 2.62, "con"], [2.62, 3.16, "inteligencia"], [3.16, 3.74, "artificial,"], [4.14, 4.24, "con"], [4.24, 4.48, "tu"], [4.48, 4.82, "marca,"], [5.0, 5.22, "tus"], [5.22, 5.68, "colores"], [5.68, 5.9, "y"], [5.9, 6.42, "funcionando"], [6.42, 6.62, "en"], [6.62, 6.84, "tu"], [6.84, 7.52, "computador"], [7.52, 7.9, "sin"], [7.9, 8.54, "construirlo"], [8.54, 8.76, "desde"], [8.76, 9.2, "cero,"], [9.4, 9.54, "hoy"], [9.54, 9.7, "te"], [9.7, 9.82, "voy"], [9.82, 9.9, "a"], [9.9, 10.26, "mostrar"], [10.26, 10.6, "cómo"], [10.6, 11.06, "hacerlo"], [11.06, 11.64, "utilizando"], [11.64, 11.8, "un"], [11.8, 12.18, "proyecto"], [12.18, 12.66, "open"], [12.66, 12.92, "source"], [12.92, 13.1, "de"], [13.1, 13.44, "GitHub"], [13.44, 13.78, "y"], [13.78, 14.1, "Cloud"], [14.1, 14.4, "Code."], [14.72, 14.96, "Este"], [14.96, 15.7, "CRM"], [15.7, 15.88, "está"], [15.88, 16.3, "pensado"], [16.3, 16.54, "para"], [16.54, 16.96, "negocios"], [16.96, 17.12, "que"], [17.12, 17.36, "venden"], [17.36, 17.58, "por"], [17.58, 18.08, "WhatsApp,"], [18.4, 18.76, "Instagram"], [18.76, 18.96, "y"], [18.96, 19.48, "Facebook,"], [19.82, 20.62, "inmobiliarias,"], [20.82, 21.38, "agencias,"], [21.76, 22.06, "clínicas,"], [22.46, 22.78, "academias"], [22.78, 23.0, "y"], [23.0, 23.22, "e"], [23.22, 23.58, "-commerce."], [23.92, 24.4, "Centraliza"], [24.4, 24.64, "tus"], [24.64, 25.08, "clientes"], [25.08, 25.92, "potenciales,"], [26.2, 26.84, "conversaciones,"], [27.2, 27.48, "citas"], [27.48, 27.7, "y"], [27.7, 28.18, "procesos"], [28.18, 28.78, "comerciales"], [28.78, 29.06, "en"], [29.06, 29.22, "un"], [29.22, 29.44, "solo"], [29.44, 29.7, "lugar."], [29.7, 30.02, "Y"], [30.02, 30.26, "lo"], [30.26, 30.54, "mejor,"], [30.8, 31.02, "puedes"], [31.02, 31.52, "integrar"], [31.52, 31.9, "agentes"], [31.9, 32.16, "de"], [32.16, 32.36, "IA"], [32.36, 32.62, "para"], [32.62, 33.22, "automatizar"], [33.22, 33.38, "la"], [33.38, 33.76, "atención"], [33.76, 34.02, "y"], [34.02, 34.46, "gestionar"], [34.46, 34.68, "tus"], [34.68, 35.0, "leads."], [35.38, 35.58, "Vamos"], [35.58, 35.92, "a"], [35.92, 37.22, "construirlo."], [37.4, 37.82, "Primero,"], [38.1, 38.22, "entramos"], [38.22, 38.38, "a"], [38.38, 38.8, "GitHub,"], [39.12, 39.34, "buscamos"], [39.34, 39.56, "el"], [39.56, 40.2, "repositorio"], [40.2, 40.46, "y"], [40.46, 40.82, "copiamos"], [40.82, 41.02, "su"], [41.02, 42.16, "dirección."]];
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
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const E = 1.25;
  M.ocultar("#cur", 0);
  // se carga github.com/Bizzgrowth/bizzgrowth-crm
  const nv = M.navegar("sf", 0.9, "github.com/Bizzgrowth/bizzgrowth-crm", { dominio: "github.com/Bizzgrowth/bizzgrowth-crm", velocidad: 0.045, carga: 0.8 });
  // pestaña nueva: campo vacío con el texto de ayuda de Safari; el favicon de GitHub aparece al cargar
  const ad = document.querySelector("#sf-addr"), ph = document.createElement("span");
  ph.id = "sf-ph"; ph.innerHTML = '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="#8a8a8e" stroke-width="1.8"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.4 10.4l4.2 4.2"/></svg> Buscar o introducir nombre del sitio web';
  ad.appendChild(ph);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-ph", { opacity: 0 }, 0.9);
  tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  tl.set("#c1", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  // scroll lento por el README mientras la voz explica qué es
  M.camL("cam", 9.4, 1.5, 80.5, 288, 1.6);                  // un solo acercamiento, lento: el README a tamaño de lectura
  W.scroll("#c1-s", 4.9, 1600, 5.7);                       // el README: título y lema
  W.resalte("#h1", t(48) - 0.4, t(54) + 0.3);              // «…venden por WhatsApp, Instagram y Facebook»
  W.scroll("#c1-s", t(54) + 0.1, 2180, 1.6);               // Qué es: «sirve para una inmobiliaria, una academia…»
  W.resalte("#h2", t(54) + 1.0, t(61) + 0.2);
  W.scroll("#c1-s", t(61) + 0.45, 2600, 1.8);              // las capturas reales: inicio, pipeline, agenda, leads
  W.scroll("#c1-s", t(73) + 0.2, 3375, 1.8);               // el asistente de IA configurable
  W.resalte("#h3", t(78) + 0.1, t(89) + 0.1);
  // «Vamos a construirlo»: vuelve arriba
  W.scroll("#c1-s", t(90) - 0.15, 0, 1.75);
  M.camReset("cam", t(90) - 0.15, 1.6);
  // «Primero, entramos a GitHub, buscamos el repositorio y copiamos su dirección»: Code → copiar
  W.rotulo("#rot", t(93));
  const code = P(L(777 + 54), L(261 + 16)), copiar = P(L(837 + 16), L(386 + 16));
  M.curIn("cur", t(93) + 0.3, P(1250, 640));
  M.curTo("cur", t(95) - 0.2, code, 1.3);
  M.mano("cur", t(95) + 1.05);
  M.clic("cur", t(99));
  tl.set("#c2", { opacity: 1 }, t(99) + 0.08); tl.set("#c1", { opacity: 0 }, t(99) + 0.08);
  M.mano("cur", t(99) + 0.2, false);
  M.curTo("cur", t(99) + 0.35, copiar, 0.75);
  M.mano("cur", t(101) - 0.2);
  M.clic("cur", t(101) + 0.05);
  tl.fromTo("#tip", { opacity: 0, y: 4 }, { opacity: 1, y: 0, duration: 0.2 }, t(101) + 0.1);
  function L(v) { return v * E; }
});
