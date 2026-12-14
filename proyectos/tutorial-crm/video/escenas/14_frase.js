const VOZ0 = 0.0, DUR = 8.3667;
const PAL = [[0.627, 0.947, "porque"], [0.947, 1.127, "el"], [1.127, 1.387, "futuro"], [1.387, 1.587, "de"], [1.587, 1.787, "los"], [1.787, 2.147, "negocios"], [2.147, 2.407, "no"], [2.407, 2.607, "es"], [2.607, 2.827, "tener"], [2.827, 3.067, "más"], [3.067, 3.767, "herramientas"], [3.767, 4.067, "es"], [4.067, 4.507, "construir"], [4.507, 5.027, "sistemas"], [5.027, 5.287, "que"], [5.287, 5.667, "trabajen"], [5.667, 5.867, "por"], [5.867, 6.047, "ti"]];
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
  // porque(0) el(1) futuro(2) de(3) los(4) negocios(5) no(6) es(7) tener(8) más(9) herramientas(10) es(11) construir(12)
  // sistemas(13) que(14) trabajen(15) por(16) ti(17)
  const { tl } = M;
  M.ocultar(["#l1", "#l2"], 0);
  M.up("#l1", Math.max(0.1, t(1) - 0.25));
  M.up("#l2", t(11) - 0.2);
  tl.to("#ac", { backgroundSize: "100% 6px", duration: 0.45, ease: "power2.out" }, t(13));
  tl.to("#ac2", { backgroundSize: "100% 6px", duration: 0.7, ease: "power2.out" }, t(14));
  tl.to(".fr", { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
