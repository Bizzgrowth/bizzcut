Motor.iniciar("escena", (M) => {
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const L = (v) => v * 1.25;
  M.ocultar("#cur", 0);
  // Safari ya en el README (nunca la raíz con la fila del commit): título, lema y qué es
  tl.set("#c1-s", { y: -L(1236) }, 0);
  M.camL("cam", 0.5, 1.3, 64, 470, 1.8);                     // el README a tamaño de lectura
  W.resalte("#h1", w("WhatsApp") - 0.25, w("marca") + 0.2);    // «tiendas online que venden por WhatsApp e Instagram»
  W.scroll("#c1-s", w("marca") - 0.1, L(1600), 1.5);          // Qué es: el agente que consulta el stock real
  W.resalte("#h2", w("agente") - 0.1, w("aqui") - 0.1);
  W.scroll("#c1-s", w("aqui") - 0.2, L(2770), 1.7);           // «aquí te muestro cómo montarla»: las capturas del panel
  W.scroll("#c1-s", w("Sin") - 0.25, L(4880), 1.3);           // «sin programar»: la instalación son cuatro líneas
  W.resalte("#h3", w("programar") + 0.3, w("Este") - 0.1);
  // «Este es Bizzgrowth Ecommerce en nuestro GitHub»: vuelve al título del README (nunca a la lista de archivos)
  W.scroll("#c1-s", w("Este") - 0.15, L(1236), 1.1);
  M.camReset("cam", w("Este") - 0.15, 1.1);
  W.rotulo("#rot", w("Este") + 0.3);
  // «Copiamos la dirección»: baja a «Instalación rápida», acerca el bloque y selecciona la URL del git clone (⌘C)
  const tB = w("GitHub") + 0.05, Y = L(4880);
  W.scroll("#c1-s", tB, Y, 0.6);
  const lin = P(L(162.5), L(5031) - Y);
  M.camL("cam", tB, 1.35, 64, lin.y + 60, 0.6);
  M.curIn("cur", tB + 0.3, P(L(330), L(5031) - Y + 90));
  M.curTo("cur", tB + 0.32, { x: lin.x - 2, y: lin.y }, 0.4);
  const tD = w("Copiamos") - 0.05;
  tl.to("#sel", { width: L(440.3), duration: 0.6, ease: "power1.inOut" }, tD);
  M.curTo("cur", tD, P(L(162.5 + 440.3), L(5031) - Y), 0.6);
  M.sonido(w("direccion") + 0.1, "atajo");                              // ⌘C
});
