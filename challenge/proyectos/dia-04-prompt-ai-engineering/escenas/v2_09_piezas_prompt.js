// v2_09 · Las piezas del prompt. Tiempos desde 0, sincronizados con beats/linea.json (palabra a palabra):
// "rol" 3.47 · "contexto" 5.21 · "negocio" 6.43 · "tarea" 8.03 · "formato" 11.16 · "página profesional" 11.96 · "límites" 14.14.
// Todo lo que mira la cámara o lleva una etiqueta sale de la medición (nada a ojo).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const SC = 1.25, DUR = 17.7;
  const LH0 = 22, LH1 = 50;                 // interlineado del prompt: el de v2_08 → abierto para las etiquetas
  const PAD0 = "4px 0px 4px 0px", PAD1 = "18px 0px 12px 0px";
  const LB_H = 18, LB_GAP = 4;              // alto de la pastilla y aire hasta el texto de su pieza
  const PIEZAS = ["rol", "ctx", "tar", "fmt", "lim"];   // las que llevan etiqueta

  // ---------- medición ----------
  const scr = () => $(".screen").getBoundingClientRect();
  const rects = (sel) => { const S = scr(); return [...(typeof sel === "string" ? $(sel) : sel).getClientRects()].map((r) => ({
    l: (r.left - S.left) / SC, r: (r.right - S.left) / SC, t: (r.top - S.top) / SC, b: (r.bottom - S.top) / SC })); };
  const abrir = (si) => { $("#in-txt").style.lineHeight = (si ? LH1 : LH0) + "px"; $("#inb").style.padding = si ? PAD1 : PAD0; };
  // el espacio donde un renglón se parte queda fuera del subrayado: cada pieza se divide en ese punto
  // (los renglones se parten igual que en v2_08; el texto no cambia, solo en qué <span> cae ese espacio)
  const partir = () => {
    document.querySelectorAll("#in-txt > .e09-pz").forEach((sp) => {
      const tn = sp.firstChild, txt = tn.textContent, rg = document.createRange();
      const arriba = (i) => { rg.setStart(tn, i); rg.setEnd(tn, i + 1); return Math.round(rg.getBoundingClientRect().top); };
      const cortes = [];
      for (let i = 1; i < txt.length - 1; i++) if (txt[i] === " " && arriba(i - 1) !== arriba(i + 1)) cortes.push(i);
      if (!cortes.length) return;
      let ini = 0, ref = sp;
      const trozos = [];
      cortes.concat([txt.length]).forEach((c, j) => { trozos.push(txt.slice(ini, c)); if (j < cortes.length) trozos.push(" "); ini = c + 1; });
      sp.textContent = trozos[0];
      trozos.slice(1).forEach((tx, j) => {
        const n = j % 2 === 0 ? Object.assign(document.createElement("span"), { className: "e09-sp" }) : sp.cloneNode(false);
        if (j % 2) n.removeAttribute("id");
        n.textContent = tx;
        ref.after(n); ref = n;
      });
    });
  };
  const m = {};
  M.medir({}, {
    antes: (P) => {
      partir();
      m.boxL = P("#in", 0, 0.5).x; m.boxR = P("#in", 1, 0.5).x;
      m.cortes = [...document.querySelectorAll("#ed .cl")].map((el) => P("#" + el.id, 0, 0).y);
      m.panelTop = P("#v-panel", 0.5, 0).y;
      // compacto (fotograma 0, igual que v2_08)
      abrir(false);
      m.l1C = rects("#pz-rol")[0].t;
      m.renglones = new Set([...document.querySelectorAll("#in-txt > .e09-pz, #oro")].flatMap((s) => rects(s).map((r) => Math.round(r.t)))).size;
      // abierto: dónde cae cada pieza y el fondo de la caja
      abrir(true);
      m.l1A = rects("#pz-rol")[0].t;
      m.inB = P("#in", 0.5, 1).y;
      m.oro = rects("#oro");
      const F = $("#flow"), FR = F.getBoundingClientRect(), k = FR.width / F.offsetWidth;   // px de pantalla por px de #flow
      PIEZAS.forEach((c) => {
        const r = $("#pz-" + c).getClientRects()[0];
        const lb = $("#lb-" + c);
        lb.style.left = (r.left - FR.left) / k + "px";
        lb.style.top = (r.top - FR.top) / k - LB_GAP - LB_H + "px";
      });
      m.lbR = Math.max(...PIEZAS.map((c) => P("#lb-" + c, 1, 0.5).x));
      m.lbT = Math.min(...PIEZAS.map((c) => P("#lb-" + c, 0.5, 0).y));
      abrir(false);
    },
  });
  // mismo corte de renglones que v2_08 (la frase de oro entera en el último)
  if (m.renglones !== 6) throw new Error("v2_09: el prompt ocupa " + m.renglones + " renglones (v2_08 tenía 6)");
  if (m.oro.length !== 1) throw new Error("v2_09: la frase de oro se partió");

  // ---------- encuadre único (fijo toda la escena): el prompt entero de lado a lado ----------
  // El panel está abajo de la pantalla: el cuadro va pegado al borde inferior (864) y su borde de arriba cae justo en el
  // borde de una línea del editor (zoom ~1.35: la caja de lado a lado, comprobado abajo).
  const SMAX = Math.min(1.35, (1920 - 60) / ((m.boxR - m.boxL + 10) * SC));
  const T = Math.min(...m.cortes.filter((y) => y >= 864 - 1080 / (SC * SMAX) - 0.5 && y < m.panelTop));
  const ST = 1080 / (SC * (864 - T)), k = SC * ST;
  const X = Math.min(0, Math.max(1920 - 1920 * ST, 36 - (m.boxL - 8) * k));
  const Y = 1080 - 1080 * ST;
  if ((m.boxR + 4) * k + X > 1920) throw new Error("v2_09: la caja se corta por la derecha");
  // al abrirse los renglones la terminal sube por filas enteras (22 px) para que todo quepa: el primer renglón
  // (que llega hasta la derecha) queda debajo de la esquina de Dayanne (y > 382 reales) y lo demás encima de la nota
  const S = Math.max(0, Math.min(110, 22 * Math.round((m.l1A - T - 440 / k) / 22)));
  const yReal = (y) => (y - T) * k;
  if (yReal(m.l1C) < 395 || yReal(m.l1A - S) < 395) throw new Error("v2_09: el primer renglón invade la esquina TR");
  if (yReal(m.inB - S) > 1035) throw new Error("v2_09: la caja abierta se sale por abajo: " + Math.round(yReal(m.inB - S)));
  if (m.lbR * k + X > 1900) throw new Error("v2_09: una etiqueta se sale por la derecha");
  gsap.set("#" + CAM, { scale: ST, x: X, y: Y });
  tl.set("#" + CAM, { scale: ST, x: X, y: Y }, 0);

  // ---------- 0 · el estado final de v2_08: caret parpadeando, nota visible ----------
  M.parpadeo("#in-c", 0, null, 1);
  tl.set("#pdesc", { opacity: 1 }, 0);

  // ---------- 1 · "mira cómo construimos el prompt": se abren los renglones y el oro se suaviza ----------
  const tA = 0.35, dA = 0.8;
  tl.fromTo("#in-txt", { lineHeight: LH0 + "px" }, { lineHeight: LH1 + "px", duration: dA, ease: "power2.inOut" }, tA);
  tl.fromTo("#inb", { padding: PAD0 }, { padding: PAD1, duration: dA, ease: "power2.inOut" }, tA);
  tl.fromTo("#flow", { y: 0 }, { y: -S, duration: dA, ease: "power2.inOut" }, tA);
  tl.to("#oro", { "--a": 0.1, color: "#d9c79f", duration: 0.9, ease: "power2.inOut" }, tA + 0.2);

  // ---------- 2 · cada pieza, cuando ella la nombra ----------
  const subrayar = (c, t, d = 0.7) => {
    tl.to(".e09-k-" + c, { opacity: 1, duration: 0.3 }, t);
    tl.fromTo(".e09-k-" + c, { "--p": 0 }, { "--p": 100, duration: d, ease: "power2.inOut" }, t);
  };
  const etiqueta = (c, t) => M.pop("#lb-" + c, t, 0.3);
  subrayar("rol", 3.4, 0.7);  etiqueta("rol", 3.5);          // "le dimos un rol, director comercial"
  subrayar("ctx", 5.15, 0.8); etiqueta("ctx", 5.25);         // "un contexto, toda la información…"
  subrayar("ctx2", 6.4, 0.6);                                // "…del negocio" (tarifas y empresa)
  subrayar("tar", 7.95, 0.5); etiqueta("tar", 8.05);         // "la tarea… crear la propuesta"
  subrayar("fmt", 11.1, 0.7); etiqueta("fmt", 11.2);         // "un formato, una página profesional con nuestra marca"
  subrayar("ref", 12.0, 0.6);                                // la propuesta anterior como referencia (forma)
  subrayar("lim", 14.1, 0.7); etiqueta("lim", 14.2);         // "los límites: no inventar precios ni ofrecer servicios…"
  // 15.0–17.7: las cinco piezas quietas, con sus etiquetas
});
