Motor.iniciar("escena", (M) => {
  // Lo(0) que vas a ver sirve para cualquier estudio que vive respondiendo la misma pregunta(14) «¿cómo(15) va mi caso?»(18)
  // Vamos(19) a instalar(21) Bizzgrowth Abogados(23) y a adaptarlo(26) a otro tipo de estudio(31) todo con Claude Code(35)
  // Entramos(36) a nuestro GitHub(39) y copiamos(41) la dirección(43) del repositorio(45)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const L = (v) => v * 1.25;
  const MAX = L(5917) - 788;
  M.ocultar("#cur", 0);
  const nv = M.navegar("sf", 0.35, "github.com/Bizzgrowth/bizzgrowth-abogados#readme", { dominio: "github.com/Bizzgrowth/bizzgrowth-abogados", velocidad: 0.03, carga: 0.6 });
  const ad = document.querySelector("#sf-addr"), ph = document.createElement("span");
  ph.id = "sf-ph"; ph.innerHTML = '<svg width="13" height="13" viewBox="0 0 16 16" fill="none" stroke="#8a8a8e" stroke-width="1.8"><circle cx="6.5" cy="6.5" r="5"/><path d="M10.4 10.4l4.2 4.2"/></svg> Buscar o introducir nombre del sitio web';
  ad.appendChild(ph);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-ph", { opacity: 0 }, 0.35);
  tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  // el enlace #readme deja la página en el README (nunca en la raíz del repo)
  tl.set("#c1-s", { y: -L(1300) }, 0);
  tl.set("#c1", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  // acercamiento suave a la portada del README
  M.camL("cam", nv.cambio + 0.6, 1.22, 70, 330, 1.6);
  W.resalte("#h1", nv.cambio + 0.9, t(12));
  W.resalte("#h2", t(14), t(19) + 0.2);                   // «¿cómo va mi caso?»
  // «Vamos a instalar…»: Instalación rápida
  W.scroll("#c1-s", t(18) + 0.1, Math.min(MAX, L(4290)), 1.1);
  W.resalte("#h3", t(21) + 0.15, t(25) + 0.1);
  // «…y a adaptarlo a otro tipo de estudio»
  W.scroll("#c1-s", t(25) + 0.15, Math.min(MAX, L(4560)), 1.0);
  W.resalte("#h4", t(26), t(35) + 0.2);
  // «Entramos a nuestro GitHub y copiamos la dirección»: de vuelta al bloque de «Instalación rápida», se selecciona la
  // línea «git clone …» y Cmd+C (capturas reales: ratón encima → botón de copiar; línea seleccionada)
  const Y = L(4185);
  W.scroll("#c1-s", tf(35) + 0.05, Y, 0.7);
  M.camReset("cam", tf(35) + 0.05, 0.7);
  const x0 = L(81) - 1, x1 = L(81 + 513.9) + 1, yl = L(268.5 + 7.5);
  M.curIn("cur", t(36) - 0.2, P(1250, 600));
  M.curTo("cur", t(36) - 0.15, P(x0 - 2, yl), 0.75);
  A.capa("#c2", t(36) + 0.45, "#c1");                     // el ratón entra al bloque: aparece el botón de copiar
  M.cam("cam", t(39), 1.45, P((x0 + x1) / 2 + 120, yl + 30), 0.6);
  // «copiamos»: arrastre sobre la línea
  const tD = t(41) - 0.03, dD = 0.4;
  tl.set("#c3", { opacity: 1, display: "block", clipPath: `inset(0px ${1536 - x0}px 0px 0px)` }, tD);
  tl.to("#c3", { clipPath: `inset(0px ${1536 - x1}px 0px 0px)`, duration: dD, ease: "none" }, tD);
  M.curTo("cur", tD, P(x1, yl), dD);
  M.sonido(tD, "clic");
  // «la dirección»: Cmd+C
  M.sonido(t(43), "atajo");
});
