// 13 · Reto (19 s; sincronizada con el corte de Dayanne a partir de 7:35.0)
//  0.2  "el reto del día número cinco"                            RETO DEL DÍA 5
//  2.0  "un proyecto que normalmente haces paso a paso"           1
//  4.9  "divídelo en tareas independientes"                       2
//  6.7  "crea un equipo de agentes, cada uno con su responsabilidad" 3
// 11.0  "después utiliza un revisor para validar esos resultados" 4
// 15.3  "y comparte cuántos agentes lograste trabajar al mismo tiempo"  #Día5
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const C = ["#d9653b", "#e2a535", "#3f8f6b", "#5b7fc7"];

  M.pop("#t-k", 0.2, 0.4);
  M.sonido(0.25, "pop", { db: -5 });
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#t-ph${k}`, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, 0.5 + k * 0.12));
  tl.set("#t-cl", { opacity: 1 }, 0.6);
  M.aterriza("#t-cl", "#tk", 0.6, -760);

  [2.0, 4.9, 6.7, 11.0].forEach((t, k) => {
    tl.to(`#t-ph${k}`, { opacity: 0, duration: 0.25 }, t);
    tl.fromTo(`#t-f${k}`, { opacity: 0, x: -34 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, t);
    tl.to(`#t-f${k}`, { borderColor: C[k], duration: 0.25 }, t + 0.1);
    if (k > 0) tl.to(`#t-f${k - 1}`, { borderColor: "#e4ded2", duration: 0.3 }, t);
    tl.to(`#t-ok${k}`, { backgroundColor: "#3f8f6b", duration: 0.2 }, t + 0.9);
    tl.to(`#t-ok${k}`, { scale: 1.2, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t + 0.9);
    M.sonido(t + 0.03, "pop", { db: -4, tono: k });
    M.sonido(t + 0.92, "aceptar", { db: -9 });
    M.salta("#t-cl", t + 0.2, -26);
  });
  tl.to("#t-f3", { borderColor: "#e4ded2", duration: 0.3 }, 15.0);
  M.blink("tk", 9.0);

  tl.fromTo("#t-cmp", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.55, ease: "back.out(1.6)" }, 15.3);
  M.sonido(15.35, "pop", { db: -2 });
  M.salta("#t-cl", 15.6, -60);
  M.exito(15.6);
  M.blink("tk", 17.4);
});
