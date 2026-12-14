Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const Y = 76;
  tl.set("#tt", { opacity: 0 }, w("WhatsApp") + 0.05);
  M.ocultar(["#c2", "#c3"], 0);
  // primera mitad: el panel a pantalla completa; al decir "en el celular", corte limpio a panel + celular
  tl.set("#macw", { left: 0, top: 0, width: 1920, height: 1080, borderRadius: 0 }, 0);
  tl.set("#macin", { scale: 1 }, 0);
  tl.set(["#ph", ".ph-lbl"], { opacity: 0 }, 0);
  const tSp = w("celular") - 0.25;
  tl.set("#macw", { left: 70, top: 158, width: 1267, height: 713, borderRadius: 16 }, tSp);
  tl.set("#macin", { scale: 0.66 }, tSp);
  tl.set(["#ph", ".ph-lbl"], { opacity: 1 }, tSp);
  const tap = (t, x, y) => {
    tl.set("#ph-tap", { left: x, top: y }, t);
    tl.fromTo("#ph-tap", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.12, immediateRender: false }, t);
    tl.to("#ph-tap", { opacity: 0, scale: 1.25, duration: 0.3 }, t + 0.18);
    M.sonido(t, "clic", { db: -10 });
  };
  // el panel: la tarjeta de WhatsApp (QR o API de Meta) y Evolution API
  M.cam("cam", w("Evolution") - 0.3, 1.35, { x: 790, y: 600 }, 1.0);
  M.cam("cam", w("código") - 0.2, 1.75, { x: 640, y: 640 }, 0.9);
  // entra a Conectores y le da a Conectar
  M.camReset("cam", w("panel") - 0.3, 0.7);
  M.curIn("cur", w("panel") - 0.2, { x: 700, y: 420 });
  M.curTo("cur", w("panel") - 0.05, { x: 92, y: 549 + Y }, 0.55);
  M.clic("cur", w("conectores") - 0.05);
  M.curTo("cur", w("conectores") + 0.15, { x: 648, y: 611 + Y }, 0.4);
  M.cam("cam", w("conectores") + 0.1, 1.5, { x: 640, y: 640 }, 0.45);
  M.clic("cur", w("aparece") - 0.2);
  M.dialogo("#c2", w("aparece") - 0.05);
  M.cam("cam", w("aparece") + 0.05, 1.9, { x: 568, y: 470 }, 0.6);
  M.fout("#cur", w("aparece") + 0.1, 0.3);
  // el celular: abre WhatsApp → Ajustes → Dispositivos vinculados → Vincular un dispositivo → escanea
  const tW = w("abrimos") - 0.05;
  tl.fromTo("#aj", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, tW);
  tl.set("#aj", { display: "block" }, tW);
  tap(w("dispositivos") - 0.05, 150, 413);
  tl.set("#aj-r-dis", { backgroundColor: "#e5e5ea" }, w("dispositivos") - 0.05);
  const tD = w("vinculados") - 0.2;
  tl.set("#dv", { display: "block" }, tD);
  tl.fromTo("#dv", { x: 380 }, { x: 0, duration: 0.35, ease: "power2.out", immediateRender: false }, tD);
  tl.to("#aj", { x: -120, duration: 0.35, ease: "power2.out" }, tD);
  tap(tD + 0.45, 189, 375);
  tl.to("#dv-btn", { backgroundColor: "#168a4f", duration: 0.1, yoyo: true, repeat: 1 }, tD + 0.45);
  const tC = tD + 0.6;
  tl.set("#cm", { display: "block" }, tC);
  tl.fromTo("#cm", { y: 860 }, { y: 0, duration: 0.4, ease: "power3.out", immediateRender: false }, tC);
  tl.set("#ph-sb", { opacity: 0 }, tC + 0.2); tl.set("#ph-sbw", { display: "flex" }, tC + 0.2);
  tl.fromTo("#cm-qr", { scale: 0.82, x: 18, y: 26 }, { scale: 1, x: 0, y: 0, duration: 0.8, ease: "power2.out", immediateRender: false }, tC + 0.15);
  tl.fromTo("#cm-ln", { y: 0 }, { y: 238, duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }, tC + 0.25);
  const tOk = w("escaneamos") + 0.45;
  tl.set("#cm-ln", { opacity: 0 }, tOk);
  tl.to("#cm-vf i", { borderColor: "#21c063", duration: 0.15 }, tOk);
  tl.set("#cm-ok", { display: "grid" }, tOk);
  tl.fromTo("#cm-ok", { scale: 0.3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }, tOk);
  M.exito(tOk);
  // listo: el celular vuelve con el dispositivo vinculado y el panel muestra el número conectado
  const tL = w("Listo") + 0.1;
  tl.to("#cm", { y: 860, duration: 0.35, ease: "power2.in" }, tL);
  tl.set("#ph-sb", { opacity: 1 }, tL + 0.2); tl.set("#ph-sbw", { display: "none" }, tL + 0.2);
  tl.set("#dv-vacio", { display: "none" }, tL + 0.3); tl.set("#dv-dev", { display: "flex" }, tL + 0.3);
  tl.fromTo("#dv-dev", { backgroundColor: "#dcf5e1" }, { backgroundColor: "#ffffff", duration: 1.2, immediateRender: false }, tL + 0.3);
  tl.to("#c2", { opacity: 0, duration: 0.25 }, tL);
  tl.set("#c3", { opacity: 1 }, tL);
  M.cam("cam", tL + 0.05, 1.3, { x: 700, y: 690 }, 0.7);
  M.cam("cam", w("número", 2) - 0.1, 2.0, { x: 640, y: 680 }, 0.9);
});
