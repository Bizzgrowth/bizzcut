// v2_02 · Bienvenida (35.07 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  1  0     Clawd + "AI Challenge" armados · 1.09 "día" · 1.69 "3" · 1.95 Skills y Agentes · 2.6–3.4 "tu stack de herramientas"
//  2  4.09  "ayer" · 4.33 "conectamos" (IA al centro) · 7.49 "correo" · 8.07 "calendario" · 8.73–9.25 "las del día a día"
//  3  11.19 "un paso más" · 12.35 "construir": dos Clawd · 13.15 "equipo" · 16.68 "sistema" (Skill facturar)
//     17.76 "facturas" · 18.46 "automáticamente" · 19.91 "agente auditor" · 21.47 "revise" · 23.17 "correcta"
//     24.49 "antes de [enviar]": la factura llega al cliente
//  4  28.23 "aplicar" (Facturación ✓) · 30.21 "cualquier proceso" · 32.29 "negocio" · 33.59 "vendas a otros negocios"
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // ---------------- medir antes de animar
  const pt = M.medir({
    hub: "#y-hub",
    s0: ["#y-s0", 1, 0.5], s1: ["#y-s1", 1, 0.5], s2: ["#y-s2", 0, 0.5], s3: ["#y-s3", 0, 0.5],
    m2: "#t-m2", rev: "#t-rev", cli: "#t-cli .g2-ic",
  });
  ["s0", "s1", "s2", "s3"].forEach((k, i) => tl.set(`#y-ln${i}`, { attr: { d: `M${pt.hub.x} ${pt.hub.y} L${pt[k].x} ${pt[k].y}` } }, 0));

  const entra = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)", ...extra }, t);
  const popc = (sel, t, s = 0.4) => tl.fromTo(sel, { opacity: 0, scale: s }, { opacity: 1, scale: 1, duration: 0.38, ease: "back.out(2.4)" }, t);
  const tin = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, t);
  const tout = (sel, t) => tl.to(sel, { opacity: 0, y: -24, duration: 0.25, ease: "power2.in" }, t);

  M.ocultar(["#h-s", "#t-gl"], 0);

  // =============================== 1 · bienvenida
  M.bob("hc", 0, 1.5, -6);
  M.blink("hc", 0.6);
  tl.fromTo("#h-d3", { scale: 1, rotation: 0 }, { scale: 1.28, rotation: -6, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 1.62);
  M.sonido(1.66, "pop", { db: -3 });
  M.salta("#h-cwm", 1.75, -40);
  tin("#h-s", 1.95);
  tl.fromTo("#h-st", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 2.6);
  [2.75, 2.92, 3.09].forEach((t, k) => { popc(`#h-ap${k} .appico`, t, 0.5); M.sonido(t, "pop", { db: -9 }); });
  popc("#h-ok", 3.4, 0.3);
  M.sonido(3.42, "aceptar", { db: -5 });
  M.bob("hc", 2.4, 3.8, -5);
  tl.to("#H", { opacity: 0, y: -40, duration: 0.35, ease: "power2.in" }, 3.8);

  // =============================== 2 · ayer: la IA conectada
  tl.fromTo("#k-ayer", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 4.05);
  tin("#t-ayer", 4.28);
  tl.fromTo("#y-hub", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.55, ease: "back.out(2)" }, 4.6);
  M.sonido(4.62, "pop", { db: -4 });
  tl.to("#y-hub", { scale: 1.06, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut" }, 5.6);
  tl.to("#y-hub svg", { rotation: 90, duration: 2.4, ease: "power1.inOut" }, 5.4);
  [7.45, 8.03, 8.72, 9.22].forEach((t, k) => {
    tl.to(`#y-ln${k}`, { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, t - 0.2);
    entra(`#y-s${k}`, t);
    M.sonido(t, "pop", { db: -7 });
  });
  tl.to("#y-hub svg", { rotation: 180, duration: 1.6, ease: "power1.inOut" }, 8.4);
  tl.to("#Y", { opacity: 0, x: -60, duration: 0.4, ease: "power2.in" }, 10.45);
  tl.to("#k-ayer", { opacity: 0, duration: 0.2 }, 10.6);
  tout("#t-ayer", 10.6);

  // =============================== 3 · hoy: un equipo
  tl.fromTo("#k-hoy", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 10.8);
  tin("#t-paso", 11.05);
  tl.fromTo("#t-gr", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.5, ease: E }, 11.4);
  entra("#t-a", 12.25);
  M.aterriza("#t-acw", "#ta", 12.3, -110);
  entra("#t-b", 12.55);
  M.aterriza("#t-bcw", "#tb", 12.6, -110);
  tout("#t-paso", 12.6);
  tin("#t-eq", 12.82);
  M.sonido(13.15, "exito", { db: -7 });
  tl.fromTo("#t-cls", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 13.3);
  M.blink("ta", 14.0); M.blink("tb", 14.4);
  M.bob("ta", 14.2, 16.4, -4); M.bob("tb", 14.4, 19.6, -4);
  // la skill: un sistema que genera facturas sola
  tin("#t-aid", 16.6);
  tl.to("#t-aph0", { opacity: 0, duration: 0.15 }, 16.62);
  tl.to("#t-aph1", { opacity: 0, duration: 0.15 }, 17.27);
  tl.to("#t-aph2", { opacity: 0, duration: 0.2 }, 17.8);
  popc("#t-gl", 16.66, 0.5);
  M.sonido(16.68, "pop", { db: -5 });
  tin("#t-abig", 17.25);
  M.walk("ta", 17.5, 18.8);
  [17.72, 18.04, 18.38].forEach((t, k) => {
    tl.fromTo(`#t-m${k}`, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.6)" }, t);
    M.sonido(t, "archivo", { db: -7 });
  });
  // el agente auditor
  popc("#t-fl", 19.5, 0.5);
  tin("#t-bid", 19.88);
  tl.to("#t-bph0", { opacity: 0, duration: 0.15 }, 19.9);
  M.sonido(19.91, "pop", { db: -5 });
  M.blink("tb", 20.3);
  tl.set("#t-a", { zIndex: 5 }, 20.55);
  tl.to("#t-m1 > .g2-mfl, #t-m1 > .g2-mfc", { opacity: 1, duration: 0.3 }, 20.75);
  tl.to("#t-m2", { x: pt.rev.x - pt.m2.x, y: pt.rev.y - pt.m2.y, duration: 0.75, ease: "power3.inOut" }, 20.6);
  M.sonido(20.62, "whip", { db: -9 });
  tin("#t-bbig", 21.4);
  tl.to("#t-bph1", { opacity: 0, duration: 0.15 }, 21.42);
  tl.to("#t-scan", { opacity: 1, duration: 0.15 }, 21.5);
  tl.fromTo("#t-scan", { x: -90 }, { x: 430, duration: 0.8, ease: "sine.inOut", yoyo: true, repeat: 1 }, 21.5);
  tl.to("#t-scan", { opacity: 0, duration: 0.2 }, 23.0);
  tl.to("#t-bcw .g2-lupa", { x: 6, y: 6, rotation: 12, duration: 0.18, yoyo: true, repeat: 7, ease: "sine.inOut" }, 21.5);
  popc("#t-m2-ok", 23.15, 0.3);
  tl.to("#t-m2", { borderTopColor: "#3f8f6b", duration: 0.2 }, 23.15);
  tl.fromTo("#t-chk", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 23.2);
  M.sonido(23.17, "aceptar", { db: -3 });
  M.salta("#t-bcw", 23.35, -26);
  // antes de enviar: llega al cliente
  entra("#t-cli", 24.1);
  tl.to("#t-cls", { opacity: 0, duration: 0.2 }, 24.4);
  tl.to("#t-rev", { opacity: 0, duration: 0.3 }, 25.0);
  tl.to("#t-m2", { x: pt.cli.x - pt.m2.x, y: pt.cli.y - pt.m2.y, scale: 0.3, duration: 0.6, ease: "power3.in" }, 24.5);
  tl.to("#t-m2", { opacity: 0, duration: 0.15 }, 24.98);
  tl.fromTo("#t-cli .g2-ic", { scale: 1 }, { scale: 1.15, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out" }, 25.05);
  popc("#t-env", 25.12, 0.5);
  M.sonido(25.1, "envio", { db: -4 });
  M.blink("ta", 25.8); M.blink("tb", 26.3);
  tl.to("#T", { opacity: 0, y: -30, duration: 0.35, ease: "power2.in" }, 27.2);
  tout("#t-eq", 27.25);

  // =============================== 4 · cualquier proceso · véndelo
  entra("#p-c0", 28.15);
  [1, 2, 3, 4, 5].forEach((k) => tl.fromTo(`#p-sl${k}`, { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.35, ease: E }, 28.4 + k * 0.06));
  popc("#p-ok", 28.5, 0.3);
  M.sonido(28.5, "aceptar", { db: -6 });
  tin("#t-pr", 30.12);
  [30.25, 30.45, 30.65, 30.85, 31.05].forEach((t, k) => { entra(`#p-c${k + 1}`, t); tl.to(`#p-sl${k + 1}`, { opacity: 0, duration: 0.2 }, t + 0.3); M.sonido(t, "pop", { db: -9 }); });
  [0, 1, 2, 3, 4, 5].forEach((k) => tl.to(`#p-c${k}`, { y: -12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 32.25 + k * 0.05));
  entra("#p-ven", 33.45);
  [33.6, 34.05, 34.3].forEach((t, k) => { popc(`#p-sh${k}`, t, 0.4); M.sonido(t, "pop", { db: -6 }); });
});
