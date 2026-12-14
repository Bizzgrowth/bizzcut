// v2_17 · El reto del Día 4 (18.00 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  0     "Ahora sí… ponerlo en práctica"     RETO · DÍA 4 grande y centrado, con Clawd (armado en el fotograma 0)
//  2.85  "reto del día 4"                    la cabecera sube a su sitio · 3.2 cuatro huecos + el de #Día4
//  3.65  "elegir una tarea"                  1 · Elige una tarea · 5.38 "frecuentemente" ↻ frecuente · 6.16 "inteligencia artificial" tu IA
//  7.34  "Construye un prompt"               2 · Tu prompt · 8.86 "cinco piezas" con 5 piezas + las cinco pastillas
// 10.12  "el día de hoy"                     #Día4 · 10.3 Clawd aterriza encima
// 11.06  "crea tu propio archivo"            3 · Crea tu · 12.18 CLAUDE.md · 13.86 instrucciones · 14.62 contexto del negocio
// 16.3   "compares"                          4 · Compara · 16.95 Antes · 17.3 → · 17.57 Después ✓ · remate #Día4 + Clawd salta
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const ACTIVO = "#c3c7fb", NORMAL = "#ebe5da";

  // ---------------- medir antes de animar
  const pt = M.medir({ hd: ["#e17-hd", 0, 0], hd1: ["#e17-hd", 1, 1] });

  // ---------------- 0 · cabecera grande y centrada (fotograma 0 ya armado)
  const S0 = 1.9, w = pt.hd1.x - pt.hd.x, h = pt.hd1.y - pt.hd.y;
  tl.set("#e17-hd", { transformOrigin: "0 0", scale: S0, x: 960 - (S0 * w) / 2 - pt.hd.x, y: 405 - (S0 * h) / 2 - pt.hd.y }, 0);
  M.ocultar(["#e17-cw"], 0);
  M.bob("e17-hcl", 0, 2.6, -6);
  M.blink("e17-hcl", 0.7);
  M.salta("#e17-hcw", 1.45, -40);
  tl.fromTo("#e17-t em", { scale: 1 }, { scale: 1.08, transformOrigin: "0% 60%", duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 1.5);
  M.blink("e17-hcl", 2.3);

  // ---------------- 2.85 · la cabecera sube; huecos
  tl.to("#e17-hd", { x: 0, y: 0, scale: 1, duration: 0.75, ease: "power3.inOut" }, 2.85);
  M.sonido(2.85, "whoosh", { db: -12 });
  tl.to("#e17-hcw", { y: 70, opacity: 0, duration: 0.42, ease: "power2.in" }, 2.85);
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#e17-sl${k}`, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 3.2 + k * 0.06));
  tl.fromTo("#e17-hsl", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 3.45);

  // ---------------- ayudantes
  const fila = (k, t, prev) => {
    tl.fromTo(`#e17-r${k}`, { opacity: 0, y: 30, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)" }, t);
    tl.set(`#e17-r${k}`, { borderColor: ACTIVO }, t);
    tl.fromTo(`#e17-n${k}`, { scale: 0.4 }, { scale: 1, duration: 0.45, ease: "back.out(2.6)" }, t + 0.06);
    tl.fromTo(`#e17-ic${k}`, { scale: 0.6, rotation: -10 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.2)" }, t + 0.1);
    tl.to(`#e17-sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.15);
    if (prev !== undefined) tl.to(`#e17-r${prev}`, { borderColor: NORMAL, duration: 0.3 }, t);
    M.sonido(t, "pop", { db: -4, tono: k });
  };
  const ch = (sel, t, k = 0) => {
    tl.fromTo(sel, { opacity: 0, y: 14, scale: 0.88 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }, t);
    M.sonido(t + 0.02, "tic", { db: -7, tono: k });
  };
  const palabra = (sel, t) => tl.fromTo(sel, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, t);

  // ---------------- 1 · elige una tarea
  fila(0, 3.65);
  ch("#e17-c00", 5.38, 0);
  tl.fromTo("#e17-c00 svg", { rotation: -180 }, { rotation: 0, duration: 0.6, ease: "back.out(1.6)" }, 5.42);
  ch("#e17-c01", 6.16, 1);

  // ---------------- 2 · tu prompt con 5 piezas
  tl.set("#e17-t1b", { opacity: 0 }, 0);
  fila(1, 7.34, 0);
  palabra("#e17-t1b", 8.86);
  [0, 1, 2, 3, 4].forEach((k) => {
    const t = 8.92 + k * 0.11;
    tl.fromTo(`#e17-pz${k}`, { opacity: 0, y: 18, scale: 0.7 }, { opacity: 1, y: 0, scale: 1, duration: 0.38, ease: "back.out(2.4)" }, t);
    M.sonido(t + 0.02, "tic", { db: -8, tono: k });
  });

  // ---------------- #Día4 ("el día de hoy")
  tl.fromTo("#e17-hc", { opacity: 0, y: 36, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.5)" }, 10.12);
  tl.fromTo("#e17-sh", { scale: 0.5, rotation: -90 }, { scale: 1, rotation: 0, duration: 0.65, ease: "back.out(2)" }, 10.2);
  tl.to("#e17-hsl", { opacity: 0, duration: 0.2 }, 10.3);
  M.sonido(10.14, "pop", { db: -2 });
  tl.set("#e17-cw", { opacity: 1 }, 10.45);
  M.aterriza("#e17-cw", "#e17-cl", 10.45, -420);
  M.blink("e17-cl", 11.6);

  // ---------------- 3 · crea tu CLAUDE.md
  tl.set("#e17-t2b", { opacity: 0 }, 0);
  fila(2, 11.06, 1);
  tl.fromTo("#e17-t2b", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, transformOrigin: "0% 60%", duration: 0.42, ease: "back.out(2.2)" }, 12.18);
  M.sonido(12.2, "pop", { db: -5, tono: 2 });
  ch("#e17-c20", 13.86, 0);
  ch("#e17-c21", 14.62, 1);
  M.blink("e17-cl", 14.0);

  // ---------------- 4 · compara el antes y el después
  fila(3, 16.3, 2);
  ch("#e17-c30", 16.95, 0);
  tl.fromTo("#e17-fl3", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 17.25);
  tl.fromTo("#e17-c31", { opacity: 0, y: 14, scale: 0.88 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }, 17.55);
  tl.fromTo("#e17-c31 .e17-okc", { scale: 0.3 }, { scale: 1, duration: 0.4, ease: "back.out(2.8)" }, 17.6);
  M.sonido(17.57, "aceptar", { db: -7 });

  // ---------------- remate: #Día4 late y Clawd salta
  tl.to("#e17-hc", { scale: 1.05, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 17.55);
  M.salta("#e17-cw", 17.45, -34);
  M.exito(17.6);
});
