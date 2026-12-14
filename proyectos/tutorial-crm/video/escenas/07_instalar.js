const VOZ0 = 0.0, DUR = 15.1333;
const PAL = [[0.0, 0.26, "y"], [0.26, 0.88, "ejecutamos"], [0.88, 1.2, "Cloud"], [1.2, 1.56, "Code."], [1.9, 2.22, "Aquí"], [2.22, 2.34, "es"], [2.34, 2.58, "donde"], [2.58, 2.84, "empieza"], [2.84, 3.06, "la"], [3.06, 3.42, "magia."], [3.54, 3.74, "Le"], [3.74, 4.02, "pedimos"], [4.02, 4.22, "que"], [4.22, 4.42, "lea"], [4.42, 4.58, "el"], [4.58, 4.98, "proyecto,"], [5.48, 5.64, "instale"], [5.64, 5.88, "las"], [5.88, 6.48, "dependencias"], [6.48, 6.76, "y"], [6.76, 7.1, "ponga"], [7.1, 7.22, "a"], [7.22, 7.6, "funcionar"], [7.6, 7.9, "el"], [7.9, 8.46, "CRM"], [8.46, 9.08, "utilizando"], [9.08, 9.48, "Docker."], [9.8, 10.14, "Cloud"], [10.14, 10.6, "analiza"], [10.6, 10.84, "el"], [10.84, 11.12, "código,"], [11.12, 11.88, "identifica"], [11.88, 12.14, "los"], [12.14, 12.7, "requisitos"], [12.7, 12.86, "y"], [12.86, 13.04, "nos"], [13.04, 13.32, "ayuda"], [13.32, 13.5, "a"], [13.5, 13.76, "resolver"], [13.76, 14.06, "los"], [14.06, 14.36, "errores"], [14.36, 14.58, "de"], [14.58, 15.18, "instalación."]];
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
  // y(0) ejecutamos(1) Claude(2) Code(3) Aquí(4) es(5) donde(6) empieza(7) la(8) magia(9) Le(10) pedimos(11) que(12) lea(13) el(14)
  // proyecto(15) instale(16) las(17) dependencias(18) y(19) ponga(20) a(21) funcionar(22) el(23) CRM(24) utilizando(25) Docker(26)
  // Claude(27) analiza(28) el(29) código(30) identifica(31) los(32) requisitos(33) y(34) nos(35) ayuda(36) a(37) resolver(38)
  // los(39) errores(40) de(41) instalación(42)
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  const LH = 15, VH = 864;
  const m = M.medir({ main: ["#v .v-main", 0, 0], tg: ["#tg-off", 0.5, 0.5] }, { mostrar: ["#v-panel"] });
  const L = m.main.x + 18;
  const enPanel = (tt, s = 1.62, d = 0.8) => M.camL("cam", tt, s, L, VH - 22 - (VH / s) / 2 + 6, d);
  // «y ejecutamos Claude Code»: abre la terminal integrada y arranca claude
  M.cam("cam", 0, 1.0, { x: 768, y: 432 }, 0.01);
  M.curIn("cur", 0, { x: m.tg.x - 120, y: m.tg.y + 110 });
  M.curTo("cur", 0.02, m.tg, Math.max(0.2, t(1) - 0.1));
  const tOpen = t(1) + 0.05;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.25, 0.2);
  // Encuadre ceñido al panel de Claude Code: de justo encima de «% claude» al pie del panel, sin franjas vacías.
  // El texto se ajusta a un ancho W (el de la ventana visible), así el panel llena el cuadro 16:9.
  const flow = document.querySelector("#flow"), panel = document.querySelector("#v-panel");
  const ban = document.querySelector("#ban"), inw = document.querySelector("#inw");
  const vac = document.querySelector("#in-vacio"), itx = document.querySelector("#in-tx");
  const csP = [...document.querySelectorAll("#tw-p .c")], csC = [...document.querySelectorAll("#tw-cl .c")];
  document.head.insertAdjacentHTML("beforeend", "<style>#flow.ajuste .w { width: auto !important; }</style>");
  const estado = (W, lleno) => {
    const sv = [ban.className, inw.className, vac.style.display, itx.style.display, flow.style.right, flow.style.width, panel.style.display];
    const r = M.medir({ z: ["#zsh", 0, 0], pie: ["#v-panel", 0, 1], f: ["#flow", 0, 0], p0: ["#v-panel", 0, 0], c: ["#tw-cl", 1, 0] }, { antes: () => {
      flow.classList.add("ajuste"); panel.style.display = "flex"; flow.style.right = "auto"; flow.style.width = W + "px";
      ban.classList.remove("h"); inw.classList.remove("h"); csC.forEach((c) => (c.style.display = "inline"));
      if (lleno) { vac.style.display = "none"; itx.style.display = "block"; csP.forEach((c) => (c.style.display = "inline")); }
    } });
    r.top = flow.offsetTop; flow.classList.remove("ajuste");
    [ban.className, inw.className, vac.style.display, itx.style.display, flow.style.right, flow.style.width, panel.style.display] = sv;
    csP.forEach((c) => (c.style.display = "")); csC.forEach((c) => (c.style.display = ""));
    return r;
  };
  const MARG = 7, ancho = (s) => 1884 / (1.25 * s);
  const zshW = estado(600, false);
  const minW = Math.ceil(zshW.c.x - zshW.f.x + 14);              // «dayanne@… % claude» entra entero
  let W = 470, eB = null;
  for (let k = 0; k < 8; k++) { eB = estado(W, true); W = Math.max(minW, Math.round(ancho(VH / (eB.pie.y - eB.z.y + MARG)) - 16)); }
  eB = estado(W, true);
  const eA = estado(W, false);
  const HB = eB.pie.y - eB.z.y + MARG, HA = eA.pie.y - eA.z.y + MARG;
  const sB = Math.min(VH / HB, 1884 / (1.25 * (W + 16))), sA = VH / HA;
  const izq = eB.f.x - 6;
  const encuadre = (tt, s, H, pie, d) => M.camL("cam", tt, s, izq, pie - (VH / s) / 2, d);
  tl.set("#flow", { right: "auto", width: W, attr: { class: "ajuste" } }, 0);
  // antes de que arranque Claude Code, «% claude» ya está arriba, donde quedará (sin salto al aparecer el banner)
  tl.set("#flow", { top: eA.top, bottom: "auto" }, 0);
  // encuadre A (pedido en una línea): misma escala que B, alineado arriba («% claude» en el borde superior)
  const sA2 = Math.min(VH / HA, 1884 / (1.25 * (minW - 2)));      // lo más cerca posible sin cortar «% claude»
  const encA = (tt, d) => M.camL("cam", tt, sA2, izq, eA.pie.y - (VH / sA2) / 2, d);
  const fc = M.type("#tw-cl", tOpen + 0.12, 0.035);
  M.enter(fc + 0.08);
  M.off("#zk", fc + 0.08);
  const tBan = fc + 0.09;
  encA(tBan, 0.01);   // la toma completa de VS Code se mantiene hasta que arranca Claude Code: corte directo al encuadre
  tl.set("#flow", { top: "auto", bottom: 6 }, tBan);
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // «Aquí es donde empieza la magia: le pedimos que lea el proyecto, instale las dependencias y ponga a funcionar el CRM…»
  M.off("#in-vacio", t(10) - 0.2); M.on("#in-tx", t(10) - 0.2);
  const largo = document.querySelector("#tw-p").textContent.length;
  const stP = (t(26) + 0.2 - t(10)) / largo;
  const fp = M.type("#tw-p", t(10) - 0.15, stP);
  {
    const cw = (eA.c.x - eB.f.x) / "dayanne@MacBook-Pro bizzgrowth-crm % claude".length;   // ancho de un carácter
    // cuando el pedido pasa a la segunda línea todo sube una fila: la cámara acompaña y queda alineada al pie
    const tW = t(10) - 0.15 + (Math.floor(W / cw) - 3) * stP;
    encuadre(tW - 0.1, sB, HB, eB.pie.y, 0.3);
  }
  const tE = fp + 0.2;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, t(28));
  // «Claude analiza el código»: lee el README
  const tR = Math.max(tE + 0.25, t(27));
  M.lineas(["#r1"], tR);
  tl.set("#rd-code", { y: 0 }, 0);
  const top = (n) => document.querySelector(`#rd-l${n}`).offsetTop;
  const bot = (n) => { const e = document.querySelector(`#rd-l${n}`); return e.offsetTop + e.offsetHeight; };
  tl.to("#rd-code", { y: -top(88), duration: 0.8, ease: "power2.inOut" }, tR + 0.1);
  const edP = M.medir({ c: ["#rd", 0, 0] }).c;
  M.camL("cam", tR + 0.1, 1.7, edP.x + 10, edP.y + 190, 0.6);
  tl.set("#flow", { width: "auto", right: 20, attr: { class: "" } }, tR + 0.4);
  M.clase("#r1-d", tR + 0.4, "dot ok"); M.on("#r1-r", tR + 0.4);
  // «identifica los requisitos»: Docker con Compose v2 y openssl
  tl.set("#rd-box", { left: 60, top: top(93) - 2, width: 50 * 7.22, height: bot(93) - top(93) + 4 }, 0);
  tl.to("#rd-box", { opacity: 1, duration: 0.25 }, t(31));
  M.camL("cam", t(31) - 0.2, 2.0, edP.x + 10, edP.y + 34 + top(93) - top(88), 0.5);
  // corre el instalador
  tl.to("#rd-box", { opacity: 0, duration: 0.2 }, t(34) - 0.1);
  enPanel(t(34) - 0.15, 1.95, 0.5);
  M.respuesta("#x1", t(34) - 0.1);
  M.on("#b1", t(35) + 0.1);
  M.off("#sp-a", t(35)); M.on("#sp-b", t(35), "inline");
  tl.set("#x-_env", { display: "flex" }, t(36)); M.archivo("#x-_env", t(36));
  // «nos ayuda a resolver los errores de instalación»: falla la red de Docker → subred propia → en marcha
  const tErr = t(38) - 0.15;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.camL("cam", tErr, 2.05, L, VH - 22 - 6.5 * LH - 4 * 15, 0.4);
  M.on("#b2", t(40) - 0.05);
  M.spin("sp", t(40) - 0.05, t(42) + 0.1);
  M.off("#t-spin", t(42) + 0.15);
  M.clase("#b2-d", t(42) + 0.15, "dot ok"); M.on("#b2-r", t(42) + 0.15); M.exito(t(42) + 0.15);
  enPanel(t(42), 1.95, 0.5);
});
