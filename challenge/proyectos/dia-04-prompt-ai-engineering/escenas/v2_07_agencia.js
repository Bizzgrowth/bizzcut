// v2_07 · La agencia y el cliente (50.40 s). Tiempos = palabras de Dayanne (beats/linea.json, relativos a 210.60).
//  0.03 "nuestra agencia de IA" · 1.97 "tú y yo" · 2.95 "socios" · 4.87 "automatizaciones" · 5.73 "inteligencia artificial"
//  6.54 "nos acaba de llegar un cliente (7.68) nuevo (8.04)" · 8.94 "hotel" · 9.78 "Cartagena"
// 10.33 "el hotel tiene un problema (11.34)" · 12.06 "página web es antigua" · 13.48 "la mayoría de sus reservas por Booking (15.22)"
// 15.81 "está perdiendo gran parte (16.33) de sus ingresos (17.71) en comisiones (18.47)"
// 20.10 "una página web nueva" · 21.41 "reservas directas" · 23.58 "agente de inteligencia artificial" · 26.42 "redes sociales"
// 27.30 corte a VS Code (la esquina de Dayanne pasa a TR) · 29.77 "debemos tener una carpeta (31.43) con nuestros cuatro documentos (32.37)"
// 34.04 "notas de reunión con el cliente" · 35.48 "tarifas de nuestros servicios" · 36.70 "información de nuestra empresa (37.82)"
// 38.48 "una propuesta comercial anterior que ya fue aprobada (40.58)" · 40.97 "¿Por qué tenemos estos documentos?" · 42.5–50.4 quieto
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const SC = 1.25, CORTE = 27.3;
  const entra = (sel, t, d = 0.55) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: d, ease: "back.out(1.5)" }, t);
  const sale = (sels, t, st = 0.05) => tl.to(sels, { opacity: 0, y: -30, duration: 0.35, ease: "power2.in", stagger: st }, t);
  const cambia = (a, b, t, d = 0.4) => {   // texto/bloque que cambia en su sitio
    tl.to(a, { opacity: 0, y: -12, duration: d * 0.6, ease: "power2.in" }, t);
    tl.fromTo(b, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: d, ease: E }, t + d * 0.45);
  };
  const subraya = (sel, t, d = 0.55) => tl.fromTo(sel, { "--p": 0 }, { "--p": 100, duration: d, ease: "power2.inOut" }, t);

  // =============================================================== 1 · nuestra agencia (armada en el fotograma 0)
  tl.fromTo("#e07-ag .e07-logo", { rotation: 0 }, { rotation: -7, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.1);
  entra("#e07-tu", 1.95); tl.to("#e07-sl0", { opacity: 0, duration: 0.2 }, 2.2);
  entra("#e07-yo", 2.2); tl.to("#e07-sl1", { opacity: 0, duration: 0.2 }, 2.45);
  tl.fromTo("#e07-tu .e07-av, #e07-yo .e07-av", { scale: 0.5 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)", stagger: 0.25 }, 2.0);
  tl.to("#e07-lk", { scaleX: 1, duration: 0.4, ease: "power2.out" }, 2.85);
  tl.fromTo("#e07-lkp", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, 2.95);
  subraya("#e07-em0", 4.85, 0.65);
  subraya("#e07-em1", 5.75, 0.35);
  [0, 1, 2].forEach((k) => tl.fromTo(`#e07-sv${k}`, { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, 4.95 + k * 0.22));

  // =============================================================== 2 · un cliente nuevo (6.5–10.3)
  sale(["#e07-tu", "#e07-link", "#e07-yo", "#e07-ag"], 6.45);
  tl.to("#e07-t0", { opacity: 0, y: -16, duration: 0.25 }, 6.55);
  tl.fromTo("#e07-t1", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 6.65);
  entra("#e07-agm", 6.75);
  tl.fromTo("#e07-cl", { opacity: 0, x: 160 }, { opacity: 1, x: 0, duration: 0.6, ease: E }, 7.6);
  tl.fromTo("#e07-cl .e07-ic", { scale: 0.5 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, 7.75);
  tl.fromTo("#e07-fl", { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.4, ease: "back.out(2)" }, 7.95);
  tl.to("#e07-t1 em", { color: "#8f9dff", duration: 0.15, yoyo: true, repeat: 1 }, 8.0);
  tl.fromTo("#e07-nuevo", { scale: 1 }, { scale: 1.08, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut" }, 8.05);
  tl.fromTo("#e07-cls", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 8.9);
  entra("#e07-d0", 9.0);
  entra("#e07-d1", 9.72);
  tl.fromTo("#e07-d1 .e07-ic svg", { y: -14 }, { y: 0, duration: 0.45, ease: "bounce.out" }, 9.8);

  // =============================================================== 3 · el problema (10.3–19.2)
  sale(["#e07-d1", "#e07-d0", "#e07-cl", "#e07-fl", "#e07-agm"], 10.3, 0.04);
  tl.to("#e07-t1", { opacity: 0, y: -16, duration: 0.25 }, 10.4);
  tl.fromTo("#e07-t2", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 10.5);
  tl.to("#e07-k0", { opacity: 0, duration: 0.2 }, 10.4);
  tl.fromTo("#e07-k1", { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 10.55);
  tl.to("#e07-t2 em", { color: "#f0b04e", duration: 0.15, yoyo: true, repeat: 1 }, 11.35);
  [0, 1, 2].forEach((k) => tl.fromTo(`#e07-s3${k}`, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 10.8 + k * 0.1));
  // web antigua
  entra("#e07-w", 12.0); tl.to("#e07-s30", { opacity: 0, duration: 0.2 }, 12.3);
  tl.fromTo("#e07-loadf", { scaleX: 0.08 }, { scaleX: 0.42, duration: 7.2, ease: "none" }, 12.1);
  [12.7, 14.4, 16.1, 17.8].forEach((t) => tl.to("#e07-lento svg", { rotation: "+=180", duration: 0.5, ease: "power2.inOut" }, t));
  tl.fromTo("#e07-wsa", { color: "#6b7078" }, { color: "#d98a1c", duration: 0.2, yoyo: true, repeat: 1 }, 12.8);
  // reservas: la mayoría por Booking
  entra("#e07-r", 13.5); tl.to("#e07-s31", { opacity: 0, duration: 0.2 }, 13.8);
  for (let k = 0; k < 10; k++) tl.fromTo(`#e07-cal${k}`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 13.75 + k * 0.06);
  for (let k = 0; k < 7; k++) tl.to(`#e07-cal${k}`, { color: "#d98a1c", duration: 0.2 }, 15.15 + k * 0.06);
  tl.fromTo("#e07-r70", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 15.3);
  tl.fromTo("#e07-leg", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 15.55);
  // comisiones
  entra("#e07-c", 15.85); tl.to("#e07-s32", { opacity: 0, duration: 0.2 }, 16.15);
  tl.fromTo("#e07-c18", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 16.35);
  [17.65, 18.45].forEach((t0) => [0, 1, 2].forEach((k) => {
    const t = t0 + k * 0.12;
    tl.fromTo(`#e07-coin${k}`, { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.15 }, t);
    tl.to(`#e07-coin${k}`, { y: 46, opacity: 0, duration: 0.45, ease: "power2.in" }, t + 0.2);
  }));
  tl.to("#e07-c18", { scale: 1.08, duration: 0.15, yoyo: true, repeat: 1 }, 18.5);

  // =============================================================== 4 · lo que quiere (19.3–27.3)
  tl.to("#e07-t2", { opacity: 0, y: -16, duration: 0.25 }, 19.3);
  tl.fromTo("#e07-t3", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 19.4);
  // web nueva
  cambia("#e07-wa", "#e07-wb", 20.45); cambia("#e07-wsa", "#e07-wsb", 20.5);
  M.clase("#e07-wic", 20.55, "e07-ic ver");
  tl.to("#e07-w", { borderColor: "#cfe5d8", duration: 0.3 }, 20.5);
  tl.to("#e07-scr0", { opacity: 0, duration: 0.3 }, 20.55);
  tl.fromTo("#e07-scr1", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.45, ease: E }, 20.6);
  tl.fromTo("#e07-scr1 .e07-nbtn", { scale: 1 }, { scale: 1.07, duration: 0.18, yoyo: true, repeat: 1 }, 21.45);
  // reservas directas
  cambia("#e07-ra", "#e07-rb", 21.4); cambia("#e07-rsa", "#e07-rsb", 21.45);
  M.clase("#e07-ric", 21.5, "e07-ic ver");
  tl.to("#e07-r", { borderColor: "#cfe5d8", duration: 0.3 }, 21.45);
  cambia("#e07-r70", "#e07-rok", 21.5);
  cambia("#e07-leg", "#e07-leg2", 22.3);
  for (let k = 0; k < 10; k++) {
    tl.to(`#e07-cal${k} .v0`, { opacity: 0, duration: 0.2 }, 21.6 + k * 0.07);
    tl.fromTo(`#e07-cal${k} .v1`, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 21.6 + k * 0.07);
  }
  // agente de IA que conteste Instagram y WhatsApp
  tl.to("#e07-ca", { opacity: 0, y: -12, duration: 0.25, ease: "power2.in" }, 23.5);
  tl.fromTo("#e07-cb", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 23.65);
  tl.to("#e07-c", { borderColor: "#d9dcfb", duration: 0.3 }, 23.6);
  tl.fromTo("#e07-cb .e07-ic svg", { scale: 0.6 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, 23.75);
  tl.fromTo("#e07-cb .e07-sub", { color: "#6b7078" }, { color: "#5a63e8", duration: 0.2, yoyo: true, repeat: 1 }, 25.3);
  tl.fromTo("#e07-ig", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 26.4);
  tl.fromTo("#e07-wap", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 26.6);

  // =============================================================== VS Code (27.3–50.4)
  const CAM = "cam", CUR = "cur";
  const F = ["em", "nr", "pe", "ta"];
  const CLAVE = { nr: [1], ta: [8, 9], em: [3], pe: [1] };
  const m = {};
  M.medir({}, {
    mostrar: F.map((f) => `#e07-ed-${f}`),
    antes: (P) => {
      m.hdr = P("#v .ex-sec.on b", 0.15, 0.5);
      m.row = {}; F.forEach((f) => { m.row[f] = { x: P(`#ar-${f} > span`, 0, 0.5).x + 34, y: P(`#ar-${f}`, 0.5, 0.5).y + 2 }; });
      m.cajas = [];
      F.forEach((f) => CLAVE[f].forEach((k) => {
        const a = P(`#sub-${f}${k}`, 0, 0), b = P(`#sub-${f}${k}`, 1, 1);
        m.cajas.push({ id: f + k, l: a.x, t: a.y, r: b.x, b: b.y });
      }));
      m.sideL = P("#v .v-side", 0, 0.5).x;
    },
  });

  // planos del explorador + editor, anclados al borde de la barra lateral (fuera la barra de actividad) y arriba:
  // el zoom más grande (≥ 1.23 → ≥ 20 px reales) que deja enteras las líneas clave dentro del cuadro
  // y ninguna debajo de la esquina TR de Dayanne (x 1420–1888, y 32–382 reales)
  const x0 = m.sideL - 2;
  const buscar = (ids, sMax) => {
    const cajas = m.cajas.filter((c) => ids.includes(c.id));
    for (let s = sMax; s >= 1.229; s -= 0.005) {
      const visR = x0 + 1536 / s, trL = x0 + 1420 / (SC * s) - 16, trB = 382 / (SC * s) + 3;
      if (cajas.every((c) => c.r + 4 <= visR && (c.r < trL || c.t > trB))) return +s.toFixed(3);
    }
    throw new Error("v2_07: sin zoom válido para " + ids + " " + JSON.stringify(cajas));
  };
  const SA = buscar(["nr1", "em3", "pe1"], 1.3);     // notas, empresa, propuesta y la vista final
  const SB = buscar(["ta8", "ta9"], 1.4);            // tarifas: un poco más cerca, las filas de precios quedan bajo la esquina
  const plano = (t, s, d = 0.9) => M.camL(CAM, t, s, x0 + 36 / (SC * s), 0, d);

  // ---------- 27.3 · VS Code armado: BizzGrowth con sus 4 archivos y Claude Code esperando ----------
  M.parpadeo("#in-c0", CORTE, null, 1);
  // 29.8 "una carpeta con nuestros cuatro documentos": zoom al explorador y al editor
  plano(29.75, SA, 1.0);
  M.curIn(CUR, 30.85, { x: m.row.nr.x + 420, y: m.row.ta.y + 150 });
  M.curTo(CUR, 31.0, { x: m.hdr.x + 30, y: m.hdr.y + 2 }, 0.5);
  M.clase("#v .ex-sec.on", 31.45, "ex-sec on e07-hov");
  M.clase("#v .ex-sec.on", 32.3, "ex-sec on");
  // recorre los cuatro archivos (el resaltado de hover sigue al puntero)
  const y0 = m.hdr.y + 2, y1 = m.row.ta.y, T0 = 32.3, D = 0.8;
  tl.to(`#${CUR}`, { x: m.row.nr.x, y: y1, duration: D, ease: "none" }, T0);   // parejo: el hover cae fila a fila
  F.forEach((f, i) => {
    const t = T0 + D * ((m.row[f].y - 11 - y0) / (y1 - y0));
    M.clase(`#ar-${f}`, Math.max(T0, t), "ar-f e07-hov");
    if (f !== "ta") M.clase(`#ar-${f}`, T0 + D * ((m.row[F[i + 1]].y - 11 - y0) / (y1 - y0)), "ar-f");
  });

  // ---------- abrir cada archivo al nombrarlo (vista previa: un clic) ----------
  let abierto = null;
  const abrir = (f, tClic, tOk) => {
    M.clic(CUR, tClic);
    const t = tClic + 0.05;
    F.forEach((g) => { if (g !== f) M.clase(`#ar-${g}`, t, "ar-f"); });
    M.clase(`#ar-${f}`, t, "ar-f sel");
    if (!abierto) { M.clase("#e07-tabs", t, "v-tabs"); M.off("#e07-wm", t); }
    else { M.off(`#tb-${abierto}`, t); M.off(`#e07-ed-${abierto}`, t); }
    M.on(`#tb-${f}`, t, "flex"); M.on(`#e07-ed-${f}`, t);
    abierto = f;
    CLAVE[f].forEach((k, j) => {
      M.clase(`#ed${f}-L${k}`, t + 0.15 + j * 0.1, "cl hl");
      subraya(`#sub-${f}${k}`, t + 0.2 + j * 0.1, 0.6);
    });
    if (tOk != null) tl.fromTo(`#ok-${f}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, tOk);
  };
  // notas_reunion.md · "notas de reunión con el cliente" (34.04)
  M.clase("#ar-pe", 33.25, "ar-f e07-hov"); M.clase("#ar-ta", 33.25, "ar-f");
  M.curTo(CUR, 33.2, m.row.nr, 0.45);
  M.clase("#ar-pe", 33.5, "ar-f"); M.clase("#ar-nr", 33.5, "ar-f e07-hov");
  abrir("nr", 33.9, 34.6);
  // tarifas.md · "tarifas de nuestros servicios" (35.48)
  M.curTo(CUR, 34.95, m.row.ta, 0.4);
  abrir("ta", 35.42, 36.1);
  plano(35.5, SB, 0.5);
  // empresa.md · "información de nuestra empresa" (36.70 / 37.82)
  plano(36.15, SA, 0.5);
  M.curTo(CUR, 36.15, m.row.em, 0.45);
  abrir("em", 36.72, 37.85);
  // propuesta_ejemplo.md · "una propuesta comercial anterior (38.48) que ya fue aprobada (40.58)"
  M.curTo(CUR, 37.95, m.row.pe, 0.4);
  abrir("pe", 38.45, 40.6);

  // ---------- 41 · "¿Por qué tenemos estos documentos?": de vuelta a las notas y vista quieta de los cuatro ----------
  M.curTo(CUR, 40.95, m.row.nr, 0.35);
  M.clic(CUR, 41.4);
  M.clase("#ar-pe", 41.45, "ar-f"); M.clase("#ar-nr", 41.45, "ar-f sel");
  M.off("#tb-pe", 41.45); M.off("#e07-ed-pe", 41.45); M.on("#tb-nr", 41.45, "flex"); M.on("#e07-ed-nr", 41.45);
  M.clase("#v .ar", 41.7, "ar e07-grupo");
  M.fout(`#${CUR}`, 42.1, 0.3);
});
