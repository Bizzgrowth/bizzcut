Motor.iniciar("escena", (M) => {
  const { tl } = M;
  rot(tl, "#r3", 0, 3.5);
  M.ocultar(["#t-cl"], 0);
  // 1 · la carpeta del proyecto abierta en VS Code (explorador y README)
  M.curIn("cur", 0.2, { x: 760, y: 420 });
  M.curTo("cur", w("carpeta") - 0.1, { x: 150, y: 190 }, 0.9);
  // 2 · abre la terminal integrada y ejecuta Claude Code
  const tP = w("ejecutamos") - 0.25;
  M.sonido(tP, "atajo");
  tl.set("#v-panel", { display: "flex" }, tP);
  tl.set("#t-cl", { opacity: 1 }, tP + 0.35);
  M.type("#t-cl", tP + 0.35, 0.07);
  const tB = w("Code", 2) + 0.3;
  M.enter(tB);
  // Claude Code arranca en la terminal de abajo (vista natural: el README sigue arriba)
  M.on("#g-ban", tB); M.on("#t-inw", tB);
  M.sonido(tB + 0.05, "respuesta", { db: -6 });
  M.curTo("cur", tB + 0.1, { x: 900, y: 330 }, 0.6);
  // 3 · le pide que lo instale y lo ponga a funcionar
  const tA = M.type("#t-ask", w("pedimos") - 0.2, 0.026);
  const tE = Math.max(tA + 0.2, w("funcionar") + 0.15);
  M.enter(tE);
  M.off("#t-inw", tE); M.on("#t-u", tE); M.on("#t-spin", tE);
  // 4 · trabaja: cada paso aparece cuando la voz lo nombra
  const paso = (g, d, t, tRes) => { M.lineas([g], t); M.lineas([g + "-res"], tRes); M.clase(d, tRes, "dot ok"); };
  paso("#g-rd", "#d-rd", w("lee") - 0.15, w("proyecto") + 0.1);
  paso("#g-v", "#d-v", w("revisa") - 0.15, w("requisitos"));
  paso("#g-env", "#d-env", w("crea") - 0.15, w("contraseñas"));
  maximizar(M, tl, w("levanta") - 0.3);   // la salida ya llena el panel: se maximiza
  paso("#g-up", "#d-up", w("levanta") - 0.15, w("Docker") - 0.05);
  paso("#g-sd", "#d-sd", w("carga") - 0.2, w("datos") - 0.05);
  const tF = w("ejemplo") - 0.35;
  M.spin("sp", tE, tF); M.off("#t-spin", tF);
  M.respuesta("#g-ans", tF);
  M.on("#t-inw", tF); M.off("#t-ask", tF);
});
