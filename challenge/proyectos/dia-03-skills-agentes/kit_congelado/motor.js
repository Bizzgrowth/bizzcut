/* Motor de animación del kit (GSAP 3, determinista, compatible con HyperFrames y con render.js).
 *
 * Uso en el timeline.js de un día:
 *   Motor.iniciar("main", (M) => {
 *     const pt = M.medir({ boton: "#vss-btn", term: ["#v6-term", 0.3, 0.2] });   // mide ANTES de animar
 *     M.curIn("cur4", 35.2, { x: 1100, y: 640 });
 *     M.cam("cam4", 35.4, 1.5, pt.boton);            // zoom suave a un punto
 *     M.curTo("cur4", 35.8, pt.boton); M.clic("cur4", 36.9);
 *   });
 *
 * Coordenadas: dentro de una .screen (apps de Mac) son lógicas (1536x864); en escenas gráficas, píxeles de 1920x1080.
 * Tiempos: siempre absolutos (segundos desde el inicio de la composición).
 */
const Motor = (() => {
  const SC = 1.25;

  function partirTexto() {
    document.querySelectorAll(".tw").forEach((el) => {
      const txt = el.textContent;
      el.textContent = "";
      for (const ch of txt) {
        const s = document.createElement("span");
        s.className = "c";
        s.textContent = ch;
        el.appendChild(s);
      }
    });
  }

  function crear(opciones = {}) {
    const tl = gsap.timeline({ paused: true });
    const E = "power3.out";
    // ---------- sonido: cada acción deja su EVENTO con el tiempo exacto (render.js --audio los mezcla) ----------
    // Los helpers emiten eventos SEMÁNTICOS ("clic", "dialogo", "linea", "clawd_salta"…), también los que van en silencio
    // ("menu", "spinner", "arrastre"): qué suena en cada uno lo decide PRESETS en kit/sonido/motor_sonido.py, así se
    // cambia un sonido para todos los videos sin tocar escenas. Tabla: motor_sonido.py eventos.
    const sonidos = [];
    const auto = opciones.sonido !== false;
    const silenciar = new Set(opciones.silenciar || []);   // p. ej. { silenciar: ["zoom", "linea"] } en una escena
    /** Evento manual: M.sonido(t, "pop", { db: -3, tono: 2, pan: 0.3 }). Sirve un evento semántico o un tipo del banco:
     *  clic tecla linea tic pop ventana icono archivo envio copiar aceptar listo exito error zap agarrar soltar
     *  whip (movimiento corto) whoosh (transición grande) salto pose aterriza · teclado (con { dur }: tramo de tecleo real).
     *  Una serie diseñada (cascada, contador) lleva { serie: true } para que el raleo no la toque. */
    const sonido = (t, tipo, extra = {}) => { sonidos.push({ t: +t.toFixed(4), tipo, ...extra }); };
    const sAuto = (t, tipo, extra) => { if (auto && !silenciar.has(tipo)) sonido(t, tipo, extra); };
    const escalaCam = {};
    const root = document.querySelector("[data-composition-id]");

    // ---------- medición ----------
    const P = (sel, ax = 0.5, ay = 0.5) => {
      const el = document.querySelector(sel);
      if (!el) throw new Error("Motor.P: no existe " + sel);
      const r = el.getBoundingClientRect();
      const scr = el.closest(".screen");
      if (scr) {
        const s = scr.getBoundingClientRect();
        return { x: (r.left - s.left + r.width * ax) / SC, y: (r.top - s.top + r.height * ay) / SC };
      }
      const R = root.getBoundingClientRect();
      return { x: r.left - R.left + r.width * ax, y: r.top - R.top + r.height * ay };
    };
    /** Mide varios puntos con todas las escenas visibles. mapa: {nombre: "#sel" | ["#sel", ax, ay]}.
     *  opciones.mostrar: selectores ocultos (.h) que deben mostrarse un instante para medirlos.
     *  opciones.antes: función que acomoda layout (p. ej. posicionarJunto) antes de medir. */
    const medir = (mapa, opciones = {}) => {
      const scenes = [...document.querySelectorAll(".scene")];
      const saved = scenes.map((s) => s.getAttribute("style"));
      scenes.forEach((s) => { s.style.display = "block"; s.style.visibility = "visible"; s.style.opacity = "1"; });
      const mostrados = (opciones.mostrar || []).map((sel) => { const el = document.querySelector(sel); const prev = el.style.display; el.style.display = "block"; return [el, prev]; });
      if (opciones.antes) opciones.antes(P);
      const out = {};
      for (const [k, v] of Object.entries(mapa)) {
        const [sel, ax = 0.5, ay = 0.5] = Array.isArray(v) ? v : [v];
        out[k] = P(sel, ax, ay);
      }
      mostrados.forEach(([el, prev]) => { el.style.display = prev; });
      scenes.forEach((s, i) => (saved[i] === null ? s.removeAttribute("style") : s.setAttribute("style", saved[i])));
      return out;
    };
    /** Ubica un elemento absoluto (menú contextual, popover) junto a otro, en coordenadas lógicas. Usar dentro de medir({...}, {antes}). */
    const posicionarJunto = (sel, objetivo, dx = 60, dy = 14) => {
      const el = document.querySelector(sel), t = document.querySelector(objetivo);
      const scr = t.closest(".screen").getBoundingClientRect(), r = t.getBoundingClientRect();
      el.style.left = (r.left - scr.left) / SC + dx + "px";
      el.style.top = (r.top - scr.top) / SC + dy + "px";
    };

    // ---------- aparición ----------
    const fin = (sel, t, d = 0.3) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d }, t);
    const fout = (sel, t, d = 0.3) => tl.to(sel, { opacity: 0, duration: d }, t);
    const up = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: E, ...extra }, t);
    const pop = (sel, t, d = 0.35) => { sAuto(t + 0.03, "pop"); return tl.fromTo(sel, { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: d, ease: E }, t); };
    const ocultar = (sels, t) => tl.set(sels, { opacity: 0 }, t);          // estado inicial oculto (por opacidad)
    const on = (sel, t, disp = "block") => tl.set(sel, { display: disp }, t);   // mostrar algo con clase .h
    const off = (sel, t) => tl.set(sel, { display: "none" }, t);
    const clase = (sel, t, cls) => tl.set(sel, { attr: { class: cls } }, t);   // GSAP 3 no tiene className
    /** Escribe un texto .tw letra por letra (ritmo humano). Devuelve el tiempo en que termina. */
    const type = (sel, t, step = 0.045) => {
      const cs = document.querySelectorAll(sel + " .c");
      cs.forEach((c, i) => tl.set(c, { display: "inline" }, t + i * step + ((i * 7) % 5) * 0.006));
      if (cs.length) sAuto(t, "escribir", { dur: cs.length * step + 0.08 });   // tecleo real continuo durante todo el tramo
      return t + cs.length * step;
    };
    /** Pegado instantáneo (⌘V): el elemento empieza con display:none y aparece entero. Suenan ⌘ y V (dos teclas reales). */
    const pegar = (sel, t, disp = "inline") => { sAuto(t, "atajo"); return on(sel, t, disp); };
    /** Enter (ejecutar un comando, mandar un prompt): una tecla real algo más presente. Solo sonido. */
    const enter = (t) => sAuto(t, "enter");

    // ---------- cursor ----------
    const curIn = (c, t, p) => tl.fromTo(`#${c}`, { x: p.x, y: p.y, opacity: 0 }, { x: p.x, y: p.y, opacity: 1, duration: 0.2 }, t);
    const curTo = (c, t, p, d = 0.7) => tl.to(`#${c}`, { x: p.x, y: p.y, duration: d, ease: "power2.inOut" }, t);
    const presion = (c, t) => tl.to(`#${c}`, { scale: 0.86, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, t);
    const clic = (c, t) => { sAuto(t, "clic"); return presion(c, t); };
    const dobleClic = (c, t) => { sAuto(t, "doble_clic"); presion(c, t); presion(c, t + 0.2); };   // el segundo clic suena 2 dB más bajo
    /** Clic derecho (abre un menú contextual): mismo gesto, clic apenas más suave. */
    const clicDerecho = (c, t) => { sAuto(t, "clic_derecho"); return presion(c, t); };
    /** Flecha ↔ mano (sobre enlaces y botones de páginas web). */
    const mano = (c, t, siMano = true) => {
      sAuto(t, "mano");
      tl.set(`#${c}-a`, { display: siMano ? "none" : "block" }, t);
      tl.set(`#${c}-h`, { display: siMano ? "block" : "none" }, t);
    };
    /** Arrastra un "fantasma" (copia del ícono) junto con el cursor. */
    const arrastrar = (ghost, c, desde, hasta, t, d = 1.0, off = { x: -36, y: -52 }) => {
      tl.fromTo(ghost, { x: desde.x + off.x, y: desde.y + off.y, opacity: 0 }, { x: desde.x + off.x, y: desde.y + off.y, opacity: 0.75, duration: 0.1 }, t);
      tl.to(ghost, { x: hasta.x + off.x, y: hasta.y - 40, duration: d, ease: "power2.inOut" }, t + 0.1);
      sAuto(t + 0.05, "agarrar");                       // se toma el ícono
      sAuto(t + 0.1, "arrastre", { dur: d });           // el trayecto va en silencio (un whoosh sonaba a arrastre)
      sAuto(t + 0.1 + d, "soltar");                     // llega a su destino
      curTo(c, t + 0.1, hasta, d);
    };

    // ---------- cámara (zoom tipo ScreenFlow) ----------
    const encuadre = (s, fx, fy) => {
      let x = 960 - fx * SC * s, y = 540 - fy * SC * s;
      x = Math.min(0, Math.max(1920 - 1920 * s, x));
      y = Math.min(0, Math.max(1080 - 1080 * s, y));
      return { x, y };
    };
    /** Zoom centrado en un punto lógico. Escalas recomendadas: 1.3 (contexto) · 1.5 (botón/diálogo) · 1.7 (menú, texto pequeño). */
    const zoomSonido = (id, t, s, d) => {
      const a = escalaCam[id] || 1;
      sAuto(t + d * 0.5, Math.abs(s - a) >= 0.3 ? "zoom" : "zoom_suave", { tono: s > a ? 0.5 : -0.5 });   // solo los grandes suenan
      escalaCam[id] = s;
    };
    const cam = (id, t, s, p, d = 0.9) => { zoomSonido(id, t, s, d); return tl.to(`#${id}`, { scale: s, ...encuadre(s, p.x, p.y), duration: d, ease: "power2.inOut" }, t); };
    /** Zoom que deja el borde izquierdo de un bloque a la vista (terminal, código): left lógico, yc centro vertical. */
    const camL = (id, t, s, left, yc, d = 0.9) => {
      let x = 36 - left * SC * s, y = 540 - yc * SC * s;
      x = Math.min(0, Math.max(1920 - 1920 * s, x));
      y = Math.min(0, Math.max(1080 - 1080 * s, y));
      zoomSonido(id, t, s, d);
      tl.to(`#${id}`, { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
    };
    const camReset = (id, t, d = 0.8) => { zoomSonido(id, t, 1, d); return tl.to(`#${id}`, { scale: 1, x: 0, y: 0, duration: d, ease: "power2.inOut" }, t); };

    // ---------- apps ----------
    /** Cambia de app: oculta menubar/app de salida y muestra los de entrada (como ⌘Tab o abrir una app). */
    const cambiarApp = (t, sale, entra, d = 0.3) => {
      sAuto(t + d * 0.5, "cambiar_app");
      (sale.menubar ? [sale.menubar] : []).forEach((m) => tl.set(m, { opacity: 0 }, t));
      (entra.menubar ? [entra.menubar] : []).forEach((m) => tl.set(m, { opacity: 1 }, t));
      if (sale.app) tl.to(sale.app, { opacity: 0, duration: d }, t);
      if (entra.app) tl.fromTo(entra.app, { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: d, ease: E }, t);
    };
    /** Barra de carga azul de Safari (#<sid>-load) al navegar. */
    const cargar = (sid, t, d = 0.8) => {
      sAuto(t, "carga", { dur: d });   // silencio: el clic en el enlace ya sonó
      tl.fromTo(`#${sid}-load`, { opacity: 1, scaleX: 0 }, { scaleX: 1, duration: d, ease: "power1.inOut" }, t);
      tl.to(`#${sid}-load`, { opacity: 0, duration: 0.2 }, t + d);
    };
    /** Anillo de progreso del botón de descargas de Safari. */
    const descarga = (sid, t, d = 2.4) => {
      sAuto(t, "descarga"); sAuto(t + 0.1 + d, "descarga_lista");   // empieza en silencio, suena al completarse
      fin(`#${sid}-dl`, t, 0.2);
      tl.fromTo(`#${sid}-ring`, { attr: { "stroke-dashoffset": 59.7 } }, { attr: { "stroke-dashoffset": 0 }, duration: d, ease: "power1.inOut" }, t + 0.1);
    };

    // ---------- Claude Code ----------
    /** Spinner real (· ✢ ✳ ✶ ✻ ✽) del componente spinner(sid, texto). */
    const spin = (sid, t0, t1) => {
      sAuto(t0, "spinner", { dur: t1 - t0 });   // pensando: silencio; suena lo que llega después
      let k = 0;
      for (let t = t0; t < t1 - 0.01; t += 0.12, k++) {
        tl.set(`#${sid}-g${k % 6}`, { opacity: 1 }, t);
        tl.set(`#${sid}-g${k % 6}`, { opacity: 0 }, t + 0.12);
      }
    };

    // ---------- Clawd ----------
    const blink = (id, t) => (sAuto(t, "clawd_parpadea"), tl).to(`#${id}-e`, { scaleY: 0.1, transformOrigin: "50% 50%", duration: 0.07, yoyo: true, repeat: 1 }, t);
    const walk = (id, t0, t1, step = 0.14) => {
      sAuto(t0, "clawd_camina", { dur: t1 - t0 });
      const n = Math.max(1, Math.floor((t1 - t0) / step));
      tl.to(`#${id}-la`, { y: -0.6, duration: step, yoyo: true, repeat: n, ease: "none" }, t0);
      tl.to(`#${id}-lb`, { y: -0.6, duration: step, yoyo: true, repeat: n, ease: "none" }, t0 + step);
    };
    const bob = (id, t0, t1, amp = -5, step = 0.32) => {
      sAuto(t0, "clawd_flota", { dur: t1 - t0 });
      const n = Math.max(1, Math.floor((t1 - t0) / step));
      tl.to(`#${id}`, { y: amp, duration: step, yoyo: true, repeat: n % 2 ? n : n - 1, ease: "sine.inOut" }, t0);
    };
    const aterriza = (wrap, svg, t, alto = -560) => {
      sAuto(t + 0.55, "clawd_aterriza");   // cae en silencio y se apoya (un whoosh en la caída sonaba a raspado)
      tl.fromTo(wrap, { y: alto }, { y: 0, duration: 0.55, ease: "power2.in" }, t);
      tl.to(svg, { scaleY: 0.82, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 1 }, t + 0.55);
    };
    const salta = (wrap, t, alto = -70) => { sAuto(t, "clawd_salta"); sAuto(t + 0.5, "clawd_apoya"); return tl.to(wrap, { y: alto, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, t); };

    /** Contador que acelera (1 → n): elementos #<prefijo>1..n apilados. Devuelve el tiempo final. */
    const contador = (prefijo, n, t0, gap = 0.36, factor = 0.86, min = 0.075) => {
      let t = t0;
      for (let k = 1; k <= n; k++) {
        tl.set(`#${prefijo}${k}`, { opacity: 1 }, t);
        sAuto(t, "contador", { tono: (k / n) * 4 });   // serie: el raleo la respeta
        if (k > 1) tl.set(`#${prefijo}${k - 1}`, { opacity: 0 }, t);
        t += gap; gap = Math.max(min, gap * factor);
      }
      return t;
    };

    // ---------- interfaz con su sonido (menús, diálogos, terminal, Claude Code, resultados) ----------
    /** Abre un menú (de la barra o contextual), ya posicionado y oculto por opacidad. Silencio: lo carga el clic. */
    const menu = (sel, t) => { sAuto(t, "menu"); return tl.set(sel, { opacity: 1 }, t); };
    /** Resalta un ítem de menú en azul de macOS (hover). Silencio por diseño. */
    const resaltar = (sel, t) => { sAuto(t, "menu_item"); return tl.set(sel, { backgroundColor: "#0a7aff", color: "#ffffff" }, t); };
    /** Selecciona una fila o un ícono cambiando su clase (p. ej. "fd-item sel"). Silencio: lo carga el clic. */
    const seleccionar = (sel, t, cls) => { sAuto(t, "seleccion"); return clase(sel, t, cls); };
    /** Aparece un diálogo u hoja de macOS/VS Code (baja 12 px y aparece). Suena la "ventana" suave, sin whoosh. */
    const dialogo = (sel, t, d = 0.3) => { sAuto(t + 0.03, "dialogo"); return tl.fromTo(sel, { opacity: 0, y: -12 }, { opacity: 1, y: 0, duration: d, ease: E }, t); };
    /** Cierra un diálogo, menú o popover. Silencio: lo carga el clic del botón. */
    const cerrar = (sel, t, d = 0.15) => { sAuto(t, "cerrar"); return d ? fout(sel, t, d) : tl.set(sel, { opacity: 0 }, t); };
    /** Salida de terminal por líneas: lineas(["#o0", "#o1"], t0, gap) o lineas([["#o0", 72.1], ["#o1", 72.6]]).
     *  Cada línea deja un tic muy bajo; el raleo evita la ametralladora. Devuelve el tiempo de la última línea. */
    const lineas = (sels, t0 = 0, gap = 0.5, disp = "block") => {
      let t = t0;
      sels.forEach((x, i) => {
        const [s, tt] = Array.isArray(x) ? x : [x, t0 + i * gap];
        on(s, tt, disp); sAuto(tt, "linea"); t = tt;
      });
      return t;
    };
    /** Acepta un permiso de Claude Code (Enter sobre "Yes"): oculta el cuadro y suena la confirmación. */
    const permiso = (sel, t) => { sAuto(t, "permiso"); if (sel) off(sel, t); };
    /** Aparece un archivo nuevo (explorador de VS Code, Finder). */
    const archivo = (sel, t, d = 0.2) => { sAuto(t, "archivo"); return fin(sel, t, d); };
    /** Llega la respuesta de Claude (bloque de texto que aparece). */
    const respuesta = (sel, t, disp = "block") => { sAuto(t, "respuesta"); return on(sel, t, disp); };
    /** Resultado: logro grande o algo que salió mal (solo sonido; la animación va aparte). */
    const exito = (t) => sAuto(t, "exito");
    const error = (t) => sAuto(t, "error");

    return { tl, E, SC, P, medir, posicionarJunto, fin, fout, up, pop, ocultar, on, off, clase, type, pegar, enter,
      curIn, curTo, clic, dobleClic, clicDerecho, mano, arrastrar, cam, camL, camReset, cambiarApp, cargar, descarga, spin,
      menu, resaltar, seleccionar, dialogo, cerrar, lineas, permiso, archivo, respuesta, exito, error,
      blink, walk, bob, aterriza, salta, contador, sonido, sonidos };
  }

  /** Arranca la composición: parte textos, espera fuentes, construye y registra el timeline. */
  /** opciones.sonido = false desactiva los sonidos automáticos (los manuales con M.sonido siguen). */
  function iniciar(id, construir, opciones = {}) {
    partirTexto();
    document.fonts.ready.then(() => {
      const M = crear(opciones);
      construir(M);
      window.__sonidos = M.sonidos.sort((a, b) => a.t - b.t);
      window.__timelines[id] = M.tl;
      M.tl.seek(0);
    });
  }

  return { iniciar };
})();
