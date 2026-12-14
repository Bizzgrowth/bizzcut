// 04 · El proyecto de hoy: brief_hotel.md (tabla · políticas · tono) → propuesta_aprobada.md (Estado · Alcance con la guía
// "agregada al aprobar") → entrega/ se abre vacía → el brief otra vez, entero, con recuadro suave. Tiempos desde 0.
// Todo medido con M.medir (filas del explorador, líneas del editor; ancho del texto por caracteres).
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam", CUR = "cur";
  const EDS = ["br", "pr"];
  const $ = (s) => document.querySelector(s);

  // ---------- medición ----------
  const nLin = {};
  EDS.forEach((k) => { nLin[k] = document.querySelectorAll(`#${k}-code .ml`).length; });
  const mapa = { br: "#x-br .ex-n", pr: "#x-pr .ex-n", en: "#x-en .ex-n", enL: ["#x-en", 0, 0.5], prB: ["#x-pr", 0, 1],
                 side: [".v-side", 1, 0], tabs: ["#tabs4", 0, 0] };
  EDS.forEach((k) => {
    for (let n = 1; n <= nLin[k]; n++) { mapa[`${k}${n}A`] = [`#${k}-l${n}`, 0, 0]; mapa[`${k}${n}B`] = [`#${k}-l${n}`, 0, 1]; }
    mapa[`${k}T`] = [`#${k}-l1 .t`, 0, 0];
    mapa[`${k}C`] = [`#${k}-code`, 0, 0];
  });
  const p = M.medir(mapa, { mostrar: ["#tabs4", "#w-br", "#w-pr"] });

  // DejaVu/Menlo avanza 0,602 em (7,22 px a 12 px). Se calcula por caracteres (la fuente web aún puede no haber cargado).
  const CW = 12 * 0.6021, WRAP = 80;
  const largo = (k, n) => $(`#${k}-l${n} .t`).textContent.replace(/\s+$/, "").length;
  const anchoL = (k, n) => Math.min(largo(k, n), WRAP) * CW;
  const GUT = 66;
  const L = p.br1A.x + 18;                                         // borde izquierdo del encuadre (deja ver los números)
  const zoomL = (k, a, b, max, anchoMax = 1e9) => {
    let w = 0;
    for (let n = a; n <= b; n++) w = Math.max(w, Math.min(anchoMax, anchoL(k, n)));
    const sw = (1920 - 36 - 70) / ((GUT - 18 + w) * SC);
    const sh = (1080 - 200) / ((p[`${k}${b}B`].y - p[`${k}${a}A`].y) * SC);
    return Math.min(max, sw, sh);
  };
  /** Encuadre de las líneas a..b sin cortar ninguna línea visible (igual que el Día 4): prueba desplazamientos del editor
   *  y tres posiciones de cámara; gana el zoom mayor. */
  const encuadreL = (k, a, b, max) => {
    const top = p[`${k}1A`].y;
    const anchoMaxS = (s) => (1920 - 36 - 70) / (s * SC) - (GUT - 18);
    let mejor = null;
    for (const modo of ["centro", "abajo", "arriba"]) {
      for (let f = 1; f <= a; f++) {
        const dy = p[`${k}${f}A`].y - top;
        const bA = p[`${k}${a}A`].y - dy, bB = p[`${k}${b}B`].y - dy;
        const camY = (s) => {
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
          // una línea cortada por el borde de arriba o de abajo también obliga a abrir el plano
          for (let n = f; n <= nLin[k]; n++) {
            const A = p[`${k}${n}A`].y - dy, B = p[`${k}${n}B`].y - dy;
            if ((A < v0 - 1 && B > v0 + 1 && A > top) || (A < v1 - 1 && B > v1 + 1)) dentro = dentro && false;
          }
          if (dentro && w <= anchoMaxS(s) + 0.5) break;
          s = Math.min(s - 0.01, (1920 - 36 - 70) / ((GUT - 18 + w) * SC));
        }
        if (!mejor || s > mejor.s + 0.01) mejor = { dy, s, ycB: camY(s), modo, f };
      }
    }
    return mejor;
  };
  const foco = (k, a, b, t, max, d = 0.9) => {
    const e = encuadreL(k, a, b, max);
    tl.to(`#${k}-code`, { y: -e.dy, duration: d, ease: "power2.inOut" }, t);
    // alto del plano = número entero de filas y borde de arriba justo entre dos filas: ninguna línea cortada a medias
    const H2 = 18 * Math.ceil(864 / e.s / 18 - 1e-6), s2 = 864 / H2;
    const base = p[`${k}1A`].y - e.dy;
    let top = base + 18 * Math.floor((e.ycB - H2 / 2 - base) / 18);
    while (top + H2 > 864) top -= 18;
    while (top < 0) top += 18;
    M.camL(CAM, t, s2, L, top + H2 / 2, d);
    return e;
  };
  const linea = (k, pref) => [...document.querySelectorAll(`#${k}-code .ml .t`)].findIndex((el) => el.textContent.startsWith(pref)) + 1;
  // recuadro suave alrededor de las líneas a..b del editor k (coordenadas relativas a #k-code)
  let cajaOn = {};
  const caja = (k, a, b, t, cls = "fbox") => {
    const c = { left: p[`${k}T`].x - p[`${k}C`].x - 8, width: WRAP * CW + 16, top: p[`${k}${a}A`].y - p[`${k}C`].y - 3,
                height: p[`${k}${b}B`].y - p[`${k}${a}A`].y + 6 };
    M.clase(`#${k}-box`, t, cls);
    if (!cajaOn[k]) { tl.set(`#${k}-box`, c, t); tl.to(`#${k}-box`, { opacity: 1, duration: 0.35 }, t); }
    else tl.to(`#${k}-box`, { ...c, opacity: 1, duration: 0.45, ease: "power2.inOut" }, t);
    cajaOn[k] = true;
  };
  const sinCaja = (k, t) => { tl.to(`#${k}-box`, { opacity: 0, duration: 0.3 }, t); cajaOn[k] = false; };

  M.ocultar([`#${CUR}`], 0);

  // ---------- abrir con un clic desde el explorador (pestaña de vista previa: reemplaza a la anterior) ----------
  let actual = null;
  const abrir = (k, t) => {
    if (actual) { M.off(`#w-${actual}`, t); M.off(`#tb-${actual}`, t); M.clase(`#x-${actual}`, t, "ex-r f0"); }
    else { M.off("#wm4", t); M.on("#tabs4", t, "flex"); M.clase("#st-ed", t, ""); }
    M.clase("#x-en", t, "ex-r d0");
    M.seleccionar(`#x-${k}`, t, "ex-r f0 sel");
    M.on(`#tb-${k}`, t, "flex");
    M.on(`#w-${k}`, t);
    actual = k;
  };
  const clicFila = (pt, t, accion) => {
    M.cam(CAM, t, 1.5, { x: pt.x + 230, y: pt.y + 40 }, 0.8);
    M.curIn(CUR, t + 0.25, { x: pt.x + 330, y: pt.y + 170 });
    M.curTo(CUR, t + 0.45, pt, 0.7);
    const tc = t + 1.3;
    M.clic(CUR, tc);
    accion(tc + 0.05);
    M.fout(`#${CUR}`, tc + 0.6, 0.3);
    return tc;
  };
  const clicArchivo = (k, t) => clicFila(p[k], t, (ta) => abrir(k, ta));

  // ---------- 0 · la carpeta del proyecto: plano general → el explorador ----------
  // plano general quieto (VS Code con la carpeta: entrega/, brief_hotel.md, propuesta_aprobada.md); el zoom llega con el clic

  // ---------- 1 · brief_hotel.md: habitaciones y tarifas · políticas · tono ----------
  const t1 = clicArchivo("br", 2.6);                               // clic ≈ 3.9
  M.camL(CAM, t1 + 0.6, zoomL("br", 1, nLin.br, 1.6), L, (p.br1A.y + p[`br${nLin.br}B`].y) / 2, 1.0);   // el brief entero
  const nTa = linea("br", "## Habitaciones"), nIn = linea("br", "- Incluye");
  const tTa = t1 + 2.8;                                            // ≈ 6.7
  foco("br", nTa, nIn, tTa, 2.3);
  caja("br", nTa + 1, nIn - 1, tTa + 1.0);                         // la tabla: tres habitaciones con su precio por noche
  const nPo = linea("br", "## Políticas"), nMa = linea("br", "- No se admiten");
  const tPo = tTa + 4.4;                                           // ≈ 11.1
  foco("br", nPo, nMa, tPo, 2.3);
  caja("br", nPo + 1, nMa, tPo + 0.4);
  const nTo = linea("br", "## Tono"), nCo = linea("br", "- Colores");
  const tTo = tPo + 3.0;                                           // ≈ 14.1  (mismo plano: el recuadro baja al tono)
  caja("br", nTo + 1, nCo, tTo);
  sinCaja("br", tTo + 2.6);

  // ---------- 2 · propuesta_aprobada.md: Estado (aprobada + la guía de WhatsApp) · Alcance ----------
  const t2 = clicArchivo("pr", tTo + 2.8);                         // clic ≈ 18.2
  M.camL(CAM, t2 + 0.6, 1.3, L, p.pr1A.y + 1080 / (SC * 1.3) / 2 - 40, 1.0);
  const nEs = linea("pr", "**Estado:**");
  const tEs = t2 + 2.0;                                            // ≈ 20.2
  foco("pr", 1, nEs, tEs, 2.2);
  caja("pr", nEs, nEs, tEs + 0.7);                                 // aprobada · "sumar una guía de respuestas de WhatsApp"
  const nAl = linea("pr", "## 3. Alcance"), nNo = linea("pr", "- Fotografía");
  const nGu = linea("pr", "- Guía de respuestas");
  const tAl = tEs + 3.8;                                           // ≈ 24.0
  foco("pr", nAl, nNo, tAl, 2.0);
  caja("pr", nAl + 2, nGu - 1, tAl + 0.8);                         // lo que prometimos: web, botones, mantenimiento, Instagram
  caja("pr", nGu, nGu, tAl + 2.8);                                 // + la guía de WhatsApp (agregada al aprobar)
  sinCaja("pr", tAl + 5.2);

  // plano "explorador + documento": del borde del explorador al final de la columna de 80; abajo, justo entre dos renglones
  const izqE = (s) => p.enL.x + 36 / (SC * s);                     // la barra de actividad queda fuera, sin franjas
  const der = p.brT.x + WRAP * CW + 24, arriba = p.tabs.y - 6;
  const planoED = (k, abajo, t, d = 1.0) => {
    let s = Math.min((1920 - 40) / ((der - p.enL.x) * SC), 864 / (abajo - arriba));
    for (let i = 0; i < 3; i++) s = Math.min((1920 - 40) / ((der - izqE(s) + 36 / (SC * s)) * SC), 864 / (abajo - arriba));
    const R = p[`${k}1A`].y, filas = Math.floor((arriba + 864 / s - R) / 18);    // el borde de abajo cae entre dos renglones
    const ab = Math.min(arriba + 864 / s, R + 18 * filas);
    const s2 = 864 / (ab - arriba);
    M.camL(CAM, t, s2, izqE(s2), (arriba + ab) / 2, d);
    return s2;
  };

  // ---------- 3 · entrega/: se abre y está vacía ----------
  const t3 = clicFila(p.en, tAl + 5.4, (ta) => {                   // clic ≈ 30.7
    M.off("#x-en-cr", ta); M.on("#x-en-cd", ta, "inline-flex");
    M.clase(`#x-${actual}`, ta, "ex-r f0");
    M.seleccionar("#x-en", ta, "ex-r d0 sel");
  });
  tl.to("#pr-code", { y: 0, duration: 0.8, ease: "power2.inOut" }, t3 + 0.3);
  planoED("pr", p[`br${nLin.br}B`].y + 26, t3 + 0.3, 0.8);

  // ---------- 4 · el brief otra vez: lo que leen todos los agentes (explorador + documento entero, recuadro suave) ----------
  const t4 = t3 + 3.0;                                             // ≈ 33.7
  M.curIn(CUR, t4, { x: p.br.x + 260, y: p.br.y + 120 });
  M.curTo(CUR, t4 + 0.2, p.br, 0.6);
  const tc4 = t4 + 1.0;
  M.clic(CUR, tc4);
  abrir("br", tc4 + 0.05);
  tl.set("#br-code", { y: 0 }, tc4 + 0.05);
  M.fout(`#${CUR}`, tc4 + 0.5, 0.3);
  const sF = planoED("br", p[`br${nLin.br}B`].y + 26, tc4 + 0.3, 1.0);
  caja("br", 1, nLin.br, tc4 + 1.3, "fbox ok");
  window.__t04 = { t1, tTa, tPo, tTo, t2, tEs, tAl, t3, t4, tc4, sF, fin: tc4 + 1.3 };
});
