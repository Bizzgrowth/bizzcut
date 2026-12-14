const VOZ0 = 0.0, DUR = 5.3333;
const PAL = [[0.233, 0.373, "hoy"], [0.373, 0.533, "te"], [0.533, 0.653, "voy"], [0.653, 0.733, "a"], [0.733, 1.093, "mostrar"], [1.093, 1.433, "cómo"], [1.433, 1.893, "hacerlo"], [1.893, 2.473, "utilizando"], [2.473, 2.633, "un"], [2.633, 3.013, "proyecto"], [3.013, 3.493, "open"], [3.493, 3.753, "source"], [3.753, 3.933, "de"], [3.933, 4.273, "GitHub"], [4.273, 4.613, "y"], [4.613, 4.933, "Cloud"], [4.933, 5.233, "Code."]];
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
  // hoy(0) te(1) voy(2) a(3) mostrar(4) cómo(5) hacerlo(6) utilizando(7) un(8) proyecto(9) open(10) source(11) de(12) GitHub(13)
  // y(14) Claude(15) Code(16)
  const { tl } = M;
  M.ocultar(["#logo", "#ttl", "#ch1", "#ch2", "#ch3"], 0);
  tl.fromTo("#logo", { opacity: 0, scale: 0.6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.8)" }, 0.1);
  M.sonido(0.15, "pop", { db: -6 });
  M.up("#ttl", t(4) - 0.2);
  M.pop("#ch1", t(10) - 0.05);
  M.pop("#ch2", t(13) - 0.05);
  M.pop("#ch3", t(15) - 0.05);
  M.salta("#cwc", t(16) + 0.1, -10);
  tl.to(".pres", { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
