// v2_05 · Los cuatro archivos de la skill (27.17 s; tiempos = palabras de Dayanne)
//  0.0  lugares vacíos (vista grande + lista de 4)
//  1.60 "cuatro archivos"                título
//  2.90 "la primera… datos de nuestra empresa"     1 · empresa.md entra a la lista y se abre (2.85)
//  4.89 "la segunda… base de datos de los clientes"  2 · clientes.csv (4.85)
//  7.38 "tercero las tarifas y reglas de facturación"  3 · tarifas.md (7.35) · 10.16 "reglas de negocio": se marcan las reglas
// 12.89 "y cuarto el registro histórico"  4 · facturas/registro.csv (12.85)
// 15.56 "esto es importante"             la lista late; la vista se recoge (16.0); cae Clawd (16.75 → 17.3 "IA")
// 17.92 "contexto"                       Contexto + los cuatro archivos fluyen hacia Claude (✓ en cada uno)
// 24.10 "darle acceso… la información"   otra pasada · 25.6 Clawd salta con su ✓
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({
    c0: ["#v-ch0", 0, 0.5], c1: ["#v-ch1", 0, 0.5], c2: ["#v-ch2", 0, 0.5], c3: ["#v-ch3", 0, 0.5],
    disc: "#v-disc",
  });
  const R = 222;   // radio del disco (+ borde): las líneas terminan en su orilla
  const fin = [0, 1, 2, 3].map((k) => {
    const c = pt[`c${k}`], dx = c.x - pt.disc.x, dy = c.y - pt.disc.y, d = Math.hypot(dx, dy);
    return { x: pt.disc.x + (dx / d) * R, y: pt.disc.y + (dy / d) * R };
  });
  [0, 1, 2, 3].forEach((k) => {
    const ln = document.querySelector(`#v-ln${k}`), c = pt[`c${k}`];
    ln.setAttribute("x1", c.x - 14); ln.setAttribute("y1", c.y);
    ln.setAttribute("x2", fin[k].x); ln.setAttribute("y2", fin[k].y);
  });

  // =============================================================== cuatro archivos (1.5–15.5)
  tl.fromTo("#v-t0", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 1.5);
  const filas = { 0: ["#v-e", 6, 0.1], 1: ["#v-c", 6, 0.1], 2: ["#v-t", 5, 0.1], 3: ["#v-g", 5, 0.1] };
  const muestra = (k, t) => {
    tl.fromTo(`#v-ch${k}`, { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, t);
    M.clase(`#v-ch${k}`, t, "fm-card v-ch on");
    if (k > 0) M.clase(`#v-ch${k - 1}`, t, "fm-card v-ch");
    M.sonido(t, "archivo", { db: -5 });
    if (k === 0) tl.to("#v-vsl", { opacity: 0, duration: 0.25 }, t + 0.1);
    else tl.to(`#v-vw${k - 1}`, { opacity: 0, x: -50, duration: 0.3, ease: "power2.in" }, t);
    tl.fromTo(`#v-vw${k}`, { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, t + 0.12);
    tl.fromTo(`#v-vw${k} .v-ic`, { scale: 0.5 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, t + 0.2);
    const [p, n, g] = filas[k];
    for (let j = 0; j < n; j++) tl.fromTo(`${p}${j}`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, t + 0.4 + j * g);
  };
  muestra(0, 2.85);
  muestra(1, 4.85);
  muestra(2, 7.35);
  tl.set("#v-reglas", { opacity: 0 }, 0);
  tl.fromTo("#v-reglas", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 8.5);
  // "reglas de negocio" (10.16): las reglas se encienden una a una
  tl.to("#v-reglas", { borderColor: "#5b3fd9", backgroundColor: "#faf8ff", duration: 0.3 }, 10.1);
  [0, 1, 2].forEach((k) => {
    tl.to(`#v-r${k}`, { backgroundColor: "#5b3fd9", color: "#ffffff", duration: 0.2 }, 10.2 + k * 0.25);
    tl.to(`#v-r${k}`, { scale: 1.06, duration: 0.1, yoyo: true, repeat: 1 }, 10.2 + k * 0.25);
    M.sonido(10.2 + k * 0.25, "tic", { db: -9, tono: k });
  });
  tl.to("#v-reglas", { scale: 1.015, duration: 0.14, yoyo: true, repeat: 1 }, 11.68);
  muestra(3, 12.85);

  // =============================================================== contexto (15.5–27.17)
  M.clase("#v-ch3", 15.55, "fm-card v-ch");
  [0, 1, 2, 3].forEach((k) => tl.to(`#v-ch${k}`, { scale: 1.04, duration: 0.12, yoyo: true, repeat: 1 }, 15.6 + k * 0.1));
  tl.to("#v-vw3", { opacity: 0, scale: 0.96, duration: 0.35, ease: "power2.in" }, 16.0);
  M.sonido(16.0, "whoosh", { db: -12 });
  tl.fromTo("#v-disc", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, 16.4);
  tl.set("#v-clw", { opacity: 1 }, 16.75);
  M.aterriza("#v-clw", "#v-ck", 16.75, -760);
  M.blink("v-ck", 17.7);

  tl.fromTo("#v-ctx", { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.6)" }, 17.85);
  M.sonido(17.88, "pop", { db: -2 });
  [0, 1, 2, 3].forEach((k) => tl.to(`#v-ln${k}`, { opacity: 1, duration: 0.3 }, 17.95 + k * 0.06));
  // los archivos fluyen hacia Claude
  const pasada = (t0, dk, dj, conOk) => {
    [0, 1, 2, 3].forEach((k) => {
      const c = pt[`c${k}`];
      for (let j = 0; j < 3; j++) {
        const t = t0 + k * dk + j * dj, sel = `#v-dt${k}${j}`;
        tl.fromTo(sel, { x: c.x - 14, y: c.y, opacity: 0, scale: 0.6 }, { x: fin[k].x, y: fin[k].y, scale: 1, duration: 0.7, ease: "power1.in" }, t);
        tl.to(sel, { opacity: 1, duration: 0.12 }, t);
        tl.to(sel, { opacity: 0, duration: 0.1 }, t + 0.62);
      }
      if (conOk) {
        tl.fromTo(`#v-ok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, t0 + k * dk + 2 * dj + 0.7);
        M.sonido(t0 + k * dk + 2 * dj + 0.7, "tic", { db: -9, tono: k });
      }
    });
    tl.to("#v-disc", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, t0 + 0.7);
    tl.to("#v-disc", { scale: 1.04, duration: 0.15, yoyo: true, repeat: 1 }, t0 + 3 * dk + 2 * dj + 0.7);
  };
  pasada(18.0, 0.14, 0.32, true);
  M.salta("#v-clw", 19.1, -40);
  M.blink("v-ck", 20.3);
  M.bob("v-ck", 20.6, 23.9, -0.25, 0.4);
  M.blink("v-ck", 22.4);
  pasada(24.1, 0.1, 0.28, false);
  M.salta("#v-clw", 25.6, -60);
  tl.fromTo("#v-cok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, 25.65);
  M.exito(25.65);
  M.blink("v-ck", 26.5);
});
