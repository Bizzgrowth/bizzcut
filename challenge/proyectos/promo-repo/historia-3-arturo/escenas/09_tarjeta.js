Escena((M) => {
  M.tl.fromTo("#tj-cel", { opacity: 0, y: 80, rotation: -12 }, { opacity: 1, y: 0, rotation: -6, duration: 0.7, ease: "power3.out" }, 0.05);
  M.tl.to("#tj-cel", { y: -14, duration: 2.6, ease: "sine.inOut", yoyo: true, repeat: 2 }, 0.75);
  H_.respira(M, "tm9-a", DUR); H_.parpadeos(M, "tm9-a", 0.8, DUR);
  M.tl.fromTo("#tm9 .tm-bar i", { width: "60%" }, { width: "100%", duration: DUR, ease: "none" }, 0);
  M.tl.fromTo("#tj-l1", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, B.sabes - 0.08);
  M.tl.fromTo("#tj-l2", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, B.pero - 0.08);
  M.tl.fromTo("#tj-l3", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, B.grabar - 0.08);
  M.tl.fromTo("#tj-btn", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, B.escribenos - 0.1);
  M.tl.fromTo("#tj-btn", { scale: 1 }, { scale: 1.06, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, B.dm + 0.4);
});
