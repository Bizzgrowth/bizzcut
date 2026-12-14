// v2_13 · Usos de las skills (13.24 s; tiempos = palabras de Dayanne)
//  0.0  "el verdadero valor"            la skill facturar (la que ya creamos) al centro, con su ✓
//  2.8  "puedes crear skill para…"      se corre al primer lugar de la cuadrícula 3×2 y aparecen cinco huecos
//  4.0  ventas · 4.9 marketing · 5.6 atención al cliente · 7.4 reportes · 8.9 análisis de información
// 11.45 "cualquier proceso repetitivo"  banda con el ícono de repetir; la fila hace una ola
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const pt = M.medir({ c0: "#u-c0" });

  // fotograma 0: la skill que ya existe, grande y centrada
  tl.set("#u-c0", { x: 860 - pt.c0.x, y: 570 - pt.c0.y, scale: 1.8 }, 0);
  tl.to("#u-c0", { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power3.inOut" }, 2.75);
  M.sonido(2.75, "whoosh", { db: -12 });
  [1, 2, 3, 4, 5].forEach((k) => tl.fromTo(`#u-sl${k}`, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 3.05 + k * 0.08));

  // cada área aparece cuando ella la nombra
  const entra = (k, t) => {
    tl.fromTo(`#u-c${k}`, { opacity: 0, y: 34, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.7)" }, t);
    tl.fromTo(`#u-c${k} .fm-ic`, { scale: 0.6 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, t + 0.08);
    M.sonido(t, "pop", { db: -5, tono: k });
  };
  entra(1, 4.0);   // ventas
  entra(2, 4.9);   // marketing
  entra(3, 5.6);   // atención al cliente
  entra(4, 7.35);  // reportes
  entra(5, 8.85);  // análisis de información

  // cualquier proceso repetitivo
  tl.fromTo("#u-ban", { opacity: 0, y: 36 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 11.4);
  M.sonido(11.45, "pop", { db: -3 });
  tl.fromTo("#u-loop", { rotation: -200, scale: 0.6 }, { rotation: 0, scale: 1, duration: 0.9, ease: "back.out(1.6)" }, 11.45);
  tl.to("#u-loop", { rotation: 360, duration: 1.4, ease: "power2.inOut" }, 12.0);
  [0, 1, 2, 3, 4, 5].forEach((k) => tl.to(`#u-c${k}`, { y: -12, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 11.75 + k * 0.08));
});
