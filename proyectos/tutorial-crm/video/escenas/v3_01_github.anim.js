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
