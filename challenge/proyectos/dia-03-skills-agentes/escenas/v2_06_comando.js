// v2_06 · El comando para abrir Claude Code (16.2 s; tiempos = palabras de Dayanne, beats/v2_06.txt)
//  0.0  VS Code oscuro en "Facturación - Marketing"; 0.9 zoom al explorador (docs/, CLAUDE.md, Facturacion.md)
//  4.45 "abrimos la terminal" → vuelve a plano general · 5.25 "command J": se abre el panel de la terminal
//  6.0  zoom grande a la línea del prompt (texto ≈ 42 px)
//  8.2  "nuestro Claude": claude · 10.3–11.8 " --dangerously-skip-permissions" con la cámara siguiendo el texto
// 12.0  "le decimos que sí": Enter → "Accessing workspace" (Yes, I trust this folder)
// 13.35 "sí confiamos en esta carpeta": Enter → banner de Claude Code + caja "bypass permissions on"
// 13.5–16.2 plano sostenido: comando completo + Claude Code listo (calma para cortar)
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const H = 590;

  // ---------- medición (panel abierto y cada estado de la terminal) ----------
  const m = {};
  M.medir({ ex: ["#x-docs", 0, 0], fmd: ["#x-fmd", 0, 1] }, {
    antes: (P) => {
      m.exL = P(".v-side", 0, 0).x; m.exR = P(".v-side", 1, 0).x; m.exT = P(".v-side", 0, 0).y;
      m.fmdB = P("#x-fmd", 0, 1).y; m.wtT = P(".w-t", 0, 0).y;
      document.querySelectorAll("#cmd .c").forEach((c) => { c.style.display = "inline"; });
      m.lnL = P("#ln", 0, 0).x; m.lnT = P("#ln", 0, 0).y; m.lnY = P("#ln", 0, 0.5).y;
      m.cmdL = P("#c1", 0, 0.5).x; m.cmdR = P("#car", 1, 0.5).x;
      $("#tr").style.display = "block";
      m.trB = P("#tr", 0, 1).y; m.trT = P("#tr", 0, 0).y; m.yes = P("#tr-yes", 0, 0.5);
      $("#tr").style.display = "";
      $("#cc").style.display = "block";
      m.ccB = P("#in", 0, 1).y;
      $("#cc").style.display = "";
      document.querySelectorAll("#cmd .c").forEach((c) => { c.style.display = ""; });
    },
  });

  // encuadre: el punto lógico (lx, ly) cae en el punto de pantalla (sx, sy) con escala s
  const frame = (t, s, lx, sx, ly, sy, d = 0.9, ease = "power2.inOut") => {
    let x = sx - lx * SC * s, y = sy - ly * SC * s;
    x = Math.min(0, Math.max(1920 - 1920 * s, x));
    y = Math.min(0, Math.max(1080 - 1080 * s, y));
    tl.to(`#${CAM}`, { scale: s, x, y, duration: d, ease }, t);
  };
  const S_CMD = 2.4;   // 14 px × 1.25 × 2.4 = 42 px
  const SY = Math.round((m.lnY - m.wtT) * SC * S_CMD + 24);   // el título del Welcome entero arriba, sin cortes

  // ---------- estado inicial: la terminal cerrada ----------
  tl.set("#v-panel", { height: 0 }, 0);
  M.ocultar("#car", 0);

  // ---------- 0 · la carpeta recién abierta ----------
  frame(0.9, 1.55, m.exL, 40, m.exT, 70, 1.0);
  M.sonido(1.1, "zoom_suave");

  // ---------- 1 · ⌘J: se abre la terminal ----------
  M.camReset(CAM, 4.45, 0.7);
  tl.to("#v-panel", { height: H, duration: 0.32, ease: "power3.out" }, 5.25);
  M.sonido(5.25, "atajo");
  tl.set("#car", { opacity: 1 }, 5.5);

  // ---------- 2 · zoom grande al prompt ----------
  frame(6.0, S_CMD, m.lnL, 40, m.lnY, SY, 0.9);
  // cursor parpadeando mientras ella habla
  for (let t = 7.0; t < 8.1; t += 0.5) { tl.set("#car", { opacity: 0 }, t); tl.set("#car", { opacity: 1 }, t + 0.25); }

  // ---------- 3 · claude --dangerously-skip-permissions ----------
  M.type("#c1", 8.2, 0.085);
  for (let t = 9.0; t < 10.2; t += 0.5) { tl.set("#car", { opacity: 0 }, t); tl.set("#car", { opacity: 1 }, t + 0.25); }
  const n2 = document.querySelectorAll("#c2 .c").length;
  const fin2 = M.type("#c2", 10.3, 1.45 / n2);
  // la cámara acompaña al texto hasta dejar el comando entero en el centro
  frame(10.45, S_CMD, m.cmdR, 1830, m.lnY, SY, fin2 - 10.45 + 0.15, "sine.inOut");

  // ---------- 4 · Enter → confiar en la carpeta ----------
  M.enter(12.0);
  M.off("#car", 12.05);
  M.respuesta("#tr", 12.1);
  const S_TR = 1.5;
  frame(12.05, S_TR, m.lnL, 40, m.trT, 40, 0.6);
  tl.fromTo("#tr-yes", { opacity: 0.35 }, { opacity: 1, duration: 0.18, repeat: 3, yoyo: true }, 12.6);

  // ---------- 5 · Enter → Claude Code arranca en bypass permissions ----------
  M.enter(13.35);
  M.off("#tr", 13.4);
  M.respuesta("#cc", 13.45);
  frame(13.4, 2.0, m.lnL, 40, m.lnT, 130, 0.7);
  for (let t = 14.2; t < 16.2; t += 0.55) { tl.set("#in-c", { opacity: 0 }, t); tl.set("#in-c", { opacity: 1 }, t + 0.28); }
});
