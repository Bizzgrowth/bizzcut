Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const E = 1.25, L = (v) => v * E;
  M.ocultar("#cur", 0);
  // abre ya en el README (título y lema), sin la raíz del repo
  tl.set("#c1-s", { y: -L(1300) }, 0);
  W.resalte("#h1", w("agendar") - 0.2, w("cualquier") - 0.1);           // «agendar y pagar la seña por WhatsApp»
  W.scroll("#c1-s", w("cualquier") - 0.3, L(1990), 1.5);                  // Qué dolores resuelve
  W.resalte("#h2", w("cualquier") + 0.9, w("montarlo") + 0.2);
  // «Vamos a montarlo con Bizzgrowth Estética y Claude Code»: baja hasta la instalación rápida
  W.scroll("#c1-s", w("montarlo") + 0.1, L(4400), 2.2);
  W.resalte("#h3", w("montarlo") + 2.2, w("primero") + 0.2);
  // «Primero, el proyecto… copiamos la dirección»: acerca el bloque y selecciona la URL del git clone
  W.rotulo("#rot", w("primero"));
  M.camL("cam", w("primero") + 0.1, 1.4, 60, 330, 1.2);
  const ini = { x: 203, y: 76 + 187 }, fin = { x: 745, y: 76 + 189 };
  M.curIn("cur", w("encontramos"), { x: 520, y: 470 });
  M.curTo("cur", w("encontramos") + 0.05, { x: ini.x - 2, y: ini.y }, 0.9);
  const tD = Math.max(w("encontramos") + 1.05, w("copiamos") - 0.35);
  tl.to("#sel", { width: L(433), duration: 0.75, ease: "power1.inOut" }, tD);
  M.curTo("cur", tD, fin, 0.75);
  M.sonido(w("direccion") + 0.05, "atajo");                              // ⌘C
});
