const VOZ0 = 0.5, DUR = 7.42;
const PAL = [[0.0, 0.2, "Hoy"], [0.2, 0.44, "vamos"], [0.44, 0.52, "a"], [0.52, 0.74, "hacer"], [0.74, 0.98, "cuatro"], [0.98, 1.32, "cosas."], [1.48, 1.98, "Encontrarlo"], [1.98, 2.06, "en"], [2.06, 2.36, "GitHub,"], [2.64, 3.12, "clonarlo,"], [3.48, 3.82, "instalarlo"], [3.82, 4.1, "con"], [4.1, 4.38, "Cloud"], [4.38, 4.64, "Code"], [4.64, 5.04, "y"], [5.04, 5.46, "adaptarlo"], [5.46, 5.56, "a"], [5.56, 5.66, "tu"], [5.66, 6.04, "negocio."]];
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
  const { tl } = M;
  M.ocultar(["#kk", "#hh", "#p0", "#p1", "#p2", "#p3", "#f1", "#f2", "#f3"], 0);
  M.up("#kk", 0.15); M.up("#hh", t(4) - 0.2);
  const tt = [t(6), t(9), t(10), t(15)];
  tt.forEach((x, k) => {
    if (k) tl.fromTo(`#f${k}`, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.3 }, x - 0.15);
    tl.fromTo(`#p${k}`, { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, x - 0.1);
    M.sonido(x - 0.05, "pop", { db: -6, tono: k });
  });
  M.blink("cw", t(12)); M.salta("#cw", t(11) + 0.1, -18);
  tl.to(".ag", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
