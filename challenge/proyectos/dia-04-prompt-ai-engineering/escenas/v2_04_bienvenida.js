// v2_04 · Bienvenida al Día 4 (32.40 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  1  0     armada: Clawd + "Día 4" + "Prompt & AI engineering" · 1.5 "4" (pulso + punto del día 4)
//  2  3.43  "ayer" · 4.3 entran Skill (encendida) y Agente (tenue) · 4.9 "skills" · 6.9 "tareas específicas" (facturas)
//     8.0 "revisar": se enciende el Agente auditor · 8.45 la factura pasa al auditor · 9.0 revisa · 9.75 ✓ · 10.1 "el auditor"
//  3  10.8  "hoy… algo fundamental" (Tú ↔ tu IA, medidor) · 13.6 "comunicarnos" (mensaje) · 14.3 piensa · 15.3 responde
//     16.2 "resultados mucho mejor" (medidor sube)
//  4  17.85 "diferencia": entran Pedir y Enseñar tenues · 19.95 "pedirle una cosa" (burbuja suelta, dudas)
//     22.0 "enseñarle" · 23.0 "cómo funciona tu negocio" (Empresa · Clientes · Tarifas) · 24.6 "tu día a día" · 25.3 ✓
//  5  26.4  "dos conceptos": 26.75/26.9 entran las dos tarjetas tenues con 1 y 2 · 29.55 se enciende "Prompt engineering"
//     30.35 se enciende "AI engineering" · quietas hasta 32.4
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // ---------------- medir antes de animar
  const pt = M.medir({
    m2: "#e04-m2", rev: "#e04-rev",
    tu: ["#e04-tu", 1, 0.5], ia: ["#e04-ia", 0, 0.5],
  });
  tl.set("#e04-canal", { attr: { d: `M${pt.tu.x + 10} ${pt.tu.y} L${pt.ia.x - 10} ${pt.ia.y}` } }, 0);

  const entra = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)", ...extra }, t);
  const popc = (sel, t, s = 0.4) => tl.fromTo(sel, { opacity: 0, scale: s }, { opacity: 1, scale: 1, duration: 0.38, ease: "back.out(2.4)" }, t);
  const tin = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, t);
  const tout = (sel, t) => tl.to(sel, { opacity: 0, y: -24, duration: 0.25, ease: "power2.in" }, t);
  const kin = (sel, t) => tl.fromTo(sel, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, t);
  // una tarjeta tenue se enciende: su contenido a opacidad 1 y un pulso suave de la tarjeta
  const enciende = (card, inner, t) => {
    tl.to(inner, { opacity: 1, duration: 0.35, ease: "power2.out" }, t);
    tl.to(card, { scale: 1.025, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t);
    M.sonido(t + 0.02, "pop", { db: -5 });
  };

  // Clawd que aterrizan más tarde: ocultos hasta su caída (no se ven flotando tenues)
  M.ocultar(["#e04-agcw", "#e04-pcwm", "#e04-envcwm"], 0);

  // =============================== 1 · Día 4 (armado desde el fotograma 0)
  M.bob("e04hc", 0, 1.3, -6);
  M.blink("e04hc", 0.6);
  tl.fromTo("#e04-h4", { scale: 1, rotation: 0 }, { scale: 1.22, rotation: -6, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 1.45);
  tl.fromTo("#e04-dot3", { scale: 1 }, { scale: 1.5, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 1.5);
  M.sonido(1.48, "pop", { db: -3 });
  M.salta("#e04-hcwm", 1.6, -40);
  M.bob("e04hc", 2.2, 3.2, -5);
  M.blink("e04hc", 2.7);
  tl.to("#e04-H", { opacity: 0, y: -40, duration: 0.35, ease: "power2.in" }, 3.2);

  // =============================== 2 · ayer: skill + agente auditor
  kin("#e04-k-ayer", 3.45);
  tin("#e04-t-ayer", 3.65);
  entra("#e04-sk", 4.3);
  M.aterriza("#e04-skcw", "#e04sc", 4.35, -70);
  entra("#e04-ag", 4.45);
  tl.fromTo("#e04-skid", { scale: 1 }, { scale: 1.1, transformOrigin: "0% 50%", duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, 4.9);
  M.sonido(4.92, "pop", { db: -6 });
  M.blink("e04sc", 5.6);
  M.walk("e04sc", 6.0, 7.7);
  tin("#e04-skbig", 6.85);
  [7.05, 7.3, 7.55].forEach((t, k) => {
    tl.fromTo(`#e04-m${k}`, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.6)" }, t);
    M.sonido(t, "archivo", { db: -7 });
  });
  popc("#e04-fl", 7.85, 0.5);
  enciende("#e04-ag", "#e04-agin", 8.0);
  tl.set("#e04-agcw", { opacity: 1 }, 8.05);
  M.aterriza("#e04-agcw", "#e04ac", 8.05, -70);
  tin("#e04-agbig", 8.4);
  tl.set("#e04-sk", { zIndex: 5 }, 8.45);
  tl.to("#e04-m2", { x: pt.rev.x - pt.m2.x, y: pt.rev.y - pt.m2.y, duration: 0.7, ease: "power3.inOut" }, 8.45);
  tl.to("#e04-m1 > .e04-mfl, #e04-m1 > .e04-mfc", { opacity: 1, duration: 0.3 }, 8.6);
  M.sonido(8.47, "whip", { db: -9 });
  tl.to("#e04-scan", { opacity: 1, duration: 0.15 }, 9.0);
  tl.fromTo("#e04-scan", { x: -110 }, { x: 560, duration: 0.75, ease: "sine.inOut" }, 9.0);
  tl.to("#e04-scan", { opacity: 0, duration: 0.15 }, 9.65);
  tl.to("#e04-lupa", { x: 6, y: 6, rotation: 12, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, 9.0);
  popc("#e04-m2-ok", 9.75, 0.3);
  tl.to("#e04-m2", { borderTopColor: "#3f8f6b", duration: 0.2 }, 9.75);
  tl.fromTo("#e04-chk", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 9.8);
  M.sonido(9.77, "aceptar", { db: -3 });
  tl.fromTo("#e04-agid", { scale: 1 }, { scale: 1.1, transformOrigin: "0% 50%", duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, 10.1);
  M.salta("#e04-agcw", 10.05, -24);
  tl.to("#e04-Y", { opacity: 0, x: -60, duration: 0.4, ease: "power2.in" }, 10.55);
  tl.to("#e04-k-ayer", { opacity: 0, duration: 0.2 }, 10.65);
  tout("#e04-t-ayer", 10.65);

  // =============================== 3 · hoy: comunicarte con tu IA
  kin("#e04-k-hoy", 10.85);
  tin("#e04-t-fund", 11.05);
  entra("#e04-tu", 11.4);
  entra("#e04-ia", 11.6);
  M.aterriza("#e04-iacwm", "#e04ic", 11.65, -130);
  tl.fromTo(".e04-canal", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 12.0);
  entra("#e04-met", 12.2);
  M.blink("e04ic", 12.7);
  tout("#e04-t-fund", 13.35);
  tin("#e04-t-com", 13.55);
  tl.fromTo("#e04-b1", { opacity: 0, x: -90, scale: 0.9 }, { opacity: 1, x: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, 13.75);
  M.sonido(13.78, "envio", { db: -6 });
  tl.to("#e04-spw", { opacity: 1, duration: 0.2 }, 14.3);
  M.spin("e04sp", 14.3, 15.3);
  M.walk("e04ic", 14.3, 15.2);
  tl.to("#e04-spw", { opacity: 0, duration: 0.2 }, 15.25);
  tl.fromTo("#e04-b2", { opacity: 0, x: 90, scale: 0.9 }, { opacity: 1, x: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, 15.3);
  M.sonido(15.33, "pop", { db: -5 });
  tl.to("#e04-fill", { scaleX: 0.93, duration: 1.0, ease: "power2.inOut" }, 16.2);
  popc("#e04-up", 16.95, 0.5);
  M.sonido(16.97, "exito", { db: -6 });
  M.salta("#e04-iacwm", 17.0, -30);
  tl.to("#e04-C", { opacity: 0, x: -60, duration: 0.4, ease: "power2.in" }, 17.4);
  tout("#e04-t-com", 17.5);

  // =============================== 4 · la diferencia: pedir vs enseñar
  tin("#e04-t-dif", 17.85);
  entra("#e04-pe", 18.05);
  entra("#e04-en", 18.2);
  popc("#e04-vs", 18.45, 0.5);
  M.sonido(18.47, "pop", { db: -6 });
  enciende("#e04-pe", "#e04-pein", 19.95);
  popc("#e04-suelta", 20.25, 0.6);
  tl.set("#e04-pcwm", { opacity: 1 }, 20.4);
  M.aterriza("#e04-pcwm", "#e04pc", 20.4, -120);
  [21.05, 21.3, 21.55].forEach((t, k) => { popc(`#e04-q${k}`, t, 0.3); M.sonido(t, "pop", { db: -10 }); });
  M.blink("e04pc", 21.9);
  enciende("#e04-en", "#e04-enin", 22.0);
  tl.fromTo("#e04-fold", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 22.3);
  [23.0, 23.35, 23.7, 24.6].forEach((t, k) => {
    tl.fromTo(`#e04-cx${k}`, { opacity: 0, y: -30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(1.6)" }, t);
    M.sonido(t, "archivo", { db: -7 });
  });
  M.blink("e04ec", 24.0);
  popc("#e04-eok", 25.3, 0.3);
  M.sonido(25.32, "aceptar", { db: -4 });
  M.salta("#e04-ecwm", 25.3, -26);
  M.blink("e04pc", 25.6);
  tl.to("#e04-D", { opacity: 0, y: -30, duration: 0.35, ease: "power2.in" }, 26.1);
  tout("#e04-t-dif", 26.15);

  // =============================== 5 · dos conceptos
  tin("#e04-t-dos", 26.4);
  entra("#e04-co1", 26.75);
  entra("#e04-co2", 26.9);
  const prende = (n, t) => {
    enciende(`#e04-co${n}`, `#e04-coin${n}`, t);
    tl.to(`#e04-num${n}`, { backgroundColor: "#5a63e8", color: "#ffffff", boxShadow: "0 12px 24px -10px rgba(90, 99, 232, .6)", duration: 0.3, ease: "power2.out" }, t);
    tl.fromTo(`#e04-num${n}`, { scale: 1 }, { scale: 1.15, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t);
  };
  prende(1, 29.55);
  prende(2, 30.35);
  tl.set("#e04-envcwm", { opacity: 1 }, 30.45);
  M.aterriza("#e04-envcwm", "#e04nc", 30.45, -150);
  M.blink("e04nc", 31.5);
});
