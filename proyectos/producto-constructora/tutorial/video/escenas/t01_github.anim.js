Motor.iniciar("escena", (M) => {
  // «Esta es la parte que más nos preguntan: ¿cómo instalo Bizzgrowth Constructora y lo pongo a funcionar con los precios
  //  de mi empresa? Vamos a hacerlo de principio a fin, con Claude Code. El código está en nuestro GitHub. Copiamos la
  //  dirección del repositorio, …»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const L = (v) => v * 1.25;
  M.ocultar("#cur", 0);
  // se escribe la dirección y carga el repositorio, ya en su README (título y lema arriba)
  const nv = M.navegar("sf", 0.15, "github.com/Bizzgrowth/bizzgrowth-constructora", { dominio: "github.com/Bizzgrowth/bizzgrowth-constructora", velocidad: 0.03, carga: 0.6 });
  const ad = document.querySelector("#sf-addr"), ph = document.createElement("span");
  ph.id = "sf-ph"; ph.innerHTML = '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="#8a8a8e" stroke-width="1.8"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.4 10.4l4.2 4.2"/></svg> Buscar o introducir nombre del sitio web';
  ad.appendChild(ph);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-ph", { opacity: 0 }, 0.15);
  tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  tl.set("#c1-s", { y: -L(1320) }, 0);
  tl.set("#c1", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  // «¿cómo instalo Bizzgrowth Constructora…»: el título y el lema
  W.resalte("#h1", w("Bizzgrowth") - 0.2, w("precios") - 0.1);
  // «…con los precios de mi empresa»: baja hasta «Qué resuelve» y resalta los presupuestos hechos de noche en Excel
  W.scroll("#c1-s", w("precios") - 0.3, L(2090), 2.4);
  W.resalte("#h2", w("precios") + 1.6, w("Claude", 1) + 0.6);
  // «El código está en nuestro GitHub»: baja hasta «Instalación rápida» (la raíz del repo, con sus commits, no se ve nunca)
  const Y = 4760;   // scroll (CSS de la captura) con el bloque del git clone a media pantalla
  W.scroll("#c1-s", w("codigo") - 0.45, L(Y), 1.3);
  W.resalte("#h3", w("codigo") + 0.85, w("Copiamos") + 0.2);
  W.rotulo("#rot", w("codigo") + 0.4);
  // «Copiamos la dirección del repositorio»: acerca el bloque y selecciona la URL del git clone, ⌘C
  M.camL("cam", w("Copiamos") - 0.55, 1.4, pg.x + L(65) - 30, pg.y + L(4946 - Y) + 40, 0.9);
  const ini = P(L(162), L(4946 - Y)), fin = P(L(628), L(4946 - Y) + 1);
  M.curIn("cur", w("GitHub") - 0.1, P(L(560), L(5060 - Y)));
  M.curTo("cur", w("GitHub") - 0.05, { x: ini.x - 2, y: ini.y }, 0.8);
  const tD = Math.max(w("GitHub") + 0.8, w("Copiamos") + 0.05);
  tl.to("#sel", { width: L(466), duration: 0.6, ease: "power1.inOut" }, tD);
  M.curTo("cur", tD, fin, 0.6);
  M.sonido(Math.max(tD + 0.65, w("direccion") + 0.05), "atajo");     // ⌘C
});
