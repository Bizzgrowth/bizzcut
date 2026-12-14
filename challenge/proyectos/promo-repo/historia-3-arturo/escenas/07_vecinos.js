Escena((M) => {
  // ---------- primer plano: el celular en su mano (mano y celular, una sola pieza) ----------
  M.tl.fromTo("#vc", { scale: 1.0, y: 20 }, { scale: 1.05, y: 0, transformOrigin: "540px 860px", duration: B.c1, ease: "sine.inOut" }, 0);
  H_.respira(M, "tm7-a", DUR, 1.2); H_.parpadeos(M, "tm7-a", 0.6, B.c1);
  H_.habla(M, "tm7-a", 0.3, B.c1 - 0.2, "sonrisa");
  M.tl.fromTo("#tm7 .tm-bar i", { width: "34%" }, { width: "58%", duration: B.c1, ease: "none" }, 0);
  M.tl.fromTo("#tm7 .tm-v", { backgroundColor: "#ffffff" }, { backgroundColor: "#c8f0d2", duration: 0.4, ease: "power2.out", immediateRender: true }, B.ve);
  // ---------- la panadería: lo mira entre pan y pan ----------
  H_.corte(M, "#v-cerca", "#v-pan", B.c1);
  H_.setCam(M, "pn7", { s: 1.04, y: 20 });
  H_.cam(M, "pn7", B.c1, B.c2 - B.c1, { s: 1.0 }, "sine.inOut");
  H_.respira(M, "pp7", DUR); H_.parpadeos(M, "pp7", B.c1 + 0.3, B.c2);
  H_.vapor(M, "#pn7-vap", DUR);
  M.tl.set("#pp7-ojos", { x: 6, y: 8 }, 0);
  H_.cabeza(M, "pp7", B.c1, { r: 5, y: 6 }, 0.01);
  H_.boca(M, "pp7", "feliz", B.pan1);
  H_.asiente(M, "pp7", B.pan1, 2, 6);
  // ---------- la ferretería: también ----------
  H_.corte(M, "#v-pan", "#v-fer", B.c2);
  H_.setCam(M, "fe7", { s: 1.0 });
  H_.cam(M, "fe7", B.c2, DUR - B.c2, { s: 1.04, y: 24 }, "sine.inOut");
  H_.respira(M, "ff7", DUR); H_.parpadeos(M, "ff7", B.c2 + 0.3, DUR);
  M.tl.set("#ff7-ojos", { x: 6, y: 8 }, 0);
  H_.cabeza(M, "ff7", B.c2, { r: 4, y: 5 }, 0.01);
  H_.cejas(M, "ff7", B.tambien - 0.1, { y: -7 });
  M.tl.to("#ff7-ojos", { x: 0, y: 0, duration: 0.2 }, B.tambien - 0.1);   // levanta la vista: «¡qué bueno!»
  H_.cabeza(M, "ff7", B.tambien - 0.1, { r: 0, y: 0 }, 0.3);
  H_.boca(M, "ff7", "risa", B.tambien);
  H_.asiente(M, "ff7", B.tambien + 0.1, 2, 7);
});
