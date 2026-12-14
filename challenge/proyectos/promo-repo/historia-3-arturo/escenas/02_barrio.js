Escena((M) => {
  // ---------- libro diario de 1987 (plano cenital): todo el plano se acerca junto ----------
  M.tl.fromTo("#lb", { scale: 1.0 }, { scale: 1.05, transformOrigin: "540px 840px", duration: B.c1, ease: "sine.inOut" }, 0);
  // los asientos se escriben uno tras otro (como lo hizo toda la vida) y el saldo cuadra
  for (let k = 0; k < 6; k++) M.tl.fromTo(`#ld-r${k}`, { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.16, ease: "power1.out", immediateRender: k > 2 ? true : true }, B.contador + 0.15 + k * 0.17);
  M.tl.fromTo("#ld-suma", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }, B.vida + 0.05);
  // ---------- la panadería ----------
  H_.corte(M, "#v-libro", "#v-pan", B.c1);
  H_.setCam(M, "pn", { s: 1.0 });
  H_.cam(M, "pn", B.c1, B.c2 - B.c1, { s: 1.04, y: 20 }, "sine.inOut");
  H_.respira(M, "pp", DUR); H_.parpadeos(M, "pp", B.c1 + 0.3, B.c2);
  H_.boca(M, "pp", "feliz", B.panadera);
  H_.asiente(M, "pp", B.panadera + 0.05, 2, 6);
  H_.cejas(M, "pp", B.panadera, { y: -5 });
  // ---------- la ferretería ----------
  H_.corte(M, "#v-pan", "#v-fer", B.c2);
  H_.setCam(M, "fe", { s: 1.03, y: 10 });
  H_.cam(M, "fe", B.c2, DUR - B.c2, { s: 1.0, y: 0 }, "sine.inOut");
  H_.respira(M, "ff", DUR); H_.parpadeos(M, "ff", B.c2 + 0.4, DUR);
  H_.cabeza(M, "ff", B.c2 + 0.1, { r: 4 }, 0.5);
  H_.boca(M, "ff", "feliz", B.c2 + 0.2);
  // su inventario de hoy: cuaderno tachado… que se vuelve hoja de cálculo
  M.tl.fromTo("#inv-papel", { opacity: 0, y: 60, rotation: -6 }, { opacity: 1, y: 0, rotation: -2, duration: 0.45, ease: "back.out(1.5)" }, B.inventario - 0.08);
  H_.cejas(M, "ff", B.inventario + 0.1, { y: 3, rL: -10, rR: 10 });
  H_.boca(M, "ff", "preocupada", B.inventario + 0.1);
  M.tl.to("#inv-papel", { rotationY: 90, duration: 0.22, ease: "power2.in" }, B.hoja - 0.12);
  M.tl.set("#inv-papel", { opacity: 0 }, B.hoja + 0.1);
  M.tl.fromTo("#inv-hoja", { opacity: 1, rotationY: -90 }, { opacity: 1, rotationY: 0, duration: 0.32, ease: "back.out(1.4)", immediateRender: false }, B.hoja + 0.1);
  M.tl.set("#inv-hoja", { opacity: 0 }, 0);
  M.tl.set("#inv-hoja .ih-r", { opacity: 0 }, 0);
  M.tl.fromTo("#inv-hoja .ih-r", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.25, stagger: 0.08, ease: "power3.out", immediateRender: false }, B.hoja + 0.3);
  H_.cejas(M, "ff", B.hoja + 0.2, { y: -6 });
  H_.boca(M, "ff", "feliz", B.hoja + 0.25);
});
