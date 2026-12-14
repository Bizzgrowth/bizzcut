Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // A · Citas: visitas agendadas por el Empleado IA
  M.curIn("cur", 0.1, { x: 1100, y: 330 });
  marcar(tl, "#h-ci", w("atiende") - 0.2, w("sola") + 0.3);
  M.curTo("cur", w("agenda") - 0.4, { x: 1250, y: 700 }, 1.2);
  // B · el portal con la marca (corte en el cambio de frase)
  const tB = w("con") - 0.15;
  tl.set("#sa", { display: "none" }, tB); tl.set("#sb", { display: "block" }, tB);
  // el final del portal: últimos inmuebles, «¿Por qué Ceiba Propiedades?» y el pie con la marca
  const fondo = -(8986 / 1905 * 1536 - 788);
  tl.set("#po", { y: fondo + 1150 }, 0);
  pista(tl, "#po", "y", fondo + 1150, [[tB + 0.4, 3.2, fondo, "sine.inOut"]]);
  M.curIn("cur2", tB, { x: 1200, y: 520 });
  M.curTo("cur2", tB + 0.8, { x: 1240, y: 600 }, 1.5);
  // C · Claude Code: un pedido nuevo (se puede seguir modificando y ampliando)
  const tC = w("esto") - 0.45;
  tl.set("#sb", { display: "none" }, tC); tl.set("#sc", { display: "block" }, tC);
  M.type("#t-ask", tC + 0.7, 0.03);
});
