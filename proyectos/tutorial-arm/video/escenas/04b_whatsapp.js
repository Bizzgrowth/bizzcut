Motor.iniciar("escena", (M) => {
  const { tl } = M;
  rot(tl, "#r4", 0, 3.6);
  M.ocultar(["#con", "#qr", "#ok"], 0);
  // 1 · del dashboard a Conectores (se escribe la dirección)
  M.curIn("cur", 0.1, { x: 900, y: 470 });
  M.curTo("cur", 0.35, { x: 760, y: 50 }, 0.55);
  M.clic("cur", 0.95);
  const nv = M.navegar("sf", 1.0, "localhost:5280/conectores", { dominio: "localhost" });
  tl.set("#con", { opacity: 1 }, nv.cambio); tl.set("#dash", { opacity: 0 }, nv.cambio);
  // 2 · scroll hasta la línea de WhatsApp; Evolution API y el código QR
  M.curTo("cur", nv.cambio + 0.1, { x: 1000, y: 470 }, 0.6);
  pista(tl, "#con-c", "y", 0, [[nv.cargada + 0.1, 1.5, -296, "sine.inOut"]]);
  // la navegación de la izquierda es fija (sticky): sube con la página 122 pt y se queda
  tl.set("#nav", { y: 122 }, 0);
  tl.to("#nav", { y: -174, duration: 1.5, ease: "sine.inOut", modifiers: { y: (v) => Math.max(0, parseFloat(v)) + "px" } }, nv.cargada + 0.1);
  marcar(tl, "#h-evo", Math.max(nv.cargada + 1.7, w("vincula") - 0.3), w("igual") - 0.1);
  marcar(tl, "#h-cq", w("igual"), w("panel") - 0.2);
  // 3 · Conectar → aparece el QR real, grande
  M.curTo("cur", w("panel") - 0.1, { x: 812, y: 461 + 76 }, 0.8);
  M.clic("cur", w("conectores") + 0.1);
  M.dialogo("#qr", w("aparece") - 0.15, 0.3);
  M.curTo("cur", w("aparece") + 0.4, { x: 1200, y: 760 }, 0.7);
  // 4 · el celular entra en primer plano: WhatsApp → Ajustes → Dispositivos vinculados → Vincular → escanear
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.7, ease: "power3.out", immediateRender: false }, w("celular") - 0.45);
  tl.set("#ph", { y: 1100 }, 0);
  const tap = (t, x, y) => {
    tl.set("#ph-tap", { left: x, top: y }, t);
    tl.fromTo("#ph-tap", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.12, immediateRender: false }, t);
    tl.to("#ph-tap", { opacity: 0, scale: 1.25, duration: 0.3 }, t + 0.18);
    M.sonido(t, "clic", { db: -10 });
  };
  const tW = w("abrimos") - 0.05;
  tl.set("#aj", { display: "block" }, tW);
  tl.fromTo("#aj", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, tW);
  tap(w("dispositivos") - 0.1, 150, 413);
  tl.set("#aj-r-dis", { backgroundColor: "#e5e5ea" }, w("dispositivos") - 0.1);
  const tD = w("dispositivos") + 0.25;
  tl.set("#dv", { display: "block" }, tD);
  tl.fromTo("#dv", { x: 380 }, { x: 0, duration: 0.35, ease: "power2.out", immediateRender: false }, tD);
  tl.to("#aj", { x: -120, duration: 0.35, ease: "power2.out" }, tD);
  tap(w("vinculados") + 0.15, 189, 375);
  const tC = w("vinculados") + 0.35;
  tl.set("#cm", { display: "block" }, tC);
  tl.fromTo("#cm", { y: 860 }, { y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }, tC);
  tl.set("#ph-sb", { opacity: 0 }, tC + 0.2); tl.set("#ph-sbw", { display: "flex" }, tC + 0.2);
  tl.fromTo("#cm-qr", { scale: 0.82, x: 18, y: 26 }, { scale: 1, x: 0, y: 0, duration: 0.8, ease: "power2.out", immediateRender: false }, tC + 0.15);
  tl.fromTo("#cm-ln", { y: 0 }, { y: 238, duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }, tC + 0.25);
  const tOk = w("escaneamos") + 0.4;
  tl.set("#cm-ln", { opacity: 0 }, tOk);
  tl.to("#cm-vf i", { borderColor: "#21c063", duration: 0.15 }, tOk);
  tl.set("#cm-ok", { display: "grid" }, tOk);
  tl.fromTo("#cm-ok", { scale: 0.3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, tOk);
  M.exito(tOk);
  // 5 · listo: el panel muestra la línea conectada; el celular, el dispositivo vinculado
  const tL = w("Listo") + 0.1;
  tl.to("#qr", { opacity: 0, duration: 0.2 }, tL);
  tl.set("#ok", { opacity: 1 }, tL);
  tl.to("#cm", { y: 860, duration: 0.35, ease: "power2.in" }, tL);
  tl.set("#ph-sb", { opacity: 1 }, tL + 0.2); tl.set("#ph-sbw", { display: "none" }, tL + 0.2);
  tl.set("#dv-vacio", { display: "none" }, tL + 0.3); tl.set("#dv-dev", { display: "flex" }, tL + 0.3);
  tl.fromTo("#dv-dev", { backgroundColor: "#dcf5e1" }, { backgroundColor: "#ffffff", duration: 1.2, immediateRender: false }, tL + 0.3);
  marcar(tl, "#h-ok", w("número", 2) - 0.1, DUR - 0.1);
});
