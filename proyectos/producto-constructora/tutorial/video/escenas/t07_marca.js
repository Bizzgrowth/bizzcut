const DUR = 8.3333;
const PAL = [[0.093, 0.493, "Después,"], [0.493, 0.793, "la"], [0.793, 1.153, "marca:"], [1.313, 1.613, "«Cambia"], [1.613, 1.753, "el"], [1.753, 2.033, "nombre"], [2.033, 2.253, "a"], [2.253, 2.673, "Pinturas"], [2.673, 3.193, "Medina,"], [3.333, 3.613, "usa"], [3.613, 4.053, "este"], [4.053, 4.333, "logo"], [4.333, 4.673, "y"], [4.673, 4.893, "estos"], [4.893, 5.353, "colores,"], [5.353, 5.633, "y"], [5.633, 5.873, "pon"], [5.633, 6.013, "el"], [6.013, 6.193, "logo"], [6.193, 6.633, "también"], [6.633, 6.853, "en"], [6.853, 7.073, "el"], [7.073, 7.413, "PDF"], [7.413, 7.733, "del"], [7.733, 8.273, "presupuesto»."]];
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
  // «Después, la marca: «Cambia el nombre a Pinturas Medina, usa este logo y estos colores, y pon el logo también en el
  //  PDF del presupuesto».»
  const W = V3(M), { tl } = M;
  
// lo ya hecho de la sesión: visible, con sus puntos en verde (el error del transcriptor queda en rojo)
document.querySelectorAll(".prev .h").forEach((e) => e.classList.remove("h"));
document.querySelectorAll(".prev .dot.run").forEach((e) => (e.className = "dot ok"));
{ const e = document.querySelector(".prev #i-b2-d"); if (e) e.className = "dot err"; }

  tl.set("#v-panel", { height: "330px" }, 0);
  // Claude termina las partidas (pedido anterior)
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  M.spin("sp", 0, w("presupuesto") + 0.4);
  paso("p-r1", 0.05, 0.2);
  paso("p-w1", 0.35);
  paso("p-e1", 0.8);
  paso("p-b1", 1.2, 0.45);
  M.respuesta("#p-x1", 1.9);
  // «la marca»: se abre el logo en el explorador
  const m = M.medir({ iso: ["#x-isotipo", 0.3, 0.5], caja: ["#in-vacio", 0.3, 0.5] });
  M.curIn("cur", 0.1, { x: m.iso.x + 120, y: m.iso.y + 120 });
  M.curTo("cur", 0.15, m.iso, 0.6);
  const tIso = w("marca") - 0.2;
  M.clic("cur", tIso);
  tl.set("#tb-svg", { display: "" }, tIso + 0.05);
  tl.set("#tb-tx", { className: "v-tab prev" }, tIso + 0.05);
  tl.set("#ip", { display: "block" }, tIso + 0.05);
  tl.set("#lg-tx", { display: "none" }, tIso + 0.05); tl.set("#lg-svg", { display: "inline" }, tIso + 0.05);
  tl.set("#x-isotipo", { className: "ex-r f0 act" }, tIso + 0.05);
  tl.set("#x-precios-pinturas-medina_txt", { className: "ex-r f0" }, tIso + 0.05);
  // a la caja de Claude y se escribe el pedido
  M.curTo("cur", tIso + 0.2, m.caja, 0.5);
  M.clic("cur", tIso + 0.75);
  M.fout("#cur", tIso + 0.95, 0.2);
  const t0 = w("Cambia") - 0.05;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t0, (wf("presupuesto") - 0.1 - t0) / largo);
  const tE = Math.min(fp + 0.12, DUR - 0.3);
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-marca", tE);
  W.rotulo("#rot", 0.3, 4.0);
});
