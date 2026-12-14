// Escena 05 · Momento wow: claude.ai trabaja con Calendar y Gmail → pestaña Calendar → pestaña Gmail (borrador).
Motor.iniciar("escena", (M) => {
  const { tl } = M;

  // ---------- medición (todo antes de animar) ----------
  // Fotografía de un estado del chat: muestra/oculta mensajes, mide y deja el DOM como estaba.
  const DISP = { "#m-u": "flex", "#m-t1": "flex", "#m-t2": "flex", "#m-t3": "flex", "#m-a1": "block", "#m-a2": "block",
    "#m-p1": "block", "#m-p2": "block", "#m-think": "block" };
  const estado = (visibles, mapa, extra) => {
    let out = {};
    M.medir({}, { antes: (P) => {
      const prev = [];
      const fija = (el, d) => { prev.push([el, el.style.display]); el.style.display = d; };
      visibles.forEach((s) => fija(document.querySelector(s), DISP[s]));
      if (extra) extra(fija);
      for (const [k, v] of Object.entries(mapa)) {
        const [sel, ax = 0.5, ay = 0.5] = Array.isArray(v) ? v : [v];
        out[k] = P(sel, ax, ay);
      }
      prev.reverse().forEach(([el, d]) => { el.style.display = d; });
    } });
    return out;
  };
  const letras = (fija) => document.querySelectorAll("#c-tw .c").forEach((c) => fija(c, "inline"));

  const c0 = estado([], { top: ["#c-comp", 0.5, 0], send: "#c-send", greetB: ["#c-greet", 0.5, 1] });
  const c1 = estado([], { top: ["#c-comp", 0.5, 0], centro: "#c-comp" }, letras);   // composer con el prompt escrito
  const D = c1.top.y - (c0.greetB.y + 34);          // sube el composer bajo el saludo (chat nuevo centrado)
  const sendUp = { x: c0.send.x, y: c0.send.y - D };
  const compUp = { x: c1.centro.x, y: c1.centro.y - D };

  const s3 = estado(["#m-u", "#m-t1", "#m-a1", "#m-think"], { u: ["#m-u", 0.5, 0], th: ["#m-think", 0.5, 1] });
  const s4 = estado(["#m-u", "#m-t1", "#m-a1", "#m-p1"], { p: "#m-p1", allow: "#m-p1-allow", u: ["#m-u", 0.5, 0], bot: ["#m-p1", 0.5, 1] });
  const s6 = estado(["#m-u", "#m-t1", "#m-a1", "#m-t2", "#m-p2"], { p: "#m-p2", allow: "#m-p2-allow", u: ["#m-u", 0.5, 0], bot: ["#m-p2", 0.5, 1] });
  const s8 = estado(["#m-u", "#m-t1", "#m-a1", "#m-t2", "#m-t3", "#m-a2"], { a2: "#m-a2", t1: ["#m-t1", 0.5, 0], fin: ["#m-a2", 0.5, 1], comp: ["#c-comp", 0.5, 0] });

  const pt = M.medir({
    tabCal: "#t1-gcal", tabGm: "#t2-gmail",
    ev: "#ev", hrs: ["#cal .gc-hrs", 0, 0.5], dhs: ["#cal .gc-dhs", 0.5, 0],
    row: ["#d1", 0, 0.5], tabs: ["#a-cal .sf-tabs", 0.5, 1], titulo: ["#c .cw-title", 0.5, 1], rowTxt: ["#d1 .gm-txt", 0.3, 0.5], cw: "#gm-cw", cwTL: ["#gm-cw", 0, 0], cwBR: ["#gm-cw", 1, 1],
  });

  // ---------- 1 · claude.ai: escribir el prompt (0 – 6.3) ----------
  tl.set("#c-comp", { y: -D }, 0);
  tl.set("#c-tit", { opacity: 0 }, 0);
  M.cam("cam", 0.2, 1.45, compUp, 0.9);
  M.off("#c-ph", 0.7);
  const tf = M.type("#c-tw", 0.7, 0.026);            // ≈ 5 s de tecleo
  M.curIn("cur", tf - 0.5, { x: sendUp.x + 230, y: sendUp.y + 150 });
  M.curTo("cur", tf - 0.4, sendUp, 0.7);
  M.mano("cur", tf + 0.3);
  const ts = tf + 0.5;                               // clic en enviar
  M.clic("cur", ts);
  M.enter(ts);

  // ---------- 2 · Claude trabaja (ts – 14.6) ----------
  M.off(["#c-tw", "#c-car"], ts + 0.05);
  M.on("#c-ph2", ts + 0.05);
  tl.to("#c-comp", { y: 0, duration: 0.5, ease: "power2.inOut" }, ts + 0.05);
  M.fout("#c-greet", ts + 0.05, 0.2);
  M.fin("#c-tit", ts + 0.3, 0.3);
  M.on("#m-u", ts + 0.1, "flex");
  M.fin("#m-u", ts + 0.1, 0.25);
  M.mano("cur", ts + 0.2, false);
  M.on("#m-think", ts + 0.4);
  tl.to("#m-think svg", { rotation: 1440, duration: 14, ease: "none" }, ts + 0.4);
  // la cámara sigue la conversación
  const zMsgs = { x: s4.p.x, y: (s3.u.y + s3.th.y) / 2 + 40 };
  M.cam("cam", ts + 0.15, 1.4, zMsgs, 0.9);
  M.curTo("cur", ts + 0.4, { x: s4.allow.x + 120, y: s4.allow.y + 90 }, 1.0);

  const t1 = ts + 0.9;
  M.on("#m-t1", t1, "flex"); M.pop("#m-t1", t1, 0.3);
  M.respuesta("#m-a1", t1 + 0.7);
  M.fin("#m-a1", t1 + 0.7, 0.3);

  // aprobación 1: create_event
  const tp1 = t1 + 1.4;
  M.off("#m-think", tp1);
  M.on("#m-p1", tp1); M.pop("#m-p1", tp1, 0.3);
  M.cam("cam", tp1 - 0.1, 1.5, { x: s4.p.x, y: (s4.u.y + s4.bot.y) / 2 }, 0.8);
  M.curTo("cur", tp1 + 0.4, s4.allow, 0.6);
  M.mano("cur", tp1 + 1.0);
  const ta1 = tp1 + 1.3;
  M.clic("cur", ta1);
  M.clase("#m-p1-allow", ta1 + 0.03, "cw-b1 on");
  M.off("#m-p1", ta1 + 0.15);
  M.on("#m-t2", ta1 + 0.15, "flex"); M.pop("#m-t2", ta1 + 0.15, 0.3);
  M.on("#m-think", ta1 + 0.25);
  M.mano("cur", ta1 + 0.2, false);

  // aprobación 2: create_draft
  const tp2 = ta1 + 0.85;
  M.off("#m-think", tp2);
  M.on("#m-p2", tp2); M.pop("#m-p2", tp2, 0.3);
  M.cam("cam", tp2 - 0.1, 1.5, { x: s6.p.x, y: (s6.u.y + s6.bot.y) / 2 + 20 }, 0.7);
  M.curTo("cur", tp2 + 0.25, s6.allow, 0.6);
  M.mano("cur", tp2 + 0.85);
  const ta2 = tp2 + 1.1;
  M.clic("cur", ta2);
  M.clase("#m-p2-allow", ta2 + 0.03, "cw-b1 on");
  M.off("#m-p2", ta2 + 0.15);
  M.on("#m-t3", ta2 + 0.15, "flex"); M.pop("#m-t3", ta2 + 0.15, 0.3);
  M.on("#m-think", ta2 + 0.25);
  M.mano("cur", ta2 + 0.2, false);
  M.fout("#cur", ta2 + 0.5, 0.25);

  // respuesta final
  const tr = ta2 + 0.9;
  M.off("#m-think", tr);
  M.respuesta("#m-a2", tr);
  M.fin("#m-a2", tr, 0.35);
  M.exito(tr + 0.1);
  // encuadre final: del título del chat (excluido) al composer (excluido), sin cortar ninguna línea
  const sFin = Math.min(1.6, Math.max(1.25, 864 / (s8.comp.y - 8 - pt.titulo.y)));
  M.cam("cam", tr - 0.1, sFin, { x: s8.a2.x, y: pt.titulo.y + 2 + 864 / (2 * sFin) }, 0.9);

  // ---------- 3 · pestaña Google Calendar (≈14.6 – 19) ----------
  const tc = 14.6;
  M.camReset("cam", tc, 0.7);
  M.curIn("cur", tc + 0.1, { x: pt.tabCal.x + 140, y: pt.tabCal.y + 260 });
  M.curTo("cur", tc + 0.2, pt.tabCal, 0.7);
  const tcc = tc + 1.1;
  M.clic("cur", tcc);
  tl.set("#a-chat", { opacity: 0 }, tcc + 0.05);
  tl.set("#a-cal", { opacity: 1 }, tcc + 0.05);
  M.sonido(tcc + 0.05, "cambiar_app", { db: -6 });
  M.fout("#cur", tcc + 0.35, 0.2);
  const zEv = { x: pt.hrs.x + 470, y: pt.tabs.y + 270 };   // encuadre justo bajo las pestañas: horas, días y eventos   // horas a la izquierda, cabecera de días arriba
  M.cam("cam", tcc + 0.25, 1.6, zEv, 0.9);
  const te = tcc + 0.75;
  M.pop("#ev", te, 0.4);
  tl.fromTo("#ev", { boxShadow: "0 0 0 0px rgba(217,101,59,.55)" }, { boxShadow: "0 0 0 14px rgba(217,101,59,0)", duration: 0.9, repeat: 1, ease: "power1.out" }, te + 0.3);

  // ---------- 4 · pestaña Gmail · Drafts (≈19 – 26) ----------
  const tg = 19.2;
  M.camReset("cam", tg, 0.7);
  M.curIn("cur", tg + 0.1, { x: pt.tabGm.x - 160, y: pt.tabGm.y + 260 });
  M.curTo("cur", tg + 0.2, pt.tabGm, 0.7);
  const tgc = tg + 1.1;
  M.clic("cur", tgc);
  tl.set("#a-cal", { opacity: 0 }, tgc + 0.05);
  tl.set("#a-gm", { opacity: 1 }, tgc + 0.05);
  M.sonido(tgc + 0.05, "cambiar_app", { db: -6 });
  const zRow = { x: pt.row.x + 470, y: pt.tabs.y + 270 };
  M.cam("cam", tgc + 0.25, 1.6, zRow, 0.8);
  const tdr = tgc + 0.6;
  M.fin("#d1", tdr, 0.35);
  M.sonido(tdr + 0.03, "pop");
  M.curTo("cur", tgc + 0.4, pt.rowTxt, 0.8);
  const tdc = tgc + 1.6;
  M.clic("cur", tdc);
  M.seleccionar("#d1", tdc + 0.05, "gm-row sel");
  M.dialogo("#gm-cw", tdc + 0.2, 0.3);
  // La ventana del borrador va anclada abajo a la derecha (como en Gmail) y la cámara no sale de la pantalla:
  // el zoom más cerrado que la muestra entera (con 20 px de aire arriba) es el que mejor la centra.
  const sCw = Math.min(1.75, 864 / (pt.cwBR.y - pt.cwTL.y + 20));
  M.cam("cam", tdc + 0.25, sCw, pt.cw, 0.9);
  M.fout("#cur", tdc + 0.4, 0.25);
});
