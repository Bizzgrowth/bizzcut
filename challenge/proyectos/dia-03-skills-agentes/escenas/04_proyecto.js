// 04 · El proyecto de hoy: empresa.md → clientes.csv → tarifas.md → facturas/registro.csv, cada uno con su zoom. Tiempos desde 0.
// Todo medido con M.medir (filas del explorador, líneas del editor y ancho del texto por caracteres); nada a ojo.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const SC = M.SC, CAM = "cam4", CUR = "cur4";
  const EDS = ["em", "cl", "ta", "rg"];

  // ---------- medición ----------
  const nLin = {};                                               // número de líneas de cada editor
  EDS.forEach((k) => { nLin[k] = document.querySelectorAll(`#${k}-code .ml`).length; });
  const mapa = { fa: "#x-fa .ex-n", em: "#x-em .ex-n", cl: "#x-cl .ex-n", ta: "#x-ta .ex-n", rg: "#x-rg .ex-n" };
  EDS.forEach((k) => {
    for (let n = 1; n <= nLin[k]; n++) { mapa[`${k}${n}A`] = [`#${k}-l${n}`, 0, 0]; mapa[`${k}${n}B`] = [`#${k}-l${n}`, 0, 1]; }
  });
  const p = M.medir(mapa, { mostrar: ["#tabs4", "#w-em", "#w-cl", "#w-ta", "#w-rg"] });
  // Ancho del texto: por número de caracteres (DejaVu Sans Mono avanza 0,602 em = 7,22 px a 12 px). Medirlo con el DOM falla:
  // al iniciar el motor la fuente web aún no cargó y la de respaldo es más angosta.
  const CW = 12 * 0.6021, WRAP = { em: 144, ta: 144, cl: 1e9, rg: 1e9 };
  const largo = (k, n) => document.querySelector(`#${k}-l${n} .t`).textContent.replace(/\s+$/, "").length;
  const anchoL = (k, n) => Math.min(largo(k, n), WRAP[k]) * CW;
  const GUT = 66;                                                // columna de números de línea
  const L = p.em1A.x + 18;                                       // borde izquierdo del encuadre (deja ver los números)
  /** Zoom máximo que deja las líneas a..b enteras (ancho y alto) dentro del cuadro; anchoMax limita el ancho considerado. */
  const zoomL = (k, a, b, max, anchoMax = 1e9) => {
    let w = 0;
    for (let n = a; n <= b; n++) w = Math.max(w, Math.min(anchoMax, anchoL(k, n)));
    const sw = (1920 - 36 - 70) / ((GUT - 18 + w) * SC);
    const sh = (1080 - 200) / ((p[`${k}${b}B`].y - p[`${k}${a}A`].y) * SC);
    return Math.min(max, sw, sh);
  };
  const yc = (k, a, b) => (p[`${k}${a}A`].y + p[`${k}${b}B`].y) / 2;
  /** Vista del archivo entero (sin desplazamiento). */
  const general = (k, t, max, d = 1.0, anchoMax) => M.camL(CAM, t, zoomL(k, 1, nLin[k], max, anchoMax), L, yc(k, 1, nLin[k]), d);
  /** Foco en las líneas a..b: el editor se desplaza (trackpad; VS Code deja pasar del final) hasta que a quede en la 2.ª línea
   *  visible, y la cámara se acerca a ese bloque, que así queda bajo las pestañas y no pegado a la barra de menú. */
  const foco = (k, a, b, t, max, anchoMax, d = 0.9) => {
    const dy = Math.max(0, (a - 2) * 18);
    tl.to(`#${k}-code`, { y: -dy, duration: d, ease: "power2.inOut" }, t);
    M.camL(CAM, t, zoomL(k, a, b, max, anchoMax), L, yc(k, a, b) - dy, d);
    return dy;
  };
  // líneas buscadas por su texto (no por número fijo)
  const linea = (k, pref) => [...document.querySelectorAll(`#${k}-code .ml .t`)].findIndex((el) => el.textContent.startsWith(pref)) + 1;

  M.ocultar([`#${CUR}`], 0);

  // ---------- abrir un archivo con un clic desde el explorador (pestaña de vista previa) ----------
  let actual = null;
  const abrir = (k, t, md) => {
    if (actual) { M.off(`#w-${actual}`, t); M.off(`#tb-${actual}`, t); M.clase(`#x-${actual}`, t, `ex-r ${actual === "rg" ? "n1" : "n0 f"}`); }
    else { M.off("#wm4", t); M.on("#tabs4", t, "flex"); M.on("#st4", t, "inline-flex"); }
    M.seleccionar(`#x-${k}`, t, `ex-r ${k === "rg" ? "n1" : "n0 f"} sel`);
    M.on(`#tb-${k}`, t, "flex");
    M.on(`#w-${k}`, t);
    if (md) { M.on("#lg-md", t, "inline"); M.off("#lg-tx", t); } else { M.off("#lg-md", t); M.on("#lg-tx", t, "inline"); }
    actual = k;
  };
  /** La cámara va al explorador, entra el cursor, clic en el archivo, se abre y el cursor se va. Devuelve el instante del clic. */
  const clicArchivo = (k, t, md) => {
    const pt = p[k];
    M.cam(CAM, t, 1.5, { x: pt.x + 230, y: pt.y + 40 }, 0.8);
    M.curIn(CUR, t + 0.25, { x: pt.x + 330, y: pt.y + 170 });
    M.curTo(CUR, t + 0.45, pt, 0.7);
    const tc = t + 1.3;
    M.clic(CUR, tc);
    abrir(k, tc + 0.05, md);
    M.fout(`#${CUR}`, tc + 0.6, 0.3);
    return tc;
  };

  // ---------- 1 · empresa.md: NIT → Resolución DIAN y rango ----------
  const t1 = clicArchivo("em", 0.5, true);                        // clic ≈ 1.8
  general("em", t1 + 0.6, 1.3);                                   // el archivo entero
  const nNit = linea("em", "- **NIT:**");
  const tNit = t1 + 2.8;                                          // ≈ 4.6
  foco("em", nNit - 1, nNit + 1, tNit, 2.6);                      // Razón social · NIT · Dirección
  const nRes = linea("em", "## Resolución"), nVig = linea("em", "- **Vigencia:**");
  const tRes = tNit + 3.0;                                        // ≈ 7.6
  foco("em", nRes, nLin.em, tRes, 2.5);                           // Resolución DIAN · Rango (sostenido); el zoom deja enteras las líneas de Pago

  // ---------- 2 · clientes.csv: plazo_dias y retencion ----------
  const t2 = clicArchivo("cl", tRes + 4.4, false);               // clic ≈ 13.3
  general("cl", t2 + 0.6, 1.3);                                   // los cinco clientes, filas completas
  const tCol = t2 + 3.0;                                          // ≈ 16.3
  // zoom a encabezado + Clínica Sonríe + Ferretería El Tornillo con las filas enteras: el nombre y "30,si" / "15,no" en el mismo encuadre
  foco("cl", 1, 3, tCol, 2.0);

  // ---------- 3 · tarifas.md: tabla de servicios → IVA 19 % y Retención 4 % ----------
  const t3 = clicArchivo("ta", tCol + 4.0, true);                // clic ≈ 21.6
  general("ta", t3 + 0.6, 1.3);
  const nSv = linea("ta", "## Servicios"), nLP = linea("ta", "| LP");
  const tSv = t3 + 2.6;                                           // ≈ 24.2
  foco("ta", nSv, nLP, tSv, 2.4);
  const nImp = linea("ta", "## Impuestos"), nRet = linea("ta", "- **Retención");
  const tImp = tSv + 3.6;                                         // ≈ 27.8
  foco("ta", nImp, nRet, tImp, 2.2, 600);                         // sostenido (la línea larga de la retención sigue a la derecha)

  // ---------- 4 · facturas/registro.csv: la última factura (FE-0142), con FE-0141 a la vista ----------
  const t4 = clicArchivo("rg", tImp + 4.4, false);               // clic ≈ 33.5
  general("rg", t4 + 0.6, 1.3, 1.0, 1100);
  const tUlt = t4 + 2.4;                                          // ≈ 35.9
  const nU = nLin.rg;
  foco("rg", 1, nU, tUlt, 1.9, 760);                             // encabezado + FE-0136 … FE-0142 (la última, abajo; FE-0141 a la vista)

  // ---------- 5 · calma final: plano general con el registro arriba (como empieza la escena 05) ----------
  const tF = tUlt + 4.4;                                          // ≈ 40.3
  M.camReset(CAM, tF, 1.0);
  tl.to("#rg-code", { y: 0, duration: 1.0, ease: "power2.inOut" }, tF);
  window.__t04 = { t1, tNit, tRes, t2, tCol, t3, tSv, tImp, t4, tUlt, tF };
});
