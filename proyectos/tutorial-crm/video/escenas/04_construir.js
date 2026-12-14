const VOZ0 = 0.0, DUR = 1.9667;
const PAL = [[0.213, 0.413, "Vamos"], [0.413, 0.753, "a"], [0.753, 2.053, "construirlo."]];
const t = (i) => VOZ0 + PAL[i][0], tf = (i) => VOZ0 + PAL[i][1];
// Ayudas comunes (se anteponen a cada escena dentro de Motor.iniciar).
const AY = (M) => {
  const { tl } = M;
  // punto de una captura (coordenadas lógicas de la captura) → coordenadas lógicas de la pantalla
  const pagina = (sid) => M.medir({ p: [`#${sid}-page`, 0, 0] }).p;
  const capa = (a, t, de = null, d = 0) => {
    if (d) { tl.to(a, { opacity: 1, duration: d }, t); if (de) tl.to(de, { opacity: 0, duration: d }, t); }
    else { tl.set(a, { opacity: 1 }, t); if (de) tl.set(de, { opacity: 0 }, t); }
  };
  const caja = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.25 }, t1);
  };
  // título de sección: aparece desde 0, se va en t1
  const titulo = (id, t1) => {
    tl.fromTo(`#${id}-k`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.05);
    tl.fromTo(`#${id}-t`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 0.15);
    tl.to(`#${id}`, { opacity: 0, duration: 0.35, ease: "power1.in" }, t1);
    tl.set(`#${id}`, { display: "none" }, t1 + 0.36);
    M.sonido(0.1, "whoosh", { db: -10 });
  };
  return { pagina, capa, caja, titulo };
};

Motor.iniciar("escena", (M) => {
  // Vamos(0) a(1) construirlo(2) — tarjetas seguidas; la pausa después de la frase deja leerlas
  const { tl } = M;
  M.ocultar(["#kk", "#hh", "#p0", "#p1", "#p2", "#p3", "#f1", "#f2", "#f3"], 0);
  M.up("#kk", 0.05); M.up("#hh", 0.12);
  [0, 1, 2, 3].forEach((k) => {
    const x = t(1) + k * 0.2;
    if (k) tl.fromTo(`#f${k}`, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.25 }, x - 0.1);
    tl.fromTo(`#p${k}`, { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, x);
    M.sonido(x + 0.03, "pop", { db: -8, tono: k });
  });
  M.salta("#cw", t(2) + 0.5, -18);
  tl.to(".ag", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
