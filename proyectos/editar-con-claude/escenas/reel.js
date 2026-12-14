const PAL = [{"w": "Este", "s": 0.25, "e": 0.56}, {"w": "reel", "s": 0.56, "e": 0.869}, {"w": "no", "s": 0.869, "e": 1.075}, {"w": "lo", "s": 1.075, "e": 1.28}, {"w": "edit\u00e9", "s": 1.28, "e": 1.642}, {"w": "yo.", "s": 1.642, "e": 1.847}, {"w": "Lo", "s": 2.187, "e": 2.392}, {"w": "edit\u00f3", "s": 2.392, "e": 2.754}, {"w": "Claude", "s": 2.754, "e": 3.169}, {"w": "Code,", "s": 3.169, "e": 3.478}, {"w": "y", "s": 3.618, "e": 3.771}, {"w": "solo", "s": 3.771, "e": 4.081}, {"w": "se", "s": 4.081, "e": 4.286}, {"w": "lo", "s": 4.286, "e": 4.491}, {"w": "ped\u00ed", "s": 4.491, "e": 4.801}, {"w": "en", "s": 4.801, "e": 5.006}, {"w": "espa\u00f1ol.", "s": 5.006, "e": 5.473}, {"w": "Le", "s": 5.813, "e": 6.018}, {"w": "paso", "s": 6.018, "e": 6.328}, {"w": "mis", "s": 6.328, "e": 6.585}, {"w": "tomas", "s": 6.585, "e": 6.947}, {"w": "en", "s": 6.947, "e": 7.152}, {"w": "crudo:", "s": 7.152, "e": 7.514}, {"w": "corta", "s": 7.754, "e": 8.116}, {"w": "los", "s": 8.116, "e": 8.374}, {"w": "silencios,", "s": 8.374, "e": 8.945}, {"w": "quita", "s": 9.085, "e": 9.447}, {"w": "las", "s": 9.447, "e": 9.705}, {"w": "retomas", "s": 9.705, "e": 10.171}, {"w": "y", "s": 10.171, "e": 10.324}, {"w": "se", "s": 10.324, "e": 10.529}, {"w": "queda", "s": 10.529, "e": 10.891}, {"w": "con", "s": 10.891, "e": 11.149}, {"w": "la", "s": 11.149, "e": 11.354}, {"w": "\u00faltima", "s": 11.354, "e": 11.768}, {"w": "toma", "s": 11.768, "e": 12.078}, {"w": "buena.", "s": 12.078, "e": 12.44}, {"w": "Le", "s": 12.78, "e": 12.985}, {"w": "ense\u00f1o", "s": 12.985, "e": 13.399}, {"w": "reels", "s": 13.399, "e": 13.761}, {"w": "que", "s": 13.761, "e": 14.019}, {"w": "me", "s": 14.019, "e": 14.224}, {"w": "gustan:", "s": 14.224, "e": 14.638}, {"w": "mide", "s": 14.878, "e": 15.188}, {"w": "su", "s": 15.188, "e": 15.393}, {"w": "ritmo,", "s": 15.393, "e": 15.755}, {"w": "sus", "s": 15.895, "e": 16.153}, {"w": "subt\u00edtulos", "s": 16.153, "e": 16.776}, {"w": "y", "s": 16.776, "e": 16.929}, {"w": "sus", "s": 16.929, "e": 17.187}, {"w": "colores,", "s": 17.187, "e": 17.653}, {"w": "y", "s": 17.793, "e": 17.946}, {"w": "los", "s": 17.946, "e": 18.204}, {"w": "copia.", "s": 18.204, "e": 18.566}, {"w": "Tiene", "s": 18.906, "e": 19.268}, {"w": "m\u00e1s", "s": 19.268, "e": 19.525}, {"w": "de", "s": 19.525, "e": 19.73}, {"w": "ochenta", "s": 19.73, "e": 20.197}, {"w": "efectos:", "s": 20.197, "e": 20.663}, {"w": "whip,", "s": 20.903, "e": 21.213}, {"w": "crash", "s": 21.353, "e": 21.715}, {"w": "zoom,", "s": 21.715, "e": 22.025}, {"w": "punch-in,", "s": 22.165, "e": 22.632}, {"w": "cambio", "s": 22.772, "e": 23.186}, {"w": "de", "s": 23.186, "e": 23.391}, {"w": "fondo,", "s": 23.391, "e": 23.753}, {"w": "pantallas", "s": 23.893, "e": 24.464}, {"w": "de", "s": 24.464, "e": 24.67}, {"w": "Mac", "s": 24.67, "e": 24.927}, {"w": "reales.", "s": 24.927, "e": 25.341}, {"w": "\u00bfY", "s": 25.681, "e": 25.834}, {"w": "esta", "s": 25.834, "e": 26.144}, {"w": "voz?", "s": 26.144, "e": 26.401}, {"w": "Tampoco", "s": 26.741, "e": 27.208}, {"w": "la", "s": 27.208, "e": 27.413}, {"w": "grab\u00e9.", "s": 27.413, "e": 27.775}, {"w": "Es", "s": 28.115, "e": 28.32}, {"w": "mi", "s": 28.32, "e": 28.526}, {"w": "voz", "s": 28.526, "e": 28.783}, {"w": "clonada.", "s": 28.783, "e": 29.25}, {"w": "Comenta", "s": 29.59, "e": 30.056}, {"w": "qu\u00e9", "s": 30.056, "e": 30.314}, {"w": "video", "s": 30.314, "e": 30.676}, {"w": "quieres", "s": 30.676, "e": 31.142}, {"w": "que", "s": 31.142, "e": 31.4}, {"w": "edite.", "s": 31.4, "e": 31.762}];
const INFO = {"whip": {"n": 20, "pico": 10}, "crash-zoom": {"n": 20, "pico": 10}, "zoom-blur": {"n": 20, "pico": 10}, "punch-in": {"n": 30, "pico": 26}, "bg-replace": {"n": 36, "pico": 3}, "mosaico": ["captions", "whip", "kinetic", "crash-zoom", "light-leak", "headline-box", "zoom-through", "bg-replace", "punch-in", "glitch", "spotlight", "split-screen", "counter", "zoom-blur", "film-look", "lower-third", "rgb-split", "orbit", "phone-fan", "backdrop-word", "flash", "led-sign", "tier-list", "reel-frame"]};
const FIN = 32.71;
const CAPS = [[0, 5, 5, 5, "abajo"], [6, 9, 8, 9, "arriba"], [10, 16, 16, 16, "arriba"], [17, 22, 22, 22, "arriba"], [23, 25, 25, 25, "arriba"], [26, 28, 28, 28, "arriba"], [29, 36, 35, 36, "arriba"], [37, 42, 39, 39, "arriba"], [43, 45, 45, 45, "arriba"], [46, 47, 47, 47, "arriba"], [48, 50, 50, 50, "arriba"], [51, 53, 53, 53, "arriba"], [54, 58, 57, 57, "arriba"], [59, 59, 59, 59, "arriba"], [60, 61, 60, 61, "arriba"], [62, 62, 62, 62, "arriba"], [63, 65, 65, 65, "arriba"], [66, 69, 68, 68, "arriba"], [70, 72, 72, 72, "arriba"], [73, 75, 75, 75, "arriba"], [76, 79, 79, 79, "arriba"], [80, 85, 80, 80, "abajo"]];
const SEG = [["b0", 25.5, 25.95, "listo", "b"], ["g1", 25.95, 26.45, "0,5 s", "g"], ["b1", 26.45, 27.45, "yo en mi caso", "b"], ["r", 27.45, 28.4, "vamos a,", "r"], ["g2", 28.4, 29.8, "silencio 1,4 s", "g"], ["b3", 29.8, 32.85, "vamos a buscar unas p\u00e1ginas web como de referencia", "b"]];
// Línea de tiempo del reel. Todos los tiempos salen de PAL (palabras.json): con la voz real se regenera y todo se mueve solo.
const w = (i) => PAL[i].s, we = (i) => PAL[i].e;
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const T1 = w(6) - 0.08, T2 = w(17) - 0.08, T3 = w(37) - 0.08, T4 = w(54) - 0.08, T5 = w(70) - 0.08, T6 = w(80) - 0.08;
const CUT3 = w(29) - 0.04;            // la placa pasa de la toma en crudo a la toma buena (mismo valor en placa.py)

Promise.all(['700 104px "Tinos CC"', '700 58px "Inter CC"', '600 26px "Inter CC"', '400 29px "JetBrains Mono"', '600 26px "JetBrains Mono"']
  .map((f) => document.fonts.load(f))).then(() => Motor.iniciar("escena", (M) => {
  const tl = M.tl, S = M.sonido;
  const E = "power3.out";
  // ---------------------------------------------------------------- estado inicial
  gsap.set(".cap:not(.mini)", { xPercent: -50, yPercent: -50 });
  gsap.set(".res .cap", { xPercent: -50, yPercent: -50, scale: 0.55 });
  ["#s2", "#s3", "#s4", "#s5", "#s6", "#s7"].forEach((s) => tl.set(s, { autoAlpha: 0 }, 0));

  {   // tachar el "yo"
    const r = $("#w5").getBoundingClientRect(), R = $("#R").getBoundingClientRect();
    gsap.set("#strk", { left: r.left - R.left - 6, top: r.top - R.top + r.height * 0.52, width: r.width + 12 });
    tl.to("#strk", { scaleX: 1, duration: 0.18, ease: "power2.out" }, we(5) + 0.06);
    S(we(5) + 0.06, "zap", { db: -4 });
    tl.set("#strk", { opacity: 0 }, T1);
  }
  // ---------------------------------------------------------------- subtítulos
  const starts = CAPS.map(([a]) => w(a) - 0.06);
  CAPS.forEach(([a, b], k) => {
    const el = "#cap" + k, t0 = starts[k], t1 = k + 1 < CAPS.length ? starts[k + 1] : FIN + 1;
    tl.fromTo(el, { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.12, ease: E }, t0);
    tl.set(el, { opacity: 0 }, t1);
    for (let i = a; i <= b; i++) tl.set("#w" + i, { opacity: 1 }, w(i) - 0.02);
  });

  // ---------------------------------------------------------------- 1 · gancho: la toma en crudo se edita sola
  tl.set("#chip1a", { opacity: 1 }, 0);
  tl.to("#chip1a", { opacity: 0, scale: 0.8, duration: 0.12 }, 0.34);
  tl.fromTo("#chip1b", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.2)" }, 0.38);
  S(0.33, "whoosh", { db: -4 }); S(0.4, "pop");
  tl.to("#chip1b", { opacity: 0, duration: 0.1 }, T1 - 0.2);

  // ---------------------------------------------------------------- 2 · Claude Code recibe el pedido (whip desde la derecha)
  tl.set("#s2", { autoAlpha: 1 }, T1 - 0.22);
  tl.fromTo("#s2", { x: 1080, skewX: -8, filter: "blur(18px)" }, { x: 0, skewX: 0, filter: "blur(0px)", duration: 0.24, ease: "power3.out" }, T1 - 0.22);
  S(T1 - 0.24, "whip");
  tl.set("#s1", { autoAlpha: 0 }, T1);
  const ks = $$("#typ .k"), t0 = T1 + 0.25, tEnd = we(16) - 0.15;
  {
    const raw = []; let acc = 0;
    ks.forEach((k, i) => { raw.push(acc); acc += 0.75 + 0.5 * Math.abs(Math.sin(i * 2.17)) + (k.textContent === " " ? 0.5 : 0); });
    ks.forEach((k, i) => tl.set(k, { visibility: "visible" }, t0 + (raw[i] / acc) * (tEnd - t0)));
  }
  // la caja de entrada se mueve sola mientras se escribe: el caret sigue al texto (va en flujo, al final)
  S(t0, "teclado", { dur: tEnd - t0 });
  const tEnter = tEnd + 0.1;
  S(tEnter, "enter");
  tl.set("#typ", { display: "none" }, tEnter);
  tl.set(["#umsg", "#out1", "#out2"], { display: "block" }, tEnter);
  tl.fromTo("#umsg", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.18 }, tEnter);
  tl.fromTo("#out1", { opacity: 0 }, { opacity: 1, duration: 0.12 }, tEnter + 0.22);
  tl.fromTo("#out2", { opacity: 0 }, { opacity: 1, duration: 0.12 }, tEnter + 0.4);
  S(tEnter + 0.22, "linea");
  const gl = ["✻", "✽", "✶", "✳", "✢", "·"];
  for (let t = tEnter + 0.4, i = 0; t < T2; t += 0.1, i++) tl.set("#spg", { innerText: gl[i % gl.length] }, t);
  tl.fromTo("#cm2", { scale: 1 }, { scale: 1.06, duration: tEnter - T1, ease: "none" }, T1);
  tl.to("#cm2", { scale: 2.6, filter: "blur(10px)", duration: 0.22, ease: "power3.in" }, T2 - 0.22);
  S(T2 - 0.22, "whoosh");
  tl.set("#s2", { autoAlpha: 0 }, T2);

  // ---------------------------------------------------------------- 3 · cortar: silencios, retomas, la toma buena
  tl.set("#s3", { autoAlpha: 1 }, T2);
  tl.fromTo("#cover3", { scaleX: 1 }, { scaleX: 0, duration: 0.26, ease: "power3.inOut" }, T2);
  tl.fromTo("#tlp", { y: 160, opacity: 0 }, { y: 0, opacity: 1, duration: 0.3, ease: E }, T2 + 0.04);
  tl.fromTo("#chip3a", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, T2 + 0.2);
  S(T2 + 0.06, "ventana");
  const PX = 121.6, tCorta = w(23) - 0.06;
  tl.fromTo("#ph", { x: 0 }, { x: (tCorta - T2) * PX, duration: tCorta - T2, ease: "none" }, T2);
  tl.set("#ph", { opacity: 0 }, tCorta);
  ["g1", "g2"].forEach((g, i) => {   // los silencios se marcan en rojo…
    const z = document.createElement("div"); z.className = "redz"; z.id = "rz-" + g; $("#sg-" + g + " .in").appendChild(z);
    tl.to("#rz-" + g, { opacity: 1, duration: 0.14 }, tCorta + i * 0.1);
  });
  S(tCorta, "tic"); S(tCorta + 0.1, "tic");
  const tSil = w(25) + 0.1;            // …y se borran al decir "silencios"
  tl.to("#sg-g1", { width: 0, duration: 0.28, ease: "power2.inOut" }, tSil);
  tl.to("#sg-g2", { width: 0, duration: 0.32, ease: "power2.inOut" }, tSil + 0.14);
  S(tSil + 0.05, "clic"); S(tSil + 0.2, "clic");
  tl.fromTo("#lab-r", { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.14 }, w(26));
  tl.to("#tach", { scaleX: 1, duration: 0.22, ease: "power2.out" }, w(26) + 0.1);
  S(w(26) + 0.1, "zap", { db: -5 });
  tl.to("#sg-r", { width: 0, duration: 0.3, ease: "power2.inOut" }, w(28) + 0.15);
  S(w(28) + 0.18, "clic");
  tl.set("#tlh-d", { innerText: "4,5 s" }, w(28) + 0.4);
  // la toma buena: la placa salta a la última toma completa
  const b3x = (0.45 + 1.0) * PX;
  tl.set("#ph", { opacity: 1, x: b3x + (29.82 - 29.8) * PX }, CUT3);
  tl.to("#ph", { x: b3x + (29.82 - 29.8 + T3 - CUT3) * PX, duration: T3 - CUT3, ease: "none" }, CUT3);
  tl.to("#sg-b3 .blk", { backgroundColor: "#8E3DE2", duration: 0.2 }, w(34));
  tl.to("#sg-b3 .blk span", { color: "#ffffff", duration: 0.2 }, w(34));
  tl.to("#sg-b3 .wav i", { backgroundColor: "#B24BF0", duration: 0.2 }, w(34));
  tl.to("#chip3a", { opacity: 0, duration: 0.1 }, w(35) - 0.1);
  tl.fromTo("#chip3b", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.2)" }, w(35));
  S(w(35), "exito");

  // ---------------------------------------------------------------- 4 · mide el estilo (measure_style) y lo copia
  tl.set("#s4", { autoAlpha: 1 }, T3 - 0.24);
  tl.fromTo("#s4", { y: 1920, filter: "blur(16px)" }, { y: 0, filter: "blur(0px)", duration: 0.26, ease: "power3.out" }, T3 - 0.24);
  S(T3 - 0.26, "whip");
  tl.set("#s3", { autoAlpha: 0 }, T3);
  [["#rc0", -8, 30], ["#rc1", 0, 0], ["#rc2", 8, 30]].forEach(([r, rot, dy], i) => {
    const t = i === 0 ? T3 - 0.04 : w(39) - 0.1 + (i - 1) * 0.14;
    tl.fromTo(r, { opacity: 0, y: dy + 140, rotation: rot * 2, scale: 0.85 }, { opacity: 1, y: dy, rotation: rot, scale: 1, duration: 0.3, ease: "back.out(1.6)" }, t);
    S(t + 0.02, "pop", { db: -3 });
  });
  tl.fromTo("#ficha", { opacity: 0, y: 120 }, { opacity: 1, y: 0, duration: 0.28, ease: E }, w(43) - 0.1);
  tl.fromTo("#scan", { opacity: 1, top: 470 }, { top: 1030, duration: 0.55, ease: "power1.inOut", immediateRender: false }, w(43));
  tl.to("#scan", { opacity: 0, duration: 0.1 }, w(43) + 0.55);
  S(w(43), "whoosh", { db: -10 });
  [["#f1", 45], ["#f2", 47], ["#f3", 50]].forEach(([f, i]) => {
    tl.to(f, { opacity: 1, borderLeftColor: "#B24BF0", duration: 0.14 }, w(i) - 0.04);
    S(w(i) - 0.04, "tic");
  });
  const tCop = w(53) - 0.12;
  [["#rc0", 270], ["#rc1", 0], ["#rc2", -270]].forEach(([r, dx]) => tl.to(r, { x: dx, rotation: 0, scale: 0.7, opacity: 0, duration: 0.3, ease: "power3.in" }, tCop));
  tl.to("#ficha", { y: -360, scale: 0.4, opacity: 0, duration: 0.3, ease: "power3.in" }, tCop);
  S(tCop, "whoosh", { db: -6 });
  tl.fromTo("#res", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.7)" }, tCop + 0.22);
  tl.fromTo("#okc", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2)" }, tCop + 0.42);
  S(tCop + 0.42, "exito");
  // zoom-through hacia la galería
  tl.to("#res", { scale: 3.2, opacity: 0, duration: 0.24, ease: "power3.in" }, T4 - 0.24);
  tl.to("#okc", { opacity: 0, duration: 0.1 }, T4 - 0.24);
  S(T4 - 0.25, "whoosh");

  // ---------------------------------------------------------------- 5 · galería: vistas previas reales de reel-studio
  tl.set("#s5", { autoAlpha: 1 }, T4 - 0.06);
  tl.set("#s4", { autoAlpha: 0 }, T4);
  tl.fromTo("#s5", { opacity: 0, scale: 1.25 }, { opacity: 1, scale: 1, duration: 0.22, ease: E }, T4 - 0.06);
  tl.fromTo("#luz5", { rotation: 0 }, { rotation: 40, duration: T5 - T4, ease: "none" }, T4);
  for (let i = 0; i < 24; i++) {
    const t = T4 + 0.05 + ((i % 6) + Math.floor(i / 6)) * 0.045;
    tl.fromTo("#mt" + i, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }, t);
  }
  for (let j = 0; j < 6; j++) S(T4 + 0.05 + j * 0.09, "tic", { serie: true, db: -6 });
  tl.to("#mos .mt", { scale: 1.07, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut", stagger: 0.008 }, w(57));
  tl.to("#mos", { scale: 2.4, opacity: 0, duration: 0.24, ease: "power3.in", transformOrigin: "540px 1000px" }, w(59) - 0.28);
  S(w(59) - 0.28, "whoosh");
  const slots = [["whip", w(59) - 0.06], ["crash-zoom", w(60) - 0.06]];
  if (w(62) - w(60) > 0.85) slots.push(["zoom-blur", (w(60) + w(62)) / 2 - 0.06]);
  slots.push(["punch-in", w(62) - 0.06], ["bg-replace", w(63) - 0.06], ["mac", w(66) - 0.06]);
  slots.forEach(([n, t], k) => {
    const t1 = k + 1 < slots.length ? slots[k + 1][1] : T5;
    const el = n === "mac" ? "#macw" : "#fx-" + n;
    tl.fromTo(el, { opacity: 0, x: 720, rotation: 7 }, { opacity: 1, x: 0, rotation: 0, duration: 0.17, ease: "power3.out" }, t);
    S(t - 0.02, "whip", { db: -4 });
    if (k + 1 < slots.length) tl.to(el, { x: -760, rotation: -7, opacity: 0, duration: 0.17, ease: "power3.in" }, t1 - 0.02);
    if (n === "mac") { tl.to("#macw", { scale: 1.05, duration: T5 - t, ease: "none" }, t + 0.17); return; }
    const inf = INFO[n], ini = Math.max(0, Math.min(inf.pico - 4, inf.n - 1));
    for (let f = 0; t + f / 15 < t1 + 0.2; f++) {
      const fr = Math.min(ini + f, inf.n - 1);
      tl.set(el, { backgroundPosition: `${-fr * 540}px 0px` }, t + f / 15);
    }
  });

  // ---------------------------------------------------------------- 6 · la voz clonada (destello de entrada)
  tl.fromTo("#flash", { opacity: 0, scale: 1.25 }, { opacity: 1, scale: 1, duration: 0.1 }, T5 - 0.1);
  tl.to("#flash", { opacity: 0, duration: 0.26 }, T5);
  S(T5 - 0.08, "whoosh", { db: -5 });
  tl.set("#s5", { autoAlpha: 0 }, T5);
  tl.set("#s6", { autoAlpha: 1 }, T5);
  tl.fromTo("#s6", { scale: 1.12, filter: "blur(8px)" }, { scale: 1, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: false }, T5);
  tl.fromTo("#txc", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.26, ease: E }, T5 + 0.04);
  const bars = $$("#wv i");
  const amp = (i) => 0.22 + 0.7 * Math.abs(Math.sin(i * 1.71)) * (0.55 + 0.45 * Math.abs(Math.sin(i * 0.37 + 1)));
  bars.forEach((b, i) => {
    const t = w(72) - 0.05 + Math.abs(i - 21.5) * 0.008;
    tl.to(b, { scaleY: amp(i), duration: 0.2, ease: E }, t);
    const d = 0.15 + 0.03 * (i % 4), n = Math.floor((T6 - t - 0.2) / d);
    tl.to(b, { scaleY: Math.max(0.08, amp((i * 7) % 44) * 0.55), duration: d, repeat: n, yoyo: true, ease: "sine.inOut" }, t + 0.2);
  });
  S(w(72) - 0.05, "pop", { db: -4 });
  tl.fromTo("#mic", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2)" }, w(73) - 0.06);
  S(w(73) - 0.04, "pop");
  tl.to("#slash", { scaleX: 1, duration: 0.18, ease: "power2.out" }, w(75));
  S(w(75), "zap", { db: -4 });
  const lts = $$("#txc .lt"), tv = w(76), dv = Math.max(0.5, w(79) - tv);
  lts.forEach((l, i) => {
    const t = tv + (i / lts.length) * dv;
    tl.to(l, { y: 470 + (i % 3) * 30, x: (540 - (60 + 40 + i * 27)) * 0.6, scale: 0.3, opacity: 0, duration: 0.4, ease: "power2.in" }, t);
  });
  S(tv, "whoosh", { db: -8 });
  tl.to("#mic", { opacity: 0, scale: 0.8, duration: 0.2 }, tv);
  tl.fromTo("#vzc", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2)" }, w(79) - 0.02);
  S(w(79), "exito");

  // ---------------------------------------------------------------- 7 · cierre con Dayanne
  tl.set("#s7", { autoAlpha: 1 }, T6 - 0.24);
  tl.to("#s6", { x: -1080, skewX: 8, filter: "blur(16px)", duration: 0.24, ease: "power3.in" }, T6 - 0.24);
  S(T6 - 0.26, "whip");
  tl.set("#s6", { autoAlpha: 0 }, T6);
  tl.fromTo("#chip7", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2)" }, T6 + 0.15);
  tl.fromTo("#cmt", { opacity: 0, y: 40, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(1.8)" }, w(81));
  S(T6 + 0.15, "pop", { db: -4 }); S(w(81), "pop");
  tl.set({}, {}, FIN);
}));
