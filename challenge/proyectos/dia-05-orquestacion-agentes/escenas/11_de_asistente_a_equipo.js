// 11 · De un asistente a un equipo (20 s; sincronizada con el corte de Dayanne a partir de 0:44.3)
//  0.0  "este es el día 5 de nuestro AI Challenge"          AI CHALLENGE · DÍA 5
//  2.9  "darle instrucciones a nuestra IA"                    Lo que ya sabes · Instrucciones ✓
//  5.0  "enseñarle cómo funciona nuestro negocio"             Tu negocio ✓
//  8.0  "crear archivos que recuerden nuestro contexto"       Contexto ✓
// 10.8  "hoy vamos a subir un poco más de nivel…"             la columna se atenúa; aparece un asistente
// 15.6  "vamos a construir equipos completos de agentes"     llegan tres agentes; el asistente pasa a dirigir
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const K = [0, 1, 2];
  const pt = M.medir({
    dir: ["#e-dir", 0.5, 1],
    a0: ["#e-ag0", 0.5, 0], a1: ["#e-ag1", 0.5, 0], a2: ["#e-ag2", 0.5, 0],
  });

  M.pop("#e-k", 0.25, 0.4);
  M.sonido(0.3, "pop", { db: -6 });
  M.up("#e-h", 2.6);

  // lo que ya sabes
  [2.9, 5.0, 8.0].forEach((t, k) => {
    tl.fromTo(`#e-t${k}`, { opacity: 0, x: -36 }, { opacity: 1, x: 0, duration: 0.55, ease: E }, t);
    tl.to(`#e-t${k}`, { borderColor: ["#d9653b", "#e2a535", "#3f8f6b"][k], duration: 0.25 }, t + 0.1);
    if (k > 0) tl.to(`#e-t${k - 1}`, { borderColor: "#e4ded2", duration: 0.3 }, t);
    tl.fromTo(`#e-ok${k}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, t + 0.7);
    M.sonido(t + 0.03, "pop", { db: -4, tono: k });
    M.sonido(t + 0.72, "aceptar", { db: -9 });
  });
  tl.to("#e-t2", { borderColor: "#e4ded2", duration: 0.3 }, 10.4);

  // sube de nivel: un asistente
  tl.to("#e-col", { opacity: 0.55, duration: 0.5 }, 10.8);
  M.up("#e-lab1", 11.0);
  tl.set("#e-dir", { opacity: 1 }, 11.3);
  M.aterriza("#e-dir", "#ed", 11.3, -760);
  M.blink("ed", 13.0);
  M.blink("ed", 14.6);

  // un equipo
  tl.to("#e-lab1", { opacity: 0, y: -16, duration: 0.3 }, 15.4);
  tl.fromTo("#e-lab2", { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.6)" }, 15.6);
  M.sonido(15.65, "pop", { db: -3 });
  K.forEach((k) => {
    const t = 15.9 + k * 0.15;
    tl.set(`#e-ag${k}`, { opacity: 1 }, t);
    M.aterriza(`#e-ag${k}`, `#ea${k}`, t, -720);
  });
  const lns = K.map((k) => document.querySelector(`#e-ln${k}`));
  lns.forEach((p, k) => {
    const a = pt.dir, b = pt[`a${k}`];
    const ay = a.y + 10, by = b.y - 12, my = (ay + by) / 2;
    p.setAttribute("d", `M${a.x} ${ay} C${a.x} ${my} ${b.x} ${my} ${b.x} ${by}`);
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 17.1 + k * 0.15);
  });
  tl.fromTo(lns, { strokeDashoffset: 0 }, { strokeDashoffset: -78, duration: 3, ease: "none" }, 17.1);
  M.sonido(17.1, "tic", { db: -9 });
  M.salta("#e-dir", 17.8, -40);
  K.forEach((k) => M.salta(`#e-ag${k}`, 18.0 + k * 0.1, -30));
  M.exito(17.8);
  M.blink("ea1", 19.3);
});
