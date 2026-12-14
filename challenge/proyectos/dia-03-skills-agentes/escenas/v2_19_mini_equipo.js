// v2_19 · Un mini equipo de trabajo (16.63 s; tiempos = palabras de Dayanne)
//  0.0  "lo que acabamos de construir"     título y tres huecos
//  3.0  "una skill que sabe hacer el trabajo"   Skill · facturar → 4.75 sale la factura FOL-2026-0017 (abajo)
//  5.28 "un agente especializado"          Agente · auditor (+ flecha skill → agente)
//  6.6  el auditor la revisa (barrido + lupa) → 7.95 "resultado" ✓ Revisada
//  9.21 "esto ya no es… hablando con ella"  chat genérico → 11.13 se tacha
// 12.1  "realmente estás construyendo"      Folio se arma en ese hueco → 14.43 "plataforma"
// 15.05 "un mini equipo de trabajo" (15.41) la factura sale; los tres agrupados + banda en su lugar
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  const carta = (sel, slot, t) => {
    tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, t);
    tl.to(slot, { opacity: 0, duration: 0.2 }, t + 0.3);
    M.sonido(t, "pop", { db: -4 });
  };

  // --- la skill hace el trabajo
  carta("#m-sk", "#m-sl1", 3.0);
  tl.fromTo("#m-sk .fm-ic", { scale: 0.6 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, 3.1);
  tl.fromTo("#m-dn", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, 4.6);
  tl.fromTo("#m-fac", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 4.75);
  tl.to("#m-sl3", { opacity: 0, duration: 0.2 }, 5.0);
  M.sonido(4.78, "archivo", { db: -6 });

  // --- el agente revisa el resultado
  carta("#m-ag", "#m-sl2", 5.28);
  M.aterriza("#m-cl", "#mau", 5.33, -90);
  tl.fromTo("#m-fl", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, 5.9);
  M.blink("mau", 6.3);
  // la factura pasa por el auditor: barrido de revisión y ✓
  tl.fromTo("#m-scan", { opacity: 1, x: 0 }, { x: 1110, duration: 1.2, ease: "power1.inOut" }, 6.6);
  tl.to("#m-scan", { opacity: 0, duration: 0.2 }, 7.8);
  M.sonido(6.6, "whip", { db: -10 });
  tl.to("#m-lupa", { x: 10, y: 14, rotation: 14, duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut" }, 7.0);
  tl.to("#m-fac", { borderTopColor: "#3f8f6b", duration: 0.2 }, 7.95);
  tl.fromTo("#m-ap", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, 7.95);
  M.sonido(7.97, "aceptar", { db: -3 });
  M.salta("#m-cl", 8.1, -26);

  // --- no es hablar con la IA
  tl.fromTo("#m-chat", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 9.2);
  tl.to("#m-sl0", { opacity: 0, duration: 0.2 }, 9.5);
  M.sonido(9.22, "pop", { db: -6 });
  [9.45, 9.85, 10.35].forEach((t, k) => tl.fromTo(`#m-b${k}`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, t));
  tl.to("#m-tl", { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, 11.1);
  tl.to(".m-bu", { opacity: 0.45, duration: 0.3 }, 11.15);
  tl.fromTo("#m-xb", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 11.3);
  M.error(11.12);
  M.blink("mau", 10.8);

  // --- construyes una plataforma
  tl.to("#m-chat", { opacity: 0, scale: 0.94, duration: 0.3, ease: "power2.in" }, 11.85);
  tl.fromTo("#m-fo", { opacity: 0, scale: 0.94, y: 16 }, { opacity: 1, scale: 1, y: 0, duration: 0.55, ease: "back.out(1.4)" }, 12.15);
  M.sonido(12.15, "whoosh", { db: -10 });
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#mfo-k${k}`, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 12.55 + k * 0.12));
  tl.fromTo("#mfo .fo-chart", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 13.05);
  tl.fromTo("#mfo .fo-bars i", { scaleY: 0 }, { scaleY: 1, transformOrigin: "50% 100%", duration: 0.5, stagger: 0.02, ease: E }, 13.1);
  tl.fromTo("#m-lab", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }, 14.4);
  M.sonido(14.43, "pop", { db: -4 });
  M.blink("mau", 13.6);

  // --- un mini equipo de trabajo
  tl.to(["#m-fac", "#m-dn"], { opacity: 0, y: 24, duration: 0.3, ease: "power2.in" }, 15.05);
  tl.fromTo("#m-grupo", { opacity: 0, scale: 0.985 }, { opacity: 1, scale: 1, duration: 0.45, ease: E }, 15.2);
  tl.fromTo("#m-ban", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.55, ease: "back.out(1.5)" }, 15.38);
  M.sonido(15.41, "exito", { db: -3 });
  ["#m-fo", "#m-sk", "#m-ag"].forEach((s, k) => tl.to(s, { y: -12, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 15.45 + k * 0.1));
  M.salta("#m-cl", 15.75, -28);
  M.blink("mau", 16.3);
});
