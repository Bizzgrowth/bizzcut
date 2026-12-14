Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // el repositorio (es open source): título del repo, un resaltado sutil
  M.curIn("cur", 0.05, { x: 900, y: 420 });
  marcar(tl, "#h-t", w("repositorio") - 0.1, w("enlace") - 0.4);
  // el enlace: clic en la barra de direcciones → URL completa seleccionada
  const inp = document.querySelector("#sf-in"), tx = inp.querySelector(".tx"), car = inp.querySelector(".icaret");
  const s = document.createElement("span"); s.className = "sel-old"; s.textContent = "https://github.com/Bizzgrowth/bizzgrowth-arm";
  s.style.display = "none"; tx.appendChild(s);
  const tA = w("enlace") - 0.25;
  M.curTo("cur", tA - 0.75, { x: 770, y: 50 }, 0.7);
  M.clic("cur", tA);
  tl.set(inp, { visibility: "visible" }, tA + 0.05); tl.set(s, { display: "inline" }, tA + 0.05);
  if (car) tl.set(car, { opacity: 0 }, tA + 0.05);
  M.curTo("cur", tA + 0.4, { x: 900, y: 160 }, 0.6);
});
