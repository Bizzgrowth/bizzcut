const VOZ0 = 0.5, DUR = 5.26;
const PAL = [[0.16, 0.38, "Te"], [0.38, 0.86, "presento"], [0.993, 1.467, "un"], [1.6, 2.36, "CRM"], [3.06, 3.4, "open"], [3.4, 3.66, "source"], [3.661, 3.669, "que"], [3.67, 3.685, "puedes"], [3.686, 3.706, "instalar"], [3.707, 3.711, "y"], [3.713, 3.73, "adaptar"], [3.731, 3.735, "a"], [3.737, 3.741, "tu"], [3.743, 3.76, "negocio."]];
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
  // índices: Te(0) presento(1) un(2) CRM(3) open(4) source(5) que(6) puedes(7) instalar(8) y(9) adaptar(10) a(11) tu(12) negocio(13)
  M.ocultar(["#logo", "#ttl", "#tag", "#ch1", "#ch2", "#ch3"], 0);
  tl.fromTo("#logo", { opacity: 0, scale: 0.6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.8)" }, Math.max(0.15, t(0) - 0.2));
  M.sonido(Math.max(0.15, t(0) - 0.2) + 0.05, "pop", { db: -6 });
  M.up("#ttl", t(3) - 0.15);
  M.pop("#ch1", t(4)); M.pop("#ch2", t(5) + 0.1);
  M.up("#tag", t(8) - 0.2);
  M.pop("#ch3", t(10));
  tl.to(".pres", { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
