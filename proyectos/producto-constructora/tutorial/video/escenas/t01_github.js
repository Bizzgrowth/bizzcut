const DUR = 13.6667;
const PAL = [[0.5, 0.9, "Esta"], [0.9, 1.06, "es"], [1.06, 1.14, "la"], [1.14, 1.4, "parte"], [1.4, 1.74, "que"], [1.74, 1.96, "más"], [1.96, 2.18, "nos"], [2.18, 2.82, "preguntan:"], [2.9, 3.18, "¿cómo"], [3.18, 3.5, "instalo"], [3.5, 4.0, "Bizzgrowth"], [4.0, 4.68, "Constructora"], [4.68, 4.78, "y"], [4.78, 5.06, "lo"], [5.06, 5.22, "pongo"], [5.22, 5.4, "a"], [5.4, 5.76, "funcionar"], [5.76, 5.92, "con"], [5.92, 6.16, "los"], [6.16, 6.34, "precios"], [6.34, 6.48, "de"], [6.48, 6.64, "mi"], [6.64, 6.94, "empresa?"], [7.14, 7.42, "Vamos"], [7.42, 7.62, "a"], [7.62, 7.76, "hacerlo"], [7.76, 8.04, "de"], [8.04, 8.54, "principio"], [8.54, 8.86, "a"], [8.86, 9.1, "fin,"], [9.1, 9.48, "con"], [9.48, 9.78, "Claude"], [9.78, 10.06, "Code."], [10.3, 10.42, "El"], [10.42, 10.78, "código"], [10.78, 11.12, "está"], [11.12, 11.2, "en"], [11.2, 11.46, "nuestro"], [11.46, 11.86, "GitHub."], [12.06, 12.36, "Copiamos"], [12.36, 12.52, "la"], [12.52, 12.8, "dirección"], [12.8, 13.02, "del"], [13.02, 13.7, "repositorio,"]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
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

// v3 · ayudas: resaltado sutil, rótulo discreto, scroll suave de una captura (como la rueda del trackpad)
const V3 = (M) => {
  const { tl } = M;
  const resalte = (id, t0, t1) => {
    tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.45, ease: "power1.in" }, t1);
  };
  const rotulo = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.4 }, t1);
  };
  // scroll de la página: y lógico (positivo hacia abajo), con suavizado de inercia
  const scroll = (sel, t0, y, d) => tl.to(sel, { y: -y, duration: d, ease: "sine.inOut" }, t0);
  // zoom moderado y lento, centrado en un punto lógico de la pantalla (máx. ×1,5)
  const zoom = (t0, s, p, d = 1.4) => M.cam("cam", t0, Math.min(1.5, s), p, d);
  const plano = (t0, d = 1.4) => M.camReset("cam", t0, d);
  return { resalte, rotulo, scroll, zoom, plano };
};

const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → su final. */
function w(q, k = 1, fin = false) {
  const qq = _n(q); let c = 0;
  const exacta = PAL.some((p) => _n(p[2]) === qq);   // si la palabra existe tal cual, solo cuenta esa (no «si» → «simulador»)
  for (const p of PAL) { const n = _n(p[2]); if (exacta ? n === qq : n.startsWith(qq)) { c++; if (c === k) return fin ? p[1] : p[0]; } }
  throw new Error("palabra no encontrada: " + q + " #" + k);
}
const wf = (q, k = 1) => w(q, k, true);
Motor.iniciar("escena", (M) => {
  // «Esta es la parte que más nos preguntan: ¿cómo instalo Bizzgrowth Constructora y lo pongo a funcionar con los precios
  //  de mi empresa? Vamos a hacerlo de principio a fin, con Claude Code. El código está en nuestro GitHub. Copiamos la
  //  dirección del repositorio, …»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const L = (v) => v * 1.25;
  M.ocultar("#cur", 0);
  // se escribe la dirección y carga el repositorio, ya en su README (título y lema arriba)
  const nv = M.navegar("sf", 0.15, "github.com/Bizzgrowth/bizzgrowth-constructora", { dominio: "github.com/Bizzgrowth/bizzgrowth-constructora", velocidad: 0.03, carga: 0.6 });
  const ad = document.querySelector("#sf-addr"), ph = document.createElement("span");
  ph.id = "sf-ph"; ph.innerHTML = '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="#8a8a8e" stroke-width="1.8"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.4 10.4l4.2 4.2"/></svg> Buscar o introducir nombre del sitio web';
  ad.appendChild(ph);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-ph", { opacity: 0 }, 0.15);
  tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  tl.set("#c1-s", { y: -L(1320) }, 0);
  tl.set("#c1", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  // «¿cómo instalo Bizzgrowth Constructora…»: el título y el lema
  W.resalte("#h1", w("Bizzgrowth") - 0.2, w("precios") - 0.1);
  // «…con los precios de mi empresa»: baja hasta «Qué resuelve» y resalta los presupuestos hechos de noche en Excel
  W.scroll("#c1-s", w("precios") - 0.3, L(2090), 2.4);
  W.resalte("#h2", w("precios") + 1.6, w("Claude", 1) + 0.6);
  // «El código está en nuestro GitHub»: baja hasta «Instalación rápida» (la raíz del repo, con sus commits, no se ve nunca)
  const Y = 4760;   // scroll (CSS de la captura) con el bloque del git clone a media pantalla
  W.scroll("#c1-s", w("codigo") - 0.45, L(Y), 1.3);
  W.resalte("#h3", w("codigo") + 0.85, w("Copiamos") + 0.2);
  W.rotulo("#rot", w("codigo") + 0.4);
  // «Copiamos la dirección del repositorio»: acerca el bloque y selecciona la URL del git clone, ⌘C
  M.camL("cam", w("Copiamos") - 0.55, 1.4, pg.x + L(65) - 30, pg.y + L(4946 - Y) + 40, 0.9);
  const ini = P(L(162), L(4946 - Y)), fin = P(L(628), L(4946 - Y) + 1);
  M.curIn("cur", w("GitHub") - 0.1, P(L(560), L(5060 - Y)));
  M.curTo("cur", w("GitHub") - 0.05, { x: ini.x - 2, y: ini.y }, 0.8);
  const tD = Math.max(w("GitHub") + 0.8, w("Copiamos") + 0.05);
  tl.to("#sel", { width: L(466), duration: 0.6, ease: "power1.inOut" }, tD);
  M.curTo("cur", tD, fin, 0.6);
  M.sonido(Math.max(tD + 0.65, w("direccion") + 0.05), "atajo");     // ⌘C
});
