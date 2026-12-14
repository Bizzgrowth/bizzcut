// 04 · El proyecto de hoy: notas_reunion.md → tarifas.md → empresa.md → propuesta_ejemplo.md (+ OUTLINE), cada uno con su zoom.
// Tiempos desde 0. Todo medido con M.medir (filas del explorador y del outline, líneas del editor; ancho del texto por caracteres).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const SC = M.SC, CAM = "cam4", CUR = "cur4";
  const EDS = ["no", "ta", "em", "ej"];

  // ---------- medición ----------
  const nLin = {};
  EDS.forEach((k) => { nLin[k] = document.querySelectorAll(`#${k}-code .ml`).length; });
  const mapa = { em: "#x-em .ex-n", no: "#x-no .ex-n", ej: "#x-ej .ex-n", ta: "#x-ta .ex-n",
                 olSec: ["#ol4-sec b", 0.5, 0.5] };
  EDS.forEach((k) => {
    for (let n = 1; n <= nLin[k]; n++) { mapa[`${k}${n}A`] = [`#${k}-l${n}`, 0, 0]; mapa[`${k}${n}B`] = [`#${k}-l${n}`, 0, 1]; }
  });
  const p = M.medir(mapa, { mostrar: ["#tabs4", "#w-no", "#w-ta", "#w-em", "#w-ej"] });
  // El outline se mide abierto (cambia la altura de la sección y empuja su encabezado hacia arriba).
  const po = M.medir({ olSec: ["#ol4-sec b", 0.5, 0.5], olL: ["#ol4-h1", 0, 0], olT: ["#ol4-h1", 0, 0], olB: ["#ol4-7", 0, 1],
                       ol5: ["#ol4-5 .ol-n", 0.5, 0.5] }, { mostrar: ["#ol4"] });

  // DejaVu Sans Mono avanza 0,602 em (7,22 px a 12 px). Se calcula por caracteres: al iniciar el motor la fuente web aún no cargó.
  const CW = 12 * 0.6021, WRAP = 80;                              // Word Wrap a 80 columnas (ver el .py)
  const largo = (k, n) => document.querySelector(`#${k}-l${n} .t`).textContent.replace(/\s+$/, "").length;
  const anchoL = (k, n) => Math.min(largo(k, n), WRAP) * CW;
  const GUT = 66;                                                // columna de números de línea
  const L = p.no1A.x + 18;                                       // borde izquierdo del encuadre (deja ver los números)
  /** Zoom máximo que deja las líneas a..b enteras (ancho y alto) dentro del cuadro; anchoMax limita el ancho considerado. */
  const zoomL = (k, a, b, max, anchoMax = 1e9) => {
    let w = 0;
    for (let n = a; n <= b; n++) w = Math.max(w, Math.min(anchoMax, anchoL(k, n)));
    const sw = (1920 - 36 - 70) / ((GUT - 18 + w) * SC);
    const sh = (1080 - 200) / ((p[`${k}${b}B`].y - p[`${k}${a}A`].y) * SC);
    return Math.min(max, sw, sh);
  };
  const yc = (k, a, b) => (p[`${k}${a}A`].y + p[`${k}${b}B`].y) / 2;
  const general = (k, t, max, d = 1.0) => M.camL(CAM, t, zoomL(k, 1, nLin[k], max), L, yc(k, 1, nLin[k]), d);
  /** Encuadre de las líneas a..b sin cortar NINGUNA línea visible por la derecha. Prueba cada desplazamiento del editor
   *  (primera línea visible f = 1..a, como el trackpad) y tres posiciones de cámara (bloque centrado, arriba o abajo del
   *  cuadro); en cada caso baja el zoom hasta que todas las líneas que caen en el cuadro quepan enteras.
   *  Gana el zoom mayor; a igualdad, el bloque centrado y el desplazamiento menor. */
  const encuadreL = (k, a, b, max) => {
    const top = p[`${k}1A`].y;                                    // borde superior del área de líneas (sin desplazar)
    const anchoMaxS = (s) => (1920 - 36 - 70) / (s * SC) - (GUT - 18);
    let mejor = null;
    for (const modo of ["centro", "abajo", "arriba"]) {
      for (let f = 1; f <= a; f++) {
        const dy = p[`${k}${f}A`].y - top;                         // desplazamiento real (las líneas ajustadas ocupan varios renglones)
        const bA = p[`${k}${a}A`].y - dy, bB = p[`${k}${b}B`].y - dy;
        const camY = (s) => {                                     // centro vertical lógico del cuadro según el modo
          const Hh = 1080 / (SC * s) / 2, m = 90 / (SC * s);
          return modo === "centro" ? (bA + bB) / 2 : modo === "abajo" ? bB + m - Hh : bA - m + Hh;
        };
        let s = zoomL(k, a, b, max);
        for (let it = 0; it < 60; it++) {
          const oy = Math.min(0, Math.max(1080 - 1080 * s, 540 - camY(s) * SC * s));
          const v0 = -oy / (SC * s), v1 = (1080 - oy) / (SC * s);
          let w = 0, dentro = bA >= v0 && bB <= v1;
          for (let n = f; n <= nLin[k]; n++) {
            const A = p[`${k}${n}A`].y - dy, B = p[`${k}${n}B`].y - dy;
            if (B > Math.max(top, v0) + 1 && A < v1 - 1) w = Math.max(w, anchoL(k, n));
          }
          if (dentro && w <= anchoMaxS(s) + 0.5) break;
          s = Math.min(s - 0.01, (1920 - 36 - 70) / ((GUT - 18 + w) * SC));
        }
        if (!mejor || s > mejor.s + 0.01) mejor = { dy, s, ycB: camY(s), modo, f };
      }
    }
    return mejor;
  };
  /** Foco en las líneas a..b con el encuadre de arriba: el editor se desplaza y la cámara se acerca al mismo tiempo. */
  const foco = (k, a, b, t, max, d = 0.9) => {
    const e = encuadreL(k, a, b, max);
    tl.to(`#${k}-code`, { y: -e.dy, duration: d, ease: "power2.inOut" }, t);
    M.camL(CAM, t, e.s, L, e.ycB, d);
    return e;
  };
  const linea = (k, pref) => [...document.querySelectorAll(`#${k}-code .ml .t`)].findIndex((el) => el.textContent.startsWith(pref)) + 1;

  M.ocultar([`#${CUR}`], 0);

  // ---------- abrir un archivo con un clic desde el explorador (pestaña de vista previa) ----------
  let actual = null;
  const abrir = (k, t) => {
    if (actual) { M.off(`#w-${actual}`, t); M.off(`#tb-${actual}`, t); M.clase(`#x-${actual}`, t, "ex-r n0 f"); }
    else { M.off("#wm4", t); M.on("#tabs4", t, "flex"); M.on("#st4", t, "inline-flex"); }
    M.seleccionar(`#x-${k}`, t, "ex-r n0 f sel");
    M.on(`#tb-${k}`, t, "flex");
    M.on(`#w-${k}`, t);
    actual = k;
  };
  /** La cámara va al explorador, entra el cursor, clic en el archivo, se abre y el cursor se va. Devuelve el instante del clic. */
  const clicArchivo = (k, t) => {
    const pt = p[k];
    M.cam(CAM, t, 1.5, { x: pt.x + 230, y: pt.y + 40 }, 0.8);
    M.curIn(CUR, t + 0.25, { x: pt.x + 330, y: pt.y + 170 });
    M.curTo(CUR, t + 0.45, pt, 0.7);
    const tc = t + 1.3;
    M.clic(CUR, tc);
    abrir(k, tc + 0.05);
    M.fout(`#${CUR}`, tc + 0.6, 0.3);
    return tc;
  };

  // ---------- 1 · notas_reunion.md ----------
  const t1 = clicArchivo("no", 0.5);                             // clic ≈ 1.8
  general("no", t1 + 0.6, 1.3);                                   // las notas enteras, un vistazo
  // 1a · el hotel (14 habitaciones · Getsemaní) → 1b · la situación (Reservar → Booking · 70 % · 18 % · la frase de Valentina).
  // Con el Word Wrap a 80 columnas la línea 14 parte en dos renglones y entra entera con zoom real.
  const nHot = linea("no", "## El hotel"), nHue = linea("no", "- Huéspedes");
  const tHot = t1 + 2.6;                                          // ≈ 4.4
  const fHot = foco("no", nHot, nHue, tHot, 2.4);
  const nSit = linea("no", "## Situación"), nBk = linea("no", "- Cerca del 70"), nWa = linea("no", "- Muchos huéspedes");
  const tSit = tHot + 3.2;                                        // ≈ 7.6  (sostenido hasta 12.9)
  const fSit = foco("no", nSit, nWa, tSit, 2.4);
  const tPan = tSit;
  // 1c · lo que quieren: web nueva · antes del 15 de diciembre
  const nQui = linea("no", "## Lo que quieren"), nMan = linea("no", "- Mantenimiento");
  const tQui = tSit + 5.3;                                        // ≈ 12.9
  const fQui = foco("no", nQui, nMan, tQui, 2.3);
  // 1d · presupuesto ("unos 8 millones") con el pendiente del dominio y el hosting debajo, a la vista y sin resaltar
  const nPre = linea("no", "## Presupuesto"), nPen = linea("no", "- Quién les maneja");
  const tPre = tQui + 3.3;                                        // ≈ 16.2
  const fPre = foco("no", nPre, nPen, tPre, 2.3);

  // ---------- 2 · tarifas.md: tabla de servicios ----------
  const t2 = clicArchivo("ta", tPre + 4.0);                      // clic ≈ 21.5
  general("ta", t2 + 0.6, 1.3);
  const nSv = linea("ta", "## Servicios"), nLP = linea("ta", "| LP");
  const tSv = t2 + 2.4;                                           // ≈ 23.9
  const fSv = foco("ta", nSv, nLP, tSv, 2.4);

  // ---------- 3 · empresa.md: un vistazo (el archivo entero, legible) ----------
  const t3 = clicArchivo("em", tSv + 3.8);                       // clic ≈ 29.0
  general("em", t3 + 0.6, 1.9);

  // ---------- 4 · propuesta_ejemplo.md → OUTLINE con los encabezados 1–7 ----------
  const t4 = clicArchivo("ej", t3 + 4.0);                        // clic ≈ 34.3
  general("ej", t4 + 0.6, 1.3);
  // el cursor baja al OUTLINE del explorador y lo abre
  const tOl = t4 + 2.0;                                           // ≈ 36.3
  M.cam(CAM, tOl, 1.6, { x: p.olSec.x + 200, y: p.olSec.y - 120 }, 0.8);
  M.curIn(CUR, tOl + 0.2, { x: p.olSec.x + 320, y: p.olSec.y - 180 });
  M.curTo(CUR, tOl + 0.4, p.olSec, 0.7);
  const tcOl = tOl + 1.25;                                        // ≈ 37.55
  M.clic(CUR, tcOl);
  M.off("#ol4-cr", tcOl + 0.05); M.on("#ol4-cd", tcOl + 0.05, "inline"); M.on("#ol4-act", tcOl + 0.05, "flex"); M.on("#ol4", tcOl + 0.05);
  M.curTo(CUR, tcOl + 0.3, { x: po.ol5.x + 150, y: po.ol5.y + 60 }, 0.6);   // se aparta, sin tapar los encabezados
  M.fout(`#${CUR}`, tcOl + 0.9, 0.3);
  // zoom sostenido a los encabezados: el borde izquierdo del sidebar a la vista
  const hOl = po.olB.y - po.olT.y;
  const sOl = Math.min(2.6, (1080 - 220) / (hOl * SC));
  const tZo = tcOl + 0.35;                                        // ≈ 37.9
  M.camL(CAM, tZo, sOl, po.olL.x, (po.olT.y + po.olB.y) / 2, 0.9);

  // ---------- 5 · calma final: plano general ----------
  const tF = tZo + 4.3;                                           // ≈ 42.2
  M.camReset(CAM, tF, 1.0);
  tl.to("#ej-code", { y: 0, duration: 1.0, ease: "power2.inOut" }, tF);
  window.__t04 = { t1, tHot, tSit, tPan, tQui, tPre, t2, tSv, t3, t4, tOl, tcOl, tZo, tF, fHot, fSit, fQui, fPre, fSv, sOl };
});
