// v2_02 · La propuesta rápida. Tiempos desde 0 (sincronizados con beats/v2_02.txt). Todo medido con M.medir.
// Esquina de Dayanne: TR (x 1420–1888, y 32–382 en 1080p): lo marcado y sus etiquetas quedan siempre por debajo o a la izquierda.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam", CUR = "e02-cur";
  const $ = (s) => document.querySelector(s);

  // ---------- medición ----------
  const m = {};
  M.medir({}, {
    antes: (P) => {
      // 1 · VS Code con Claude Code (panel abierto, carpeta vacía)
      m.sideL = P("#e02v .v-side", 0, 0).x;
      m.titleB = P("#e02v .v-title", 0.5, 1).y;
      m.close = P("#e02v-panel .p-r .ci:last-child");
      $("#e02x-ph").style.display = "flex";
      m.ph = P("#e02x-ph span", 0.45, 0.5);
      $("#e02x-ph").style.display = "";
      // 2 · vista previa abierta y panel cerrado: origen de la captura (px lógicos de la imagen = px lógicos de pantalla)
      $("#e02-tabs").style.display = "flex"; $("#e02-wm").style.display = "none";
      $("#e02-pv").style.display = "block"; $("#e02v-panel").style.display = "none";
      const o = P("#e02-pr", 0, 0);
      m.ix = o.x; m.iy = o.y;
      m.pvB = P("#e02-pv", 0.5, 1).y;
      $("#e02-tabs").style.display = "none"; $("#e02-wm").style.display = "";
      $("#e02-pv").style.display = ""; $("#e02v-panel").style.display = "";
    },
  });

  // ---------- encuadres ----------
  // 0 · explorador (carpeta vacía) + Claude Code: borde izquierdo del explorador, desde la barra de título
  const Z0 = 1.35, VH0 = 864 / Z0;
  M.camL(CAM, 0, Z0, 0, m.titleB + VH0 / 2, 0.001);
  // documento: columna de la propuesta (x 318–1218 de la imagen) centrada; el encuadre empieza en el borde de la vista previa
  const ZD = 1.42, VHD = 864 / ZD;
  const XC = m.ix + 768;
  const camDoc = (t, d) => M.cam(CAM, t, ZD, { x: XC, y: m.iy + VHD / 2 }, d);
  // desplazamientos de la vista previa (y de la imagen en el borde de arriba), con los bordes del cuadro en blancos entre líneas
  const S_PLAN = 2415, S_INV = 2986;
  const scroll = (t, s, d) => tl.to("#e02-pr", { y: -s, duration: d, ease: "power2.inOut" }, t);
  // final: zoom a la fila de la inversión (arriba del cuadro: y 3016 de la imagen)
  const ZF = 1.6, VHF = 864 / ZF, TOPF = 3016;
  const camFin = (t, d) => M.cam(CAM, t, ZF, { x: XC, y: m.iy + (TOPF - S_INV) + VHF / 2 }, d);

  M.ocultar([`#${CUR}`], 0);

  // ---------- 0–5,7 · carpeta vacía "prueba" y Claude Code esperando ----------
  M.parpadeo("#e02-in-c", 0.2, 5.7, 1);

  // ---------- 5,7–8,6 · el prompt de una frase → Enter → Write ----------
  const T = { tipo: 5.7, enviar: 7.75, w: 8.3, wr: 8.5, x: 8.75 };
  M.off("#e02-ph", T.tipo);
  M.type("#e02-ask", T.tipo, (7.6 - T.tipo) / ASKN());
  M.enter(T.enviar);
  M.off("#e02-ask", T.enviar);
  M.on("#e02-u", T.enviar);
  M.on("#e02-spl", T.enviar, "flex");
  M.spin("e02-sp", T.enviar + 0.05, T.x);
  M.respuesta("#e02-w", T.w);
  M.on("#e02-w-r", T.wr);
  M.on("#e02x-ph", T.wr + 0.05, "flex");
  M.archivo("#e02x-ph", T.wr + 0.05);
  M.clase("#e02x-ph", T.wr + 0.05, "ar-f nuevo");
  M.off("#e02-spl", T.x);
  M.respuesta("#e02-x", T.x, "flex");

  // ---------- 8,9–10,1 · clic en el archivo → vista previa; se cierra el panel para leerla ----------
  M.camReset(CAM, 8.85, 0.5);
  M.curIn(CUR, 8.9, { x: m.ph.x + 520, y: m.ph.y + 380 });
  M.curTo(CUR, 8.95, m.ph, 0.4);
  M.clic(CUR, 9.4);
  const tP = 9.45;
  M.seleccionar("#e02x-ph", tP, "ar-f sel");
  M.on("#e02-tabs", tP, "flex");
  M.off("#e02-wm", tP);
  M.on("#e02-pv", tP);
  M.curTo(CUR, 9.55, m.close, 0.45);
  M.clic(CUR, 10.05);
  M.off("#e02v-panel", 10.1);
  M.fout(`#${CUR}`, 10.2, 0.25);

  // ---------- 10,1–20,36 · recorrido con lo que tuvo que suponer ----------
  camDoc(10.1, 0.65);
  scroll(10.15, S_PLAN, 1.0);
  M.pop("#e02-m1", 11.25, 0.3);                 // "procesos inventados" → plan de 10 semanas
  scroll(12.15, 0, 0.55);
  M.fout("#e02-m1", 12.15, 0.2);
  M.pop("#e02-m2", 12.8, 0.3);                 // "servicios que ni siquiera vendía" → "Conserje IA"
  scroll(13.9, S_INV, 0.65);
  M.fout("#e02-m2", 13.9, 0.2);
  M.pop("#e02-m3", 14.6, 0.3);                 // "no sabía absolutamente nada del hotel" → "hotel de 40–120 habitaciones"
  camFin(15.85, 0.8);                          // zoom sostenido a la inversión
  M.pop("#e02-m4", 16.15, 0.3);                // "Implementación única $28.000.000"

  function ASKN() { return document.querySelectorAll("#e02-ask .c").length; }
});
