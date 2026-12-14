Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const $ = (s) => document.querySelector(s);
  tl.set("#tt", { opacity: 0 }, w("abrimos") - 0.1);
  // estado "maximizado" del panel (para medir y para el cambio en el tiempo)
  const maxOn = () => { $("#v .v-ed").style.display = "none"; Object.assign($("#v-panel").style, { height: "auto", flex: "1" }); };
  const maxOff = () => { $("#v .v-ed").style.display = ""; Object.assign($("#v-panel").style, { height: "210px", flex: "" }); };
  const TODO = ["#g-ban", "#t-inw", "#t-u", "#g-rd", "#g-v", "#g-env", "#g-up", "#g-sd", "#g-ans", "#g-rd-res", "#g-v-res", "#g-env-res", "#g-up-res", "#g-sd-res"];
  const p = M.medir({ sh: ["#t-sh", 0, 0.5], u: ["#t-umsg", 0, 0.5], rd: "#g-rd-1", v: "#g-v-1", vF: "#g-v-1", env: "#g-env-1", envF: "#g-env-r3",
    up: "#g-up-1", upF: "#g-up-r3", sd: "#g-sd-1", sdF: "#g-sd-r2", a0: "#a-0", a3: "#a-3" }, { mostrar: TODO, antes: maxOn });
  maxOff();
  const p0 = M.medir({ inp: "#t-in", ban: "#g-ban" }, { mostrar: ["#g-ban", "#t-inw"], antes: maxOn }); maxOff();
  const p1 = M.medir({ inp: "#t-in" }, { mostrar: ["#g-ban", "#t-inw", "#t-u", "#g-rd", "#g-rd-res", "#t-spin"], antes: maxOn }); maxOff();
  const pm = M.medir({ sh: ["#t-sh", 0, 0.5] });
  const pe = M.medir({ ex: ["#x-0", 0, 0] });
  const L = p.sh.x - 2, TOP = p.sh.y - 16, FIL = 23;
  // encuadre: el texto de Claude llena el cuadro (zoom según cuánto contenido hay; si no cabe, sigue lo último)
  const enc = (t, bot, d, smax) => {
    const s = Math.min(smax, Math.max(1.75, (864 * 0.94) / (bot - TOP)));
    const vis = 864 / s;
    const yc = bot - TOP <= vis * 0.94 ? TOP + vis / 2 : bot - vis / 2 + 14;
    M.camL("cam", t, s, L, yc, d);
  };
  M.ocultar(["#t-cl"], 0);
  // 1 · la carpeta del proyecto en VS Code
  M.cam("cam", w("carpeta") - 0.3, 1.55, { x: pe.ex.x + 420, y: pe.ex.y + 240 }, 0.6);
  // 2 · ejecuta Claude Code en la terminal integrada (con el README arriba)
  const tX = w("ejecutamos") - 0.25;
  M.camL("cam", tX, 1.7, L, pm.sh.y - 150, 0.45);
  tl.set("#t-cl", { opacity: 1 }, tX + 0.3);
  M.type("#t-cl", tX + 0.3, 0.05);
  const tB = w("Code", 2) + 0.35;
  M.enter(tB);
  // Claude Code arranca: el panel se maximiza y el encuadre se ajusta al texto
  tl.set("#v .v-ed", { display: "none" }, tB); tl.set("#v-panel", { height: "auto", flex: "1" }, tB);
  M.on("#g-ban", tB); M.on("#t-inw", tB);
  M.sonido(tB + 0.05, "respuesta", { db: -6 });
  enc(tB, p0.inp.y + 2 * FIL, 0, 2.4);
  // 3 · le pide que lo instale y lo ponga a funcionar
  const tA = M.type("#t-ask", w("pedimos") - 0.15, 0.03);
  const tE = Math.max(tA + 0.2, w("funcionar") + 0.2);
  M.enter(tE);
  M.off("#t-ask", tE); M.on("#t-u", tE); M.on("#t-spin", tE);
  // 4 · lee el proyecto
  const tR = w("lee") - 0.15;
  M.lineas(["#g-rd"], tR); M.lineas(["#g-rd-res"], tR + 0.45); M.clase("#d-rd", tR + 0.45, "dot ok");
  enc(tR - 0.1, p1.inp.y + 2 * FIL, 0.5, 2.4);
  // 5 · revisa los requisitos (Node y Docker)
  const tV = w("revisa") - 0.15;
  M.lineas(["#g-v"], tV); M.lineas(["#g-v-res"], w("requisitos")); M.clase("#d-v", w("requisitos"), "dot ok");
  enc(tV, p.env.y + 5 * FIL, 0.5, 2.2);
  // 6 · crea la configuración con contraseñas seguras
  const tN = w("crea") - 0.15;
  M.lineas(["#g-env"], tN); M.lineas(["#g-env-res"], w("contraseñas") - 0.1); M.clase("#d-env", w("contraseñas") - 0.1, "dot ok");
  enc(tN, p.envF.y + 6 * FIL, 0.5, 2.0);
  // 7 · levanta todo con Docker
  const tU = w("levanta") - 0.15;
  M.lineas(["#g-up"], tU); M.lineas(["#g-up-res"], w("Docker") - 0.1); M.clase("#d-up", w("Docker") - 0.1, "dot ok");
  enc(tU - 0.1, p.upF.y + 6 * FIL, 0.5, 1.9);
  // 8 · carga datos de ejemplo y avisa dónde abrirlo
  const tS = w("carga") - 0.15;
  M.lineas(["#g-sd"], tS); M.lineas(["#g-sd-res"], w("datos")); M.clase("#d-sd", w("datos"), "dot ok");
  enc(tS, p.sdF.y + 6 * FIL, 0.45, 1.9);
  const tF = w("ejemplo") - 0.15;
  M.spin("sp", tE, tF); M.off("#t-spin", tF);
  M.respuesta("#g-ans", tF);
  enc(tF, p.a3.y + 5 * FIL, 0.35, 1.9);
});
