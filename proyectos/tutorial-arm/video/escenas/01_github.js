Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#ghc", "#copied", "#cur"], 0);
  // 1 · Safari vacío: se escribe la dirección del repo y carga la página real
  const nv = M.navegar("sf", 0.25, "github.com/Bizzgrowth/bizzgrowth-arm", { cursor: false });
  tl.set("#bl", { display: "none" }, nv.cambio);
  tl.set("#gh", { y: 0 }, 0);
  // 2 · scroll lento, a ritmo de lectura: repo → README → Qué es → Capturas (sin zoom de cámara)
  const S = (t, y, d) => [t, d, -y, "sine.inOut"];
  pista(tl, "#gh", "y", 0, [
    S(nv.cargada + 0.8, 330, 4.0),              // los archivos del repo y el About
    S(w("Hoy") - 0.1, 1519, 1.8),              // README: Bizzgrowth ARM, qué hace
    S(w("Este") - 0.1, 1926, 1.4),             // Qué es: portal público, panel, Empleado IA
    S(w("Reúne") - 0.35, 2384, 1.0),           // Capturas del README
    S(w("Primero") + 0.05, 0, 1.3),            // vuelve arriba
  ]);
  M.curIn("cur", nv.cargada + 0.6, { x: 1180, y: 560 });
  // las imágenes del README se abren en grande (clic → vista de imagen → atrás), unos 2,5 s cada una
  const inp = document.querySelector("#sf-in"), dGh = inp.__dom;
  const dRaw = dGh.cloneNode(false); dRaw.textContent = "raw.githubusercontent.com"; dRaw.style.display = "none";
  dGh.parentNode.insertBefore(dRaw, dGh.nextSibling);
  const atras = M.medir({ b: "#sf .sf-nav svg:first-child" }).b;
  const abrir = (n, x, y, t, dur) => {
    M.curTo("cur", t - 0.55, { x, y }, 0.5);
    M.clic("cur", t);
    M.cargar("sf", t + 0.03, 0.3);
    tl.set("#iv", { display: "block" }, t + 0.15); tl.set(`#iv-${n}`, { display: "block" }, t + 0.15);
    tl.set(dGh, { display: "none" }, t + 0.15); tl.set(dRaw, { display: "block" }, t + 0.15);
    // atrás
    const tb = t + 0.15 + dur;
    M.curTo("cur", tb - 0.5, { x: atras.x, y: atras.y }, 0.45);
    M.clic("cur", tb);
    tl.set("#iv", { display: "none" }, tb + 0.08); tl.set(`#iv-${n}`, { display: "none" }, tb + 0.08);
    tl.set(dRaw, { display: "none" }, tb + 0.08); tl.set(dGh, { display: "block" }, tb + 0.08);
    return tb + 0.08;
  };
  let t = abrir("portal", 331, 372, w("portal") - 0.4, 2.5);        // portal de inmuebles
  t = abrir("dashboard", 331, 700, t + 0.6, 2.5);                    // el panel de tu equipo
  t = abrir("bandeja", 824, 700, t + 0.6, 2.5);                      // el empleado de IA responde en segundos
  M.curTo("cur", t + 0.1, { x: 1180, y: 560 }, 0.6);
  // 3 · Primero, entramos a GitHub: el repositorio, Code y copiar la dirección
  rot(tl, "#r1", w("Primero") + 0.2, null);
  const tT = w("buscamos") - 0.4;
  M.curTo("cur", tT, { x: 205, y: 235 + 76 + 17 }, 0.7);
  const tC = w("repositorio") - 0.05;
  M.curTo("cur", tC, { x: 1030, y: 326 + 76 + 20 }, 0.55);
  M.clic("cur", tC + 0.6);
  tl.set("#ghc", { opacity: 1 }, tC + 0.65);
  M.sonido(tC + 0.65, "menu");
  const tK = tC + 0.8;
  M.curTo("cur", tK, { x: 1066, y: 502 + 76 }, 0.45);
  M.clic("cur", tK + 0.5);
  M.fin("#copied", tK + 0.55, 0.12);
});
