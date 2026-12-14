// v2_05 · La cocina de Clawd (62.60 s; tiempos = palabras de Dayanne, relativos al segundo 0)
//  1.ª pasada, plano general
//   0.0   cocina armada: chef tras la encimera, comensal en su banco, mesa 4 · "Un restaurante"
//   4.4   "prepáramelo algo rico" (4.42–4.88): el papel "algo rico" vuela del comensal al pase
//   5.7   "¿Qué es lo que va a hacer?": el chef lo lee… ?
//   7.95  "va a preparar lo que él considera": "El chef adivina"; sale un pescado (8.45) y llega a la mesa (9.95)
//  12.1   "alérgico": burbuja del comensal, alergia · 14.3 "pescado": sin pescado, mueca (14.4)
//  16.6   "el chef no tiene cómo saberlo": ? ? ? sobre el chef · 19.3 se recoge todo (vuelve el pescado)
//  2.ª pasada, con cámara
//  22.2   "imagínate que vas a entrar…": acercamiento al papel · 26.6 "algo rico": subrayado ámbar
//  27.15  "¿Qué es lo que el chef va a hacer?": la cámara baja al chef; burbuja ✻ Thinking… (27.5)
//  29.3   "preparar algo que él considere…": ruleta de platos → se detiene en el pescado (31.95 "rico")
//  33.2   "no tiene realmente cómo saber": ¿para cuántos?
//  36.95  "va a preparar": el pescado cae a la encimera · 38.3 "tuvo que suponer"
//  42.88  ¿alérgico? · 44.84 ¿pescado?
//  46.2   "el chef no tiene cómo saberlo": plano general; el plato que no era llega a la mesa (47.4) y mueca (47.5)
//  Instrucciones
//  48.0   "Pero ahora…": el pescado vuelve · 49.15 el papel se voltea: la comanda · 49.55 "Instrucciones completas"
//  50.4   Plato · 51.45 Para: 2 personas (cae el acompañante) · 52.7 Sin: pescado (alergia) · 53.85 Preparación
//  55.5   "es muy diferente": salen dos platos correctos → mesa (56.85 · 57.1); sonrisas (57.15) y salto (57.62 "resultado")
//  59.85  "Con la Inteligencia Artificial": la comanda se vuelve la tarjeta PROMPT (61.0) · quieta hasta el final
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const E = "power3.out";
  const pt = M.medir({
    nota: "#e05-nota", notaTL: ["#e05-nota", 0, 0], com: ["#e05-com", 0, 0], comC: ["#e05-com", 0.5, 0], card: ["#e05-card", 0, 0],
    chefC: "#e05-chef", burbT: ["#e05-burb", 0.5, 0],
    der: "#e05-a-der", dinA: "#e05-a-dinA",
    pez: ["#e05-pez", 0.5, 1], pez2: ["#e05-pez2", 0.5, 1], res1: ["#e05-res1", 0.5, 1], res2: ["#e05-res2", 0.5, 1],
    s0: ["#e05-s0", 0.5, 1],
  });
  const el = (s) => document.querySelector(s);
  const W = { nota: el("#e05-nota").offsetWidth, com: el("#e05-com").offsetWidth, card: el("#e05-card").offsetWidth };

  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.13, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  const camina = (id, t0, t1, step = 0.13) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };
  const titulo = (de, a, t) => {
    tl.to(de, { opacity: 0, y: -16, duration: 0.25 }, t);
    tl.fromTo(a, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, t + 0.1);
  };
  // cámara de la gráfica (escala 1 = 1920×1080; el encuadre nunca sale del lienzo)
  const cam = (t, s, fx, fy, d = 0.9) => {
    let x = 960 - fx * s, y = 540 - fy * s;
    x = Math.min(0, Math.max(1920 - 1920 * s, x));
    y = Math.min(0, Math.max(1080 - 1080 * s, y));
    tl.to("#e05-cam", { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
    M.sonido(t + d * 0.5, "zoom_suave", { db: -8 });
  };
  // un plato sale del punto `de` (centro-abajo) y vuela en arco hasta su lugar en la mesa
  const off = (de, base) => ({ x: de.x - base.x, y: de.y - base.y });
  const sale = (sel, o, t, s0 = 0.4) => {
    tl.fromTo(sel, { opacity: 0, x: o.x, y: o.y - 40, scale: s0 }, { opacity: 1, x: o.x, y: o.y - 40, scale: 1, duration: 0.25, ease: "back.out(2)" }, t);
    tl.to(sel, { y: o.y, duration: 0.2, ease: "power2.in" }, t + 0.25);
    M.sonido(t, "pop", { db: -4 });
  };
  const arco = (sel, oy, t, d, alto) => {
    tl.to(sel, { x: 0, duration: d, ease: "power1.inOut" }, t);
    tl.to(sel, { y: Math.min(oy, 0) - alto, duration: d / 2, ease: "power2.out" }, t);
    tl.to(sel, { y: 0, duration: d / 2, ease: "power2.in" }, t + d / 2);
    M.sonido(t, "whip", { db: -8 });
    M.sonido(t + d, "soltar", { db: -6 });
  };
  const mueca = (t, on = true) => {
    tl.to("#e05-da-e", { scaleY: on ? 0.45 : 1, transformOrigin: "50% 50%", duration: 0.12 }, t);
    tl.to("#e05-mehA", { opacity: on ? 1 : 0, duration: 0.12 }, t);
    tl.to("#e05-da", { scaleY: on ? 0.94 : 1, transformOrigin: "50% 100%", duration: 0.2 }, t);
    if (on) M.sonido(t, "tic", { db: -9, tono: -3 });
  };

  tl.set(["#e05-pens", "#e05-burb"], { transformOrigin: "30% 100%" }, 0);

  // =============================================================== 1.ª pasada · plano general (0–20)
  M.blink("e05-ck", 1.2);
  M.blink("e05-da", 2.1);
  M.salta("#e05-dinA", 3.75, -22);                                   // "le dices al chef"
  // "prepáramelo algo rico": el papel vuela del comensal al pase
  const oN = off(pt.dinA, pt.nota);
  tl.fromTo("#e05-nota", { opacity: 0, x: oN.x, y: oN.y, scale: 0.25, rotation: 12 },
    { opacity: 1, x: 0, y: 0, scale: 1, rotation: -2, duration: 0.7, ease: "back.out(1.3)" }, 4.4);
  M.sonido(4.45, "whoosh", { db: -12 });
  M.sonido(5.1, "pop", { db: -5 });
  // el chef lo lee… y duda
  M.blink("e05-ck", 5.35);
  tl.fromTo("#e05-q1", { opacity: 0, scale: 0.3, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2.6)" }, 5.7);
  tl.to("#e05-q1", { rotation: 10, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }, 6.05);
  M.sonido(5.7, "tic", { db: -8 });
  tl.to("#e05-q1", { opacity: 0, y: -16, duration: 0.25 }, 7.75);
  // adivina: sale un pescado y va a la mesa
  titulo("#e05-h0", "#e05-h1", 7.9);
  camina("e05-ck", 7.95, 8.4);
  const oP = off(pt.der, pt.pez);
  sale("#e05-pez", oP, 8.45);
  M.salta("#e05-chef", 8.45, -28);
  arco("#e05-pez", oP.y, 9.05, 0.9, 200);                             // llega 9.95
  M.blink("e05-ck", 10.6);
  M.blink("e05-da", 10.9);
  // el comensal sabe lo que el chef no: alergia · sin pescado
  tl.fromTo("#e05-pens", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, 11.75);
  tl.fromTo("#e05-pi0", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 12.1);
  M.sonido(12.1, "pop", { db: -6 });
  tl.fromTo("#e05-pi1", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 14.3);
  M.sonido(14.3, "pop", { db: -6, tono: 1 });
  mueca(14.45);
  // el chef no tiene cómo saberlo
  [0, 1, 2].forEach((k) => {
    const tq = 16.55 + k * 0.18;
    tl.fromTo(`#e05-q${k}`, { opacity: 0, scale: 0.3, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2.6)", immediateRender: false }, tq);
    tl.to(`#e05-q${k}`, { rotation: k % 2 ? 10 : -10, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }, tq + 0.35);
    M.sonido(tq, "tic", { db: -8, tono: k });
  });
  M.blink("e05-ck", 17.6);
  // se recoge todo para volver a empezar
  tl.to(".e05-q", { opacity: 0, y: -16, duration: 0.3 }, 19.3);
  tl.to("#e05-pens", { opacity: 0, scale: 0.9, duration: 0.3 }, 19.35);
  tl.to("#e05-pez", { x: -260, opacity: 0, duration: 0.6, ease: "power2.in" }, 19.5);
  M.sonido(19.5, "whip", { db: -11 });
  mueca(19.8, false);
  M.blink("e05-ck", 20.6);
  M.blink("e05-da", 21.2);

  // =============================================================== 2.ª pasada · con cámara (22–48)
  tl.to("#e05-head", { opacity: 0, duration: 0.3 }, 22.15);
  cam(22.2, 1.8, pt.nota.x + 60, pt.nota.y, 1.0);                     // el chef queda fuera del encuadre                           // el papel "algo rico"
  latido("#e05-nota", 24.8, 1.03);
  tl.to("#e05-sub", { scaleX: 1, duration: 0.35, ease: "power2.out" }, 26.6);
  latido("#e05-nota", 26.65, 1.04);
  M.sonido(26.6, "whip", { db: -9 });
  // el chef piensa
  // 1.66: el borde derecho del encuadre (1157) deja fuera al comensal (1161) y la esquina BR queda limpia
  const sM = 1.66, fyM = pt.burbT.y - 10 + 540 / sM;
  cam(27.15, sM, pt.chefC.x, fyM, 0.9);
  tl.fromTo("#e05-burb", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, 27.5);
  M.sonido(27.5, "pop", { db: -6 });
  M.spin("e05-sp", 27.6, 29.2);
  tl.to("#e05-spw", { opacity: 0, duration: 0.15 }, 29.15);
  // …y adivina: la ruleta de platos se detiene en el pescado
  let t = 29.3, gap = 0.12, k = 0, prev = null;
  while (t < 31.55) {
    const i = k % 3;
    if (prev !== null) tl.set(`#e05-s${prev}`, { opacity: 0 }, t);
    tl.set(`#e05-s${i}`, { opacity: 1 }, t);
    M.sonido(t, "tic", { db: -14, tono: i, serie: true });
    prev = i; t += gap; gap *= 1.14; k++;
  }
  if (prev !== 0) { tl.set(`#e05-s${prev}`, { opacity: 0 }, 31.95); tl.set("#e05-s0", { opacity: 1 }, 31.95); }
  latido("#e05-s0", 31.98, 1.1);
  M.sonido(31.98, "pop", { db: -5 });
  M.blink("e05-ck", 32.4);
  // dudas
  const duda = (k, tk) => {
    tl.fromTo(`#e05-t${k}`, { opacity: 0, x: -24, scale: 0.9 }, { opacity: 1, x: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }, tk);
    M.sonido(tk, "pop", { db: -5, tono: k });
  };
  duda(0, 33.2);
  M.blink("e05-ck", 34.6);
  // prepara lo que él considera: el pescado cae de la burbuja a la encimera, junto al chef
  const oS = off(pt.s0, pt.pez2), oI = off(pt.der, pt.pez2);
  tl.set("#e05-s0", { opacity: 0 }, 36.95);
  tl.fromTo("#e05-pez2", { opacity: 1, x: oS.x, y: oS.y, scale: 1.4 },
    { x: oI.x, y: oI.y, scale: 1, duration: 0.55, ease: "power2.in", immediateRender: false }, 36.95);
  tl.to("#e05-burb", { opacity: 0, scale: 0.85, duration: 0.3 }, 37.0);
  M.salta("#e05-chef", 37.5, -24);
  M.sonido(37.5, "soltar", { db: -6 });
  tl.fromTo("#e05-sup", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 38.3);
  M.sonido(38.3, "tic", { db: -7 });
  M.blink("e05-ck", 40.1);
  duda(1, 42.88);
  duda(2, 44.84);
  M.blink("e05-ck", 45.6);
  // el chef no tiene cómo saberlo: plano general y el plato que no era
  cam(46.2, 1, 960, 540, 0.9);
  tl.to("#e05-head", { opacity: 1, duration: 0.35 }, 46.6);
  tl.to("#e05-sup", { opacity: 0, duration: 0.2 }, 46.4);
  camina("e05-ck", 46.1, 46.5);
  arco("#e05-pez2", oI.y, 46.5, 0.9, 220);                             // llega 47.4
  mueca(47.5);
  M.blink("e05-ck", 47.7);

  // =============================================================== instrucciones completas (48–59.9)
  tl.to(".e05-tag", { opacity: 0, x: 16, duration: 0.3, stagger: 0.05 }, 47.95);
  tl.to("#e05-pez2", { x: -260, opacity: 0, duration: 0.6, ease: "power2.in" }, 48.05);
  M.sonido(48.05, "whip", { db: -11 });
  mueca(48.45, false);
  tl.to("#e05-sub", { opacity: 0, duration: 0.15 }, 49.0);
  // el papel se voltea: es la comanda completa
  const s0 = W.nota / W.com;
  tl.to("#e05-nota", { scaleX: 0, duration: 0.22, ease: "power2.in" }, 49.15);
  tl.set("#e05-nota", { opacity: 0 }, 49.37);
  tl.fromTo("#e05-com", { opacity: 1, x: pt.nota.x - pt.com.x, y: pt.notaTL.y - pt.com.y, scaleX: 0, scaleY: s0, rotation: -2 },
    { x: pt.notaTL.x - pt.com.x, scaleX: s0, duration: 0.22, ease: "power2.out", immediateRender: false }, 49.37);
  tl.to("#e05-com", { x: 0, y: 0, scaleX: 1, scaleY: 1, rotation: -1, duration: 0.6, ease: "power2.inOut" }, 49.6);
  M.sonido(49.2, "whip", { db: -7 });
  titulo("#e05-h1", "#e05-h2", 49.5);
  [50.4, 51.45, 52.7, 53.85].forEach((tf, k) => {
    tl.fromTo(`#e05-c${k}`, { opacity: 0, x: -18 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, tf);
    M.sonido(tf, "tic", { db: -7 });
  });
  // "para cuántas personas": llega el acompañante
  tl.fromTo("#e05-dinB", { opacity: 0 }, { opacity: 1, duration: 0.15, immediateRender: false }, 51.1);
  M.aterriza("#e05-dinB", "#e05-db", 51.1, -320);                     // cae desde poca altura: no cruza el título
  M.blink("e05-db", 52.5);
  M.blink("e05-ck", 53.2);
  M.blink("e05-da", 54.3);
  // ahora sí: dos platos correctos
  camina("e05-ck", 55.0, 55.45);
  const o1 = off(pt.der, pt.res1), o2 = off(pt.der, pt.res2);
  sale("#e05-res1", o1, 55.5);
  M.salta("#e05-chef", 55.5, -28);
  arco("#e05-res1", o1.y, 55.95, 0.9, 200);                            // llega 56.85
  sale("#e05-res2", o2, 55.78);
  arco("#e05-res2", o2.y, 56.2, 0.9, 220);                             // llega 57.1
  tl.to(["#e05-sonA", "#e05-sonB"], { opacity: 1, duration: 0.12 }, 57.15);
  M.salta("#e05-dinA", 57.62, -40);
  M.salta("#e05-dinB", 57.72, -40);
  M.exito(57.62);
  M.salta("#e05-chef", 57.9, -30);
  latido("#e05-com", 58.4, 1.03);
  tl.to("#e05-com", { rotation: 0, duration: 0.3 }, 58.4);
  M.blink("e05-da", 58.9);
  M.blink("e05-db", 59.3);

  // =============================================================== con la IA, igual: la comanda es un PROMPT (59.85–62.6)
  tl.to(["#e05-counter", "#e05-mesa", "#e05-bancoL", "#e05-bancoR", "#e05-dinA", "#e05-dinB", "#e05-res1", "#e05-res2"],
    { opacity: 0, duration: 0.45 }, 59.95);
  const comH = el("#e05-com").offsetHeight;
  tl.to("#e05-com", { x: W.com / 2, scaleX: 0, duration: 0.22, ease: "power2.in" }, 59.85);
  tl.set("#e05-com", { opacity: 0 }, 60.07);
  const sc = W.com / W.card;
  tl.fromTo("#e05-card", { opacity: 1, x: pt.comC.x - pt.card.x, y: pt.com.y - pt.card.y, scaleX: 0, scaleY: sc },
    { x: pt.com.x - pt.card.x, scaleX: sc, duration: 0.22, ease: "power2.out", immediateRender: false }, 60.07);
  tl.to("#e05-card", { x: 0, y: 0, scaleX: 1, scaleY: 1, duration: 0.7, ease: "power2.inOut" }, 60.3);
  M.sonido(59.9, "whoosh", { db: -10 });
  titulo("#e05-h2", "#e05-h3", 60.1);
  M.salta("#e05-chef", 60.6, -24);
  latido("#e05-card", 61.05, 1.02);
  M.blink("e05-ck", 61.7);
  void comH;
});
