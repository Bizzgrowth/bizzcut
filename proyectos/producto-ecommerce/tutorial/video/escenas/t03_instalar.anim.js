Motor.iniciar("escena", (M) => {
  // Ahí mismo abrimos Claude Code y le decimos qué queremos: «Instala este proyecto con Docker, carga la tienda de ejemplo
  // y avísame cuando esté listo». Mientras Claude trabaja, revisa qué necesita el proyecto, levanta el panel, el agente y
  // la bandeja del equipo, y si algo falla, lo corrige él mismo. Cuando termina, nos deja el enlace del panel y las contraseñas.
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5] });
  W.rotulo("#rot", 0.3, w("Mientras"));
  // «Ahí mismo abrimos Claude Code»: abre la terminal integrada y arranca claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.05, m.tg, 0.4);
  const tOpen = w("abrimos") - 0.2;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex", height: "318px" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.3, 0.06);
  M.enter(fc + 0.08);
  M.off("#zk", fc + 0.08);
  const tBan = fc + 0.1;
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // el pedido, al ritmo de la voz
  M.off("#in-vacio", w("Instala") - 0.15); M.on("#in-tx", w("Instala") - 0.15);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", w("Instala") - 0.1, (wf("listo") - 0.05 - w("Instala")) / largo);
  const tE = fp + 0.2;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, w("termina") + 0.9);
  tl.to("#v-panel", { height: "520px", duration: 0.6, ease: "power2.inOut" }, tE + 0.1);
  // «revisa qué necesita el proyecto»
  M.lineas(["#r1"], w("revisa") - 0.1);
  M.clase("#r1-d", w("revisa") + 0.35, "dot ok"); M.on("#r1-r", w("revisa") + 0.35);
  M.respuesta("#x1", w("proyecto", 2) - 0.05);
  // «levanta el panel, el agente y la bandeja del equipo»
  M.on("#b1", w("levanta") - 0.05);
  M.off("#sp-a", w("levanta")); M.on("#sp-b", w("levanta"), "inline");
  // «y si algo falla, lo corrige él mismo»
  const tErr = w("falla") - 0.05;
  M.clase("#b1-d", tErr, "dot err"); M.on("#b1-r", tErr); M.error(tErr);
  M.respuesta("#x2", w("corrige") - 0.1);
  M.on("#b2", w("mismo", 2) - 0.05);
  // «Cuando termina»: en marcha y con la tienda de ejemplo cargada
  const tOk = w("Cuando", 2) - 0.05;
  M.clase("#b2-d", tOk, "dot ok"); M.on("#b2-r", tOk); M.exito(tOk);
  M.on("#b3", tOk + 0.3);
  M.off("#sp-b", tOk + 0.3); M.on("#sp-c", tOk + 0.3, "inline");
  M.clase("#b3-d", w("termina") + 0.55, "dot ok"); M.on("#b3-r", w("termina") + 0.55);
  M.off("#t-spin", w("termina") + 0.9);
  // «nos deja el enlace del panel y las contraseñas»
  M.respuesta("#x3", w("deja") - 0.05);
  // acercamiento al resumen: el borde izquierdo es el del panel (la barra lateral queda fuera entera, sin cortar rótulos)
  const pn = { x: 425 };   // borde izquierdo del panel (lógico), medido en la foto
  const sZ = 1536 / (1536 - pn.x + 4);
  M.camL("cam", w("enlace") - 0.25, sZ, pn.x - 2 + 36 / (1.25 * sZ), 700, 1.1);
});
