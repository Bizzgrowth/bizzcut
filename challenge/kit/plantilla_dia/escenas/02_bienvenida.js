Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  // geometría: casilla de destino y tamaño de Clawd, en px del contenedor .days-wrap
  const dia = +document.querySelector("#s2-days").dataset.dia;
  const tile = document.querySelector("#d" + dia), cw = document.querySelector("#s2-cw");
  const W = cw.offsetWidth, H = cw.offsetHeight, fila = document.querySelector("#d" + (dia - ((dia - 1) % 15)));   // 1.ª casilla de la fila del destino
  const pie = (t) => t.offsetTop - H + 24;                       // Clawd parado sobre la casilla (pies un poco dentro, tapa menos la fila de arriba)
  const xDe = (t) => t.offsetLeft + t.offsetWidth / 2 - W / 2;
  const x0 = -W - 60, y0 = pie(fila);                            // arranca en el suelo, a la izquierda de la fila del destino
  const x1 = xDe(tile), y1 = pie(tile);
  const dist = Math.hypot(x1 - x0, y1 - y0);
  const D = Math.min(1.0, 0.55 + dist / 2400);                   // salto más largo = un poco más lento
  const pico = Math.min(y0, y1) - 34 - Math.min(26, dist * 0.02); // y algo más alto, sin pisar el título
  tl.set("#s2-ring", { x: tile.offsetLeft, y: tile.offsetTop }, 0);

  tl.fromTo("#s2-k", { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 0.2);
  tl.fromTo("#s2-t", { opacity: 0, scale: 0.95 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.4);
  tl.fromTo(".day", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.02 }, 0.9);
  // entra caminando, se agacha y salta en un solo arco hasta el día de hoy
  tl.fromTo("#s2-cw", { opacity: 0, x: x0 - 80, y: y0 }, { opacity: 1, x: x0, duration: 0.5, ease: E }, 1.3);
  M.walk("ck2", 1.3, 1.8);
  const t0 = 2.05;
  tl.to("#ck2", { scaleY: 0.78, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.12, ease: "power2.out" }, t0 - 0.14);
  tl.to("#ck2", { scaleY: 1.06, scaleX: 0.95, duration: 0.14, ease: "power2.out" }, t0);
  tl.to("#ck2", { scaleY: 1, scaleX: 1, duration: 0.2 }, t0 + 0.14);
  M.sonido(t0, "clawd_salta");
  tl.to("#s2-cw", { x: x1, duration: D, ease: "none" }, t0);
  tl.to("#s2-cw", { y: pico, duration: D * 0.5, ease: "power2.out" }, t0);
  tl.to("#s2-cw", { y: y1, duration: D * 0.5, ease: "power2.in" }, t0 + D * 0.5);
  // aterriza: se aplasta, la casilla se enciende y late, y sale un aro
  const tA = t0 + D;
  M.sonido(tA, "clawd_apoya");
  tl.to("#ck2", { scaleY: 0.8, scaleX: 1.1, transformOrigin: "50% 100%", duration: 0.08, yoyo: true, repeat: 1 }, tA);
  tl.to(tile, { backgroundColor: "#d9653b", borderColor: "#d9653b", color: "#ffffff", duration: 0.15 }, tA);
  tl.fromTo(tile, { scale: 1 }, { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, tA);
  tl.fromTo("#s2-ring", { opacity: 0.9, scale: 1 }, { opacity: 0, scale: 1.6, duration: 0.6, ease: "power2.out", immediateRender: false }, tA);
  // correo, calendario y herramientas
  M.ocultar(".b2-app", 0);
  document.querySelectorAll(".b2-app").forEach((_, i) => M.pop(`.b2-app:nth-child(${i + 1})`, tA + 0.9 + i * 0.18));
  M.blink("ck2", tA + 2.3);
  M.salta("#s2-cw", tA + 3.0, y1 - 40);
  M.fout("#s2-a", 7.55, 0.4);
});
