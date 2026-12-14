Motor.iniciar("escena", (M) => {
  // Ahora(147) la pregunta de verdad: ¿y(152) si mi estudio(155) no es de abogados?(159) Este(160) mismo sistema le
  // sirve, por ejemplo, a un estudio(169) contable(170). Supongamos(171) que se llama Restrepo(175) Contadores(176)
  const { tl } = M;
  const pg = AY(M).pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  // la marca del estudio de ejemplo, arriba del menú
  M.cam("cam", t(152) - 0.3, 1.5, P(170, 60), 0.9);
  // Finder: la carpeta del estudio contable
  const tF = t(160) - 0.1;
  M.camReset("cam", tF - 0.05, 0.01);
  M.cambiarApp(tF, { app: "#a-sf", menubar: "#mb-s" }, { app: "#a-fd", menubar: "#mb-f" }, 0.3);
  ["#f-logo", "#f-col", "#f-serv", "#f-eq"].forEach((s, k) => tl.fromTo(s, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3 }, tF + 0.25 + k * 0.12));
  const m = M.medir({ lg: ["#f-logo", 0.5, 0.4], md: ["#f-serv", 0.0, 0.5] }, { mostrar: [] });
  M.cam("cam", tF + 0.35, 1.6, { x: m.md.x, y: m.md.y + 40 }, 1.0);
  M.curIn("cur", t(166), { x: m.lg.x + 220, y: m.lg.y + 200 });
  M.curTo("cur", t(166) + 0.05, m.lg, 0.8);
  const tSel = t(171);
  M.clic("cur", tSel);
  M.clase("#f-logo", tSel + 0.05, "fd-item sel");
  // Vista rápida (barra espaciadora) del logo
  M.sonido(t(174), "atajo");
  M.camReset("cam", t(174), 0.4);
  tl.fromTo("#ql", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t(174) + 0.05);
  M.fout("#cur", t(174), 0.2);
});
