// v2_08 · El prompt. Tiempos desde 0, sincronizados con beats/v2_08.txt (palabra a palabra en beats/linea.json).
// Todo lo que mira la cámara o el cursor sale de M.medir.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam", CUR = "cur";
  const $ = (s) => document.querySelector(s);
  const SC = 1.25, DUR = 36.6;

  // ---------- tramos del prompt ↔ lo que ella dice ----------
  // 0 "actúa como el director comercial de nuestra agencia" (1.29–3.67)
  // 1 "dónde está la información del cliente, lo que necesita y qué queremos conseguir" (4.0–9.9)
  // 2 "que utilice nuestra anterior propuesta como referencia" (11.8–15.06)
  // 3 "que consulte las tarifas" (15.07–16.29)
  // 4 "que genere una propuesta profesional con nuestra marca" (16.4–18.8)
  // 5 límites, mientras dice "hay una instrucción…" (18.9–20.5)
  // 6 "si te falta información, pregúntame antes de…" (22.58–25.74) → ORO
  const TR = [[1.25, 3.85], [4.0, 9.85], [11.45, 14.75], [14.85, 16.3], [16.4, 18.8], [18.9, 20.5], [22.55, 25.5]];

  // ---------- medición ----------
  const m = {};
  M.medir({}, {
    antes: (P) => {
      m.inL = P("#in-txt", 0, 0.5).x;          // borde izquierdo del texto del prompt
      m.boxL = P("#in", 0, 0.5).x; m.boxR = P("#in", 1, 0.5).x;
      m.click = P("#in-ph", 0.25, 0.5);
      $("#in-ph").style.display = "none"; $("#in-c0").style.display = "none"; $("#in-c").style.display = "inline-block";
      // fondo de la caja (con la línea de ayuda) al terminar cada tramo
      m.bot = TR.map((_, k) => {
        document.querySelectorAll(`#p${k} .c`).forEach((c) => { c.style.display = "inline"; });
        return P("#in", 0.5, 1).y;
      });
      m.txtTop = P("#in-txt", 0.5, 0).y;
      // bordes entre líneas del editor y el borde del panel: el borde superior del cuadro cae siempre en uno de ellos
      m.cortes = [...document.querySelectorAll("#ed .cl")].map((el) => P("#" + el.id, 0, 0).y).concat([P("#v-panel", 0.5, 0).y]);
      m.panelTop = P("#v-panel", 0.5, 0).y;
      // la frase de oro (ya escrita): sus renglones
      const R = $("#oro").getClientRects(), S = $(".screen").getBoundingClientRect();
      m.oroN = R.length;
      const r0 = R[0], r1 = R[R.length - 1];
      m.oro = { l: (Math.min(...[...R].map((r) => r.left)) - S.left) / SC, r: (Math.max(...[...R].map((r) => r.right)) - S.left) / SC,
                t: (r0.top - S.top) / SC, b: (r1.bottom - S.top) / SC };
      document.querySelectorAll("#in-txt .c").forEach((c) => { c.style.display = ""; });
      $("#in-ph").style.display = ""; $("#in-c0").style.display = ""; $("#in-c").style.display = "";
    },
  });

  // el encuadre final depende de que la frase de oro quepa en un solo renglón (17 px y explorador de 280 px en el .py)
  if (m.oroN !== 1) throw new Error("v2_08: la frase de oro se partió en " + m.oroN + " renglones");

  // zoom de escritura: el más grande que deja ver la caja entera de lado a lado
  const ST = Math.min(1.35, (1920 - 60) / ((m.boxR - m.boxL + 10) * SC));
  // la caja queda con su borde inferior a `baja` px reales del cuadro (lo de abajo es terminal vacía + la nota)
  const ycPara = (bot, s, baja = 800) => bot - (baja - 540) / (SC * s);
  // ajusta un centro vertical para que el borde superior del cuadro no corte una línea del editor
  const snap = (yc, s) => {
    const top = yc - 540 / (SC * s);
    const c = m.cortes.filter((y) => y >= top - 1).sort((a, b) => a - b)[0];
    return c == null ? yc : c - 1 + 540 / (SC * s);
  };
  const camTxt = (t, k, d = 0.9) => M.camL(CAM, t, ST, m.boxL - 8, snap(ycPara(m.bot[k], ST), ST), d);

  // ---------- 0 · plano general ya armado: VS Code, BizzGrowth y Claude Code esperando ----------
  M.curIn(CUR, 0.15, { x: m.click.x + 420, y: m.click.y - 190 });
  M.curTo(CUR, 0.3, m.click, 0.65);
  M.clic(CUR, 1.05);
  camTxt(0.45, 1, 1.0);

  // nota de la descripción (fuera de la cámara: no se agranda con el zoom)
  tl.fromTo("#pdesc", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 1.6);
  tl.fromTo("#pdesc .pdesc-fl", { y: -4 }, { y: 4, duration: 0.55, yoyo: true, repeat: 5, ease: "sine.inOut" }, 2.1);

  // ---------- 1 · el prompt, tramo a tramo, al ritmo de su voz ----------
  M.parpadeo("#in-c0", 0, TR[0][0], 0);
  M.off("#in-ph", TR[0][0]); M.off("#in-c0", TR[0][0]);
  M.on("#in-c", TR[0][0], "inline-block");
  TR.forEach(([a, b], k) => {
    const n = document.querySelectorAll(`#p${k} .c`).length;
    M.type(`#p${k}`, a, (b - a) / n);
    tl.set("#in-c", { opacity: 1 }, a);
    const sig = TR[k + 1] ? TR[k + 1][0] : null;
    if (sig != null && sig - b > 0.45) M.parpadeo("#in-c", b + 0.1, sig, 1);
  });
  // la cámara baja con la caja cuando el texto pide un renglón más
  camTxt(TR[3][0] - 0.2, 3, 0.8);
  camTxt(TR[5][0] - 0.1, 5, 0.8);

  // ---------- 2 · "le prestes mucha atención": la cámara se acerca al renglón donde va la última frase ----------
  // (la frase cae entera en el último renglón: encuadre anclado al borde izquierdo de la caja, sin cortar su inicio)
  const oroY = (m.oro.t + m.oro.b) / 2;
  const sMax = (1920 - 36 - 170) / ((m.oro.r - (m.boxL - 8)) * SC);
  // borde superior del cuadro justo en el borde del panel (sin restos del editor): banner, prompt y la frase abajo
  const camOro = (t, s, d) => { const k = Math.min(s, sMax); M.camL(CAM, t, k, m.boxL - 8, m.panelTop + 1 + 540 / (SC * k), d); };
  camOro(21.3, 1.7, 1.0);

  // ---------- 3 · escrita: resaltado en oro y zoom grande sostenido mientras insiste ----------
  const tOro = TR[6][1] + 0.15;
  M.parpadeo("#in-c", TR[6][1] + 0.1, null, 1);
  M.clase("#oro", tOro, "e08-oro e08-b");
  tl.fromTo("#oro", { "--p": 0 }, { "--p": 100, duration: 0.8, ease: "power2.inOut" }, tOro);
  tl.to(["#p0", "#p1", "#p2", "#p3", "#p4", "#p5"], { opacity: 0.62, duration: 0.6 }, tOro + 0.2);
  camOro(tOro - 0.1, 2.0, 1.0);
  camOro(tOro + 1.0, 2.15, DUR - tOro - 1.2);   // acercamiento lento, sin cortes, hasta el final
});
