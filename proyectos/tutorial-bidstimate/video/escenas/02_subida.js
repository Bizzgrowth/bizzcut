Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const U = { all: [180, 814], mill: [164, 1036], doors: [537, 1078], wall: [164, 1520], btn: [248, 2124] };
  const S1 = -640, S2 = -1110, S3 = -1720;            // scroll de la página alta en cada tramo
  const caja = (k, s) => pt(U[k][0] + 10, U[k][1] + 10 + s);
  // 1 · la bandeja: las solicitudes que llegan por correo (remitente de cada una)
  M.curIn("cur", 0.1, pt(760, 560));
  M.curTo("cur", 0.5, pt(500, 365), Math.max(0.6, w("correo") - 0.6));
  // 2 · Upload en la barra lateral
  const tU = Math.max(w("correo") + 0.4, w("subes") - 0.05);
  M.curTo("cur", tU - 0.75, C.nav_upload, 0.7);
  M.clic("cur", tU);
  M.cargar("sf", tU + 0.05, 0.5);
  estado(tl, "#i0", "#u0", tU + 0.5);
  // 3 · planos y especificaciones: browse → los dos archivos quedan en la lista
  const tB = Math.max(tU + 1.2, w("planos") - 0.25);
  M.curTo("cur", tB - 0.7, pt(397, 419), 0.65);
  M.clic("cur", tB);
  estado(tl, "#u0", "#u1", tB + 0.3); M.sonido(tB + 0.3, "archivo");
  M.curTo("cur", tB + 0.5, pt(260, 576), 0.6);
  M.curTo("cur", Math.max(tB + 1.2, w("especificaciones") - 0.2), pt(250, 622), 0.5);
  // 4 · pestaña Drive link y el enlace pegado
  const tD = Math.max(tB + 1.9, w("enlace") - 0.15);
  M.curTo("cur", tD - 0.6, C.up_tab_drive, 0.55);
  M.clic("cur", tD);
  estado(tl, "#u1", "#u2", tD + 0.08);
  const tI = tD + 0.7;
  M.curTo("cur", tD + 0.15, pt(420, 324), 0.5);
  M.clic("cur", tI);
  estado(tl, "#u2", "#u3", tI + 0.06);
  M.sonido(tI + 0.45, "atajo");
  estado(tl, "#u3", "#u4", tI + 0.5);
  M.curTo("cur", tI + 0.6, pt(700, 420), 0.6);
  // 5 · qué cotizar: la página baja a las categorías (zoom suave a la columna del formulario)
  const tE = Math.max(tI + 1.3, w("Eliges") - 0.2);
  tl.set("#pd", { opacity: 1 }, tE); tl.set("#u4", { opacity: 0 }, tE + 0.02);
  M.cam("cam", tE, 1.3, { x: 560, y: 440 }, 1.0);
  const click = (k, s, t, de, i) => { M.curTo("cur", t - 0.5, caja(k, s), 0.45); M.clic("cur", t); estado(tl, `#pd-${de}`, `#pd-${i}`, t + 0.05); };
  const tA = tE + 1.3;
  click("all", S1, tA, 0, 1);                                      // primero se desmarca "All categories"
  const tM = Math.max(tA + 0.75, w("millwork") + 0.1); click("mill", S1, tM, 1, 2);
  const tP = Math.max(tM + 0.7, w("puertas") + 0.05); click("doors", S1, tP, 2, 3);
  const tW = Math.max(tP + 0.8, w("acabados") + 0.15);
  const tT = Math.max(tW + 0.85, w("completo") - 0.3);
  const tR = Math.max(tT + 0.9, w("completo", 1, true) + 0.15);
  const alBoton = tR + 1.3 < DUR;                                  // si la voz da tiempo, baja hasta el botón de importar
  pista(tl, "#pd-c", "y", 0, [[tE + 0.1, 1.0, S1], [tP + 0.12, 0.5, S2], [tW + 0.15, 0.55, S1]].concat(alBoton ? [[tR, 1.1, S3]] : []));
  click("wall", S2, tW, 3, 4);
  click("all", S1, tT, 4, 5);                                      // y al final, todo el proyecto
  if (alBoton) M.curTo("cur", tR + 0.5, caja("btn", S3), 0.8);
});
