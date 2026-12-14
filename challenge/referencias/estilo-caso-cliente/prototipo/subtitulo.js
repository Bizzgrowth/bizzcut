// Subtítulo "caso cliente violeta": 3 niveles (relleno sans, clave serif violeta, remate), palabras no dichas tenues,
// color por persona, e insignia de vidrio opcional. Tokens en ../tokens.json.
// Uso: Subtitulo.crear(contenedor, { y: 0.73, x: 0.5, lineas: [...], insignia: "🦷", invitado: false })
//   lineas: [{ texto: "Acompañarme a", nivel: "relleno" }, { texto: "automatizar", nivel: "clave" }, { texto: "del país", nivel: "remate" }]
//   cada palabra puede venir como "palabra|0.35" para marcar opacidad de no dicha.
(function () {
  const T = {
    relleno: { fam: "Inter", w: 700, px: 52 },
    clave: { fam: "Tinos", w: 700, px: 96 },
    remate: { fam: "Inter", w: 700, px: 40 },
  };
  const css = `
  .sub-cc { position:absolute; transform:translate(-50%,-50%); text-align:center; line-height:1; pointer-events:none; white-space:nowrap; }
  .sub-cc .l { display:block; }
  .sub-cc .relleno { font:700 58px Inter, "SF Pro Display", sans-serif; color:#F7EEFF; letter-spacing:-0.6px;
    text-shadow:0 2px 6px rgba(40,0,60,.5), 0 0 16px rgba(240,220,255,.35); position:relative; z-index:2; }
  .sub-cc .clave { font:700 100px Tinos, "Times New Roman", serif; letter-spacing:0.5px; margin-top:-0.40em; position:relative; z-index:1;
    background:linear-gradient(180deg,#E57BFF 0%,#C548F0 50%,#9A2AD6 100%); -webkit-background-clip:text; background-clip:text; color:transparent;
    filter:drop-shadow(0 3px 1.5px rgba(60,0,90,.65)) drop-shadow(0 0 14px rgba(176,64,232,.55)); }
  .sub-cc .remate { font:700 44px Inter, sans-serif; color:rgba(247,238,255,.9); margin-top:-0.18em; position:relative; z-index:2;
    text-shadow:0 2px 6px rgba(40,0,60,.45); }
  .sub-cc.invitado .relleno.primera { color:#AAE330; text-shadow:0 2px 6px rgba(20,40,0,.45), 0 0 14px rgba(170,227,48,.35); }
  .sub-cc .tenue { opacity:.35; }
  .ins-cc { position:absolute; transform:translate(-50%,-50%); width:168px; height:168px; border-radius:30px;
    background:linear-gradient(165deg, rgba(178,128,232,.62), rgba(130,80,205,.58)); border:3px solid #D9B6FF;
    box-shadow:0 0 26px rgba(200,120,255,.55), inset 0 2px 0 rgba(255,255,255,.45), inset 0 -14px 26px rgba(80,20,150,.35);
    display:flex; align-items:center; justify-content:center; backdrop-filter:blur(8px); }
  .ins-cc svg { width:62%; height:62%; filter:drop-shadow(0 5px 3px rgba(40,0,70,.55)); }
  .sub-cc.zigzag { text-align:left; }
  .sub-cc.zigzag .relleno.primera { display:block; margin-left:-0.25em; }
  .sub-cc.zigzag .clave { margin-top:-0.46em; }
  .sub-cc.zigzag .remate { display:block; text-align:right; margin-right:-0.6em; margin-top:-0.42em; }
  .ins-cc .burbuja { position:absolute; top:-12px; right:-14px; background:#E0242E; color:#fff; font:800 22px Inter,sans-serif;
    border-radius:14px; padding:2px 8px; border:2px solid #fff; }
  `;
  const ICONOS = {
    diente: '<svg viewBox="0 0 64 64"><path fill="#fff" d="M18 6c-8 0-13 7-12 16 1 8 5 13 7 22 2 9 3 15 8 15 4 0 5-6 6-12 1-4 2-6 5-6s4 2 5 6c1 6 2 12 6 12 5 0 6-6 8-15 2-9 6-14 7-22 1-9-4-16-12-16-6 0-9 3-14 3S24 6 18 6z"/></svg>',
  };
  function estilo() {
    if (document.getElementById("sub-cc-css")) return;
    const s = document.createElement("style"); s.id = "sub-cc-css"; s.textContent = css; document.head.appendChild(s);
  }
  function palabras(texto) {
    return texto.split(" ").map((p) => {
      const [w, o] = p.split("|");
      return `<span class="${o ? "tenue" : ""}">${w}</span>`;
    }).join(" ");
  }
  function crear(cont, o) {
    estilo();
    const W = cont.clientWidth, H = cont.clientHeight;
    const el = document.createElement("div");
    el.className = "sub-cc" + (o.invitado ? " invitado" : "");
    el.style.left = (o.x ?? 0.5) * W + "px"; el.style.top = (o.y ?? 0.73) * H + "px";
    if (o.alinear === "zigzag") el.classList.add("zigzag");
    let primera = true;
    el.innerHTML = o.lineas.map((l) => {
      const c = `l ${l.nivel}${l.nivel === "relleno" && primera ? " primera" : ""}`;
      if (l.nivel === "relleno") primera = false;
      return `<span class="${c}">${palabras(l.texto)}</span>`;
    }).join("");
    cont.appendChild(el);
    // la clave se ajusta al ancho: palabras largas ~52 % del cuadro, cortas más altas (tope 210 px)
    el.querySelectorAll(".clave").forEach((c) => {
      c.style.fontSize = "100px";
      const w = c.getBoundingClientRect().width;
      const px = Math.max(92, Math.min(210, (100 * (o.ancho ?? 0.52) * W) / w));
      c.style.fontSize = px + "px";
    });
    if (o.insignia) {
      const r = el.getBoundingClientRect(), cr = cont.getBoundingClientRect();
      const b = document.createElement("div"); b.className = "ins-cc";
      b.style.left = (o.x ?? 0.5) * W + "px"; b.style.top = (el.getBoundingClientRect().bottom - cr.top + 110) + "px";
      b.innerHTML = (ICONOS[o.insignia] || o.insignia) + (o.burbuja ? `<span class="burbuja">${o.burbuja}</span>` : "");
      cont.appendChild(b);
    }
    return el;
  }
  window.Subtitulo = { crear };
})();
