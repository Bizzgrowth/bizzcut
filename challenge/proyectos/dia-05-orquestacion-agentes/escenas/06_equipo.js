// 06 · El equipo trabajando: Enter en "Dale." → tres Agent casi juntos → cada uno con su herramienta real → el explorador se
// llena en el orden real → Done con los tiempos reales → el reloj se queda en 2m 44s → tarjeta a la vez / uno por uno.
// Tiempo comprimido K = 0,19 s de video por segundo real. Todo punto de cámara sale de M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const LH = 15, VH = 864, CW = 12 * 0.6021;
  const AGS = ["ag-w", "ag-i", "ag-a"];

  // ---------- medición por estados (igual que 05) ----------
  const cajas = () => {
    const scr = $("#v-term").closest(".screen").getBoundingClientRect();
    const out = [];
    const caja = (el, n = 1) => {
      const r = el.getBoundingClientRect();
      if (!r.height) return;
      const t = (r.top - scr.top) / SC, h = r.height / SC;
      for (let k = 0; k < n; k++) out.push([t + (k * h) / n, t + ((k + 1) * h) / n]);
    };
    $$("#v-term .tr").forEach((el) => {
      if (el.querySelector(".tr")) return;
      if (!el.textContent.trim()) return;
      caja(el, Math.max(1, Math.round(el.getBoundingClientRect().height / SC / LH)));
    });
    ["#v-panel .p-h", "#v .v-title"].forEach((q) => caja($(q)));
    return out;
  };
  const estado = (mapa, mostrar = [], ocultar = []) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    let lineas = [];
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termB: ["#v-term", 0.5, 1], termT: ["#v-term", 0, 0], fl: ["#flow", 0, 0],
                        izq: ["#flow", 0, 0], tt: ["#v .v-title", 0.5, 1] }, {
      mostrar, antes: () => { ocultos.forEach((e) => (e.style.display = "none")); lineas = cajas(); },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    const falta = r.fin.y - (r.termB.y - 6), off = (((r.fl.y - r.termT.y) % LH) + LH) % LH;
    r.sobra = falta > 0 ? off + LH * Math.ceil((falta - off) / LH - 1e-6) : 0;
    r.lines = lineas;
    r.rem = (r.termB.y - r.termT.y) % LH;
    return r;
  };
  const AGV = [...AGS.map((g) => `#${g}`), ...AGS.map((g) => `#${g}-s0`)];
  const s0 = estado({ p5: ["#p-r5", 0, 0], ib: ["#inw", 0, 1] });
  const s1 = estado({ u2: ["#u2", 0, 0], spin: ["#t-spin", 0, 1] }, ["#u2", "#t-spin", "#in-vacio"], ["#in-dale"]);
  const s2 = estado({ u2: ["#u2", 0, 0], lan: ["#t-lan", 0, 1], spin: ["#t-spin", 0, 1], w1: ["#ag-w-1", 0, 0] },
    ["#u2", ...AGV, "#t-lan", "#t-spin", "#in-vacio"], ["#in-dale"]);
  const okV = AGS.map((g) => `#${g}-ok`);
  const s3 = estado({
    u2: ["#u2", 0, 0], lan: ["#t-lan", 0, 1], wa: ["#t-wa", 0, 1], spin: ["#t-spin", 0, 1],
    ...Object.fromEntries(AGS.flatMap((g) => [[g + "T", [`#${g}-1`, 0, 0]], [g + "B", [`#${g}-2`, 0, 1]], [g + "R", [`#${g}-ok`, 1, 0.5]]])),
    cal: ["#x-cal .ex-n", 0.5, 0.5], exT: ["#x-en", 0, 0],
  }, ["#u2", ...AGS.map((g) => `#${g}`), "#t-lan", "#t-web", "#t-wa", "#t-spin", "#in-vacio", "#x-ig", "#x-cal", "#x-wb", "#x-idx", "#x-css", "#x-wa", "#x-gu"], ["#in-dale"]);
  const L = s0.izq.x;                                              // borde izquierdo del texto de la terminal
  const TOPMIN = s0.tt.y;
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));
  const R100 = L + 100 * CW;
  const marco = (t, st, s, top, bot, d = 0.9, izq = null) => {
    const ls = st.lines.map(([a, b]) => [a - st.sobra, b - st.sobra]);
    top -= st.sobra; bot -= st.sobra;
    let Hh = VH / s;
    let vt = bot - top + 36 <= Hh ? (top + bot) / 2 - Hh / 2 : top - 14;
    for (let k = 0; k < 8; k++) {
      vt = Math.max(TOPMIN, Math.min(VH - Hh, vt));
      const cT = ls.find(([a, b]) => a < vt - 0.5 && b > vt + 0.5);
      if (cT) { vt = cT[0]; continue; }
      const cB = ls.find(([a, b]) => a < vt + Hh - 0.5 && b > vt + Hh + 0.5);
      if (cB) { Hh = cB[1] - vt; if (vt + Hh > VH) vt = VH - Hh; continue; }
      break;
    }
    const libre = (y) => !ls.some(([a, b]) => a < y - 0.5 && b > y + 0.5);
    if (libre(vt + Hh + 6) && vt + Hh + 6 <= VH) Hh += 6;
    if (libre(vt - 6) && vt - 6 >= TOPMIN) { vt -= 6; Hh += 6; }
    M.camL(CAM, t, VH / Hh, izq === null ? L : izq, vt + Hh / 2, d);
  };
  const scroll = (s, t, d = 0) => (d ? tl.to("#flow", { y: -s.sobra, duration: d, ease: "power2.out" }, t) : tl.set("#flow", { y: -s.sobra }, t));

  tl.set("#v-term", { clipPath: `inset(0 0 ${s0.rem}px 0)` }, 0);
  M.ocultar("#cur", 0);
  scroll(s0, 0);
  // ---------- 0 · "¿Lo lanzo así?" + "Dale." escrito → Enter ----------
  marco(0, s0, ajusta(R100, 2.0), s0.p5.y, s0.ib.y, 0);
  const tE = 0.9;
  M.enter(tE);
  M.off("#in-dale", tE); M.on("#in-vacio", tE);
  M.on(["#u2", "#t-spin"], tE);
  scroll(s1, tE);
  marco(tE + 0.1, s1, ajusta(R100, 2.0), s1.u2.y - 4 * LH, s1.spin.y, 0.6);

  // ---------- 1 · los tres agentes (desfase real: 0 · 9 · 18 s) con su herramienta real ----------
  const K = 0.19, T0 = 1.7;
  const R = (r) => T0 + r * K;                                     // segundo real → segundo de video
  const INI = { "ag-w": 0, "ag-i": 9, "ag-a": 18 };
  const HERR = { "ag-w": [2, 8, 11, 47, 77, 81], "ag-i": [11, 13, 41, 149], "ag-a": [20, 26, 80, 83] };
  const FIN = { "ag-w": 96, "ag-i": 164, "ag-a": 98 };
  AGS.forEach((g) => {
    const ti = R(INI[g]);
    M.lineas([`#${g}`], ti);
    HERR[g].forEach((r, k) => {
      const tk = Math.max(ti, R(r));
      if (k) M.off(`#${g}-s${k - 1}`, tk);
      M.on(`#${g}-s${k}`, tk, "inline");
    });
    const tf = R(FIN[g]);
    M.off(`#${g}-s${HERR[g].length - 1}`, tf);
    M.on(`#${g}-ok`, tf, "inline");
    M.clase(`#${g}-d`, tf, "dot ok");
    M.sonido(tf, "listo", { db: -6 });
    // el punto parpadea mientras el agente trabaja
    for (let t = ti + 0.4; t < tf - 0.3; t += 0.8) { tl.set(`#${g}-d`, { opacity: 0.35 }, t); tl.set(`#${g}-d`, { opacity: 1 }, t + 0.4); }
    tl.set(`#${g}-d`, { opacity: 1 }, tf);
  });
  const tLan = R(18) + 0.6;
  M.respuesta("#t-lan", tLan);
  M.off("#sp-a", R(0)); M.on("#sp-b", R(0), "inline");
  scroll(s2, R(0));
  // reloj del spinner: tiempo real desde que arranca el primer agente (un span por segundo real)
  for (let v = 1; v <= 164; v++) { M.off(`#tm-${v - 1}`, R(v)); M.on(`#tm-${v}`, R(v), "inline"); }
  M.spin("sp", tE, R(164) + 0.01);
  // el explorador se llena en el orden real (cada carpeta aparece con su primer archivo, desplegada)
  const APARECE = [[47, ["#x-wb", "#x-idx"]], [77, ["#x-css"]], [80, ["#x-wa", "#x-gu"]], [149, ["#x-ig", "#x-cal"]]];
  APARECE.forEach(([r, sels]) => { M.on(sels, R(r), "flex"); M.archivo(sels[sels.length - 1], R(r)); });
  // avisos reales del orquestador cuando terminan la web y WhatsApp
  M.respuesta("#t-web", R(96) + 0.5);
  M.respuesta("#t-wa", R(98) + 1.0);
  tl.set("#flow", { y: -s3.sobra }, R(96) + 0.5);

  // cámara: cerca de las filas de los agentes, con cortes al explorador cuando aparece cada archivo
  const sAg = ajusta(R100, 2.1);
  const agentes = (t, st, d = 0.8) => marco(t, st, sAg, st.u2.y, st.spin.y, d);
  // explorador + terminal enteros a lo ancho (como el Día 4): arriba el árbol de entrega/, nada cortado por la derecha
  const sEx = Math.min(1.5, (1920 - 20) / ((L + 100 * CW + 12) * SC));
  const pe = M.medir({ b: ["#x-pr", 0, 1] },
    { antes: () => ["#x-ig", "#x-cal", "#x-wb", "#x-idx", "#x-css", "#x-wa", "#x-gu"].forEach((q) => ($(q).style.display = "flex")) });
  ["#x-ig", "#x-cal", "#x-wb", "#x-idx", "#x-css", "#x-wa", "#x-gu"].forEach((q) => ($(q).style.display = "none"));
  const exp = (t, st, d = 0.8) => marco(t, st, sEx, TOPMIN, Math.max(pe.b.y + 30, TOPMIN + VH / sEx - 20), d, 0);
  agentes(R(0) + 0.1, s2, 0.9);                                    // los tres aparecen casi juntos
  const fx = s3.fl.x;
  const box = (st, g) => ({ left: L - fx - 8, width: 100 * CW + 16, top: st[g + "T"].y - st.fl.y - 3, height: st[g + "B"].y - st[g + "T"].y + 6 });
  const s2b = estado(Object.fromEntries(AGS.flatMap((g) => [[g + "T", [`#${g}-1`, 0, 0]], [g + "B", [`#${g}-2`, 0, 1]]])),
    ["#u2", ...AGV, "#t-lan", "#t-spin", "#in-vacio"], ["#in-dale"]);
  const tX = 6.9;                                                  // uno arma la página · otro planea Instagram · otro escribe WhatsApp
  AGS.forEach((g, i) => {
    const t = tX + i * 1.1;
    if (i === 0) { tl.set("#fbox", box(s2b, g), t); tl.to("#fbox", { opacity: 1, duration: 0.3 }, t); }
    else tl.to("#fbox", { ...box(s2b, g), duration: 0.4, ease: "power2.inOut" }, t);
  });
  tl.to("#fbox", { opacity: 0, duration: 0.25 }, tX + 3.3);
  exp(R(47) - 0.6, s2);                                            // aparece web/index.html
  agentes(R(47) + 2.0, s2);
  exp(R(77) - 0.6, s2);                                            // web/styles.css y whatsapp/guia…
  agentes(R(98) - 0.4, s3);                                        // Done de la web y de WhatsApp + avisos
  const tI = R(120);                                               // Instagram sigue escribiendo su calendario
  exp(R(149) - 0.6, s3);                                           // instagram/calendario_diciembre.md
  const tD = R(149) + 1.6;
  const sD = ajusta(R100, 2.4);
  marco(tD, s3, sD, s3["ag-wT"].y, s3.spin.y, 0.9);               // los tres Done y el reloj
  // recuadros en los tiempos de cada agente (verde suave)
  const tB = R(164) + 0.4;
  AGS.forEach((g, i) => {
    const t = tB + i * 0.35;
    const largo = Math.max($(`#${g}-1`).textContent.length, 5 + $(`#${g}-ok`).textContent.length);   // Agent(…) y ⎿ Done (…)
    const c = { left: L - fx - 6, width: largo * CW + 14, top: s3[g + "T"].y - s3.fl.y - 3, height: s3[g + "B"].y - s3[g + "T"].y + 6 };
    const id = `#fb-${g}`;
    tl.set(id, c, t); tl.to(id, { opacity: 1, duration: 0.3 }, t);
  });

  // ---------- 2 · la tarjeta: a la vez frente a uno por uno ----------
  const tC = tB + 3.2;                                             // ≈ 36.8 s
  M.fin("#cmp", tC, 0.5);
  M.sonido(tC, "whoosh", { db: -6 });
  tl.fromTo("#rec .eq-rc", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out", stagger: 0.25 }, tC + 0.3);
  // fila A: las tres barras crecen a la vez (cada una desde su arranque real)
  const BA = [["#bp-web", 0, 96], ["#bp-ig", 9, 155], ["#bp-wa", 18, 80]];
  const GA = 2.6 / 164;                                            // 164 s reales en 2,6 s
  BA.forEach(([s, x0, d]) => tl.to(s, { scaleX: 1, duration: d * GA, ease: "none" }, tC + 0.8 + x0 * GA));
  M.pop("#ga-n", tC + 0.8 + 164 * GA, 0.4);
  M.exito(tC + 0.8 + 164 * GA);
  // fila B: una detrás de otra
  const tS = tC + 6.0;
  const GB = 5.2 / 331;
  let acc = 0;
  [["#bs-web", 96], ["#bs-ig", 155], ["#bs-wa", 80]].forEach(([s, d]) => { tl.to(s, { scaleX: 1, duration: d * GB, ease: "none" }, tS + acc * GB); acc += d; });
  M.pop("#gb-n", tS + 331 * GB, 0.4);
  tl.to("#corte", { opacity: 1, duration: 0.4 }, tS + 331 * GB + 1.0);
  window.__t06 = { tE, T0, tLan, tX, tI, tD, sD, tB, tC, tS, fin: tS + 331 * GB + 1.4, wD: R(96), aD: R(98), iD: R(164) };
});
