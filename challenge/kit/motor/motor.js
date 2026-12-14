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
 * Realismo (ver kit/README.md): M.type escribe con ritmo humano y esconde el puntero mientras tanto; M.terminal(id)
 * da una terminal viva (prompt, comando, salida, scroll por filas, resultado resaltado); M.navegar(sid, t, url)
 * escribe una dirección y carga; M.campo / M.enviar animan formularios web.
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
    const DUR = +(root && root.dataset.duration) || 60;
    const finales = [];   // se resuelve al terminar de construir: carets que siguen parpadeando, puntero que reaparece
    const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    const nodo = (tag, cls, html, padre) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; if (padre) padre.appendChild(e); return e; };
    /** Letras ocultas (span.c) dentro de un nodo, para escribirlas con sets. */
    const letras = (padre, chars) => chars.map((ch) => nodo("span", "c", esc(ch), padre));
    /** Tiempos de cada tecla: paso × (0,72 + 0,56·|sen(i·2,17 + n·0,7)|), +50 % después de un espacio. Sin paso, por largo. */
    const tiemposTecleo = (chars, t, paso) => {
      const n = chars.length;
      const v = paso ?? (n > 28 ? 0.034 : n > 12 ? 0.05 : 0.075);
      let tt = t;
      return chars.map((c, i) => {
        if (i) tt += v * (0.72 + 0.56 * Math.abs(Math.sin(i * 2.17 + n * 0.7))) + (chars[i - 1] === " " ? v * 0.5 : 0);
        return tt;
      });
    };
    const rgba = (hex, a) => { const n = parseInt(String(hex).replace("#", ""), 16); return `rgba(${(n >> 16) & 255},${(n >> 8) & 255},${n & 255},${a})`; };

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
    const conVisibles = (fn, mostrar = []) => {
      const scenes = [...document.querySelectorAll(".scene")];
      const saved = scenes.map((s) => s.getAttribute("style"));
      scenes.forEach((s) => { s.style.display = "block"; s.style.visibility = "visible"; s.style.opacity = "1"; });
      const mostrados = (mostrar || []).map((sel) => { const el = document.querySelector(sel); const prev = el.style.display; el.style.display = "block"; return [el, prev]; });
      const out = fn();
      mostrados.forEach(([el, prev]) => { el.style.display = prev; });
      scenes.forEach((s, i) => (saved[i] === null ? s.removeAttribute("style") : s.setAttribute("style", saved[i])));
      return out;
    };
    const medir = (mapa, opciones = {}) => conVisibles(() => {
      if (opciones.antes) opciones.antes(P);
      const out = {};
      for (const [k, v] of Object.entries(mapa)) {
        const [sel, ax = 0.5, ay = 0.5] = Array.isArray(v) ? v : [v];
        out[k] = P(sel, ax, ay);
      }
      return out;
    }, opciones.mostrar);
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
    /** Escribe un texto .tw letra por letra con ritmo humano determinista (cada tecla 0,72–1,28 × el paso, un poco
     *  más después de un espacio). type(sel, t) elige el paso por el largo del texto; type(sel, t, paso) conserva la
     *  duración total de antes (las escenas viejas no se corren). Opciones (4.º argumento u objeto en lugar del paso):
     *  { pegar: true } aparece entero (⌘V) · { uniforme: true } el tecleo parejo de antes · { cursor: false } no
     *  esconde el puntero (macOS lo esconde mientras se escribe y vuelve con el siguiente movimiento o clic).
     *  Devuelve el tiempo en que termina. */
    const type = (sel, t, step, op = {}) => {
      if (step && typeof step === "object") { op = step; step = undefined; }
      const cs = [...document.querySelectorAll(sel + " .c")];
      if (!cs.length) return t;
      if (op.cursor !== false) ocultarPuntero(t, op.cursor);
      if (op.pegar) { sAuto(t, "atajo"); cs.forEach((c) => tl.set(c, { display: "inline" }, t)); return t + 0.04; }
      if (op.uniforme) {
        const s = step ?? 0.045;
        cs.forEach((c, i) => tl.set(c, { display: "inline" }, t + i * s + ((i * 7) % 5) * 0.006));
        sAuto(t, "escribir", { dur: cs.length * s + 0.08 });
        return t + cs.length * s;
      }
      const n = cs.length;
      let ts = tiemposTecleo(cs.map((c) => c.textContent), t, step);
      if (step != null && n > 1) { const k = ((n - 1) * step) / Math.max(1e-6, ts[n - 1] - t); ts = ts.map((x) => t + (x - t) * k); }
      cs.forEach((c, i) => tl.set(c, { display: "inline" }, ts[i]));
      const fin = step != null ? t + n * step : ts[n - 1];
      sAuto(t, "escribir", { dur: fin - t + 0.08 });   // tecleo real continuo durante todo el tramo
      return fin;
    };
    /** Pegado instantáneo (⌘V): el elemento empieza con display:none y aparece entero. Suenan ⌘ y V (dos teclas reales). */
    const pegar = (sel, t, disp = "inline") => { sAuto(t, "atajo"); return on(sel, t, disp); };
    /** Caret que parpadea (0,53 s) de t0 a t1 (null: hasta el final de la escena) y queda en `queda` (0 oculto, 1 fijo). */
    const parpadeo = (sel, t0, t1 = null, queda = 0, periodo = 0.53) => {
      const fin = t1 == null ? DUR : t1;
      let vis = true;
      for (let t = t0; t < fin - 0.01; t += periodo, vis = !vis) tl.set(sel, { opacity: vis ? 1 : 0 }, t);
      if (t1 != null) tl.set(sel, { opacity: queda }, t1);
    };
    /** Enter (ejecutar un comando, mandar un prompt): una tecla real algo más presente. Solo sonido. */
    const enter = (t) => sAuto(t, "enter");

    // ---------- cursor ----------
    // Cada acción del cursor queda anotada: al escribir, macOS esconde el puntero y vuelve con el siguiente movimiento
    // o clic. Se resuelve al final de construir (finales), así no importa en qué orden se llamen los helpers.
    const curs = {};
    const marca = (c, t) => { const k = curs[c] || (curs[c] = { entra: Infinity, ev: [] }); k.ev.push(t); return k; };
    const ocultos = [];
    const ocultarPuntero = (t, c) => { ocultos.push({ t, c: typeof c === "string" ? c : null }); };
    finales.push(() => {
      const porCursor = {};
      for (const o of ocultos) {
        let c = o.c;
        if (!c) {   // el que estaba en pantalla: el último que se movió antes de escribir
          let mejor = -Infinity;
          for (const [id, k] of Object.entries(curs)) {
            if (k.entra > o.t) continue;
            const u = Math.max(...k.ev.filter((x) => x <= o.t + 1e-6));
            if (u > mejor) { mejor = u; c = id; }
          }
        }
        if (!c || !curs[c] || curs[c].entra > o.t) continue;
        (porCursor[c] = porCursor[c] || []).push(o.t);
      }
      for (const [c, ts] of Object.entries(porCursor)) {
        const ev = curs[c].ev.slice().sort((a, b) => a - b);
        let vuelve = -Infinity;
        for (const t of ts.sort((a, b) => a - b)) {
          if (t < vuelve) continue;   // ya está oculto
          tl.to(`#${c}`, { opacity: 0, duration: 0.12 }, t);
          const sig = ev.find((x) => x > t + 0.02);
          vuelve = sig == null ? Infinity : sig;
          if (sig != null) tl.to(`#${c}`, { opacity: 1, duration: 0.12 }, sig);
        }
      }
    });
    const curIn = (c, t, p) => { marca(c, t).entra = Math.min(curs[c].entra, t); return tl.fromTo(`#${c}`, { x: p.x, y: p.y, opacity: 0 }, { x: p.x, y: p.y, opacity: 1, duration: 0.2 }, t); };
    const curTo = (c, t, p, d = 0.7) => { marca(c, t); return tl.to(`#${c}`, { x: p.x, y: p.y, duration: d, ease: "power2.inOut" }, t); };
    const presion = (c, t) => { marca(c, t); return tl.to(`#${c}`, { scale: 0.86, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, t); };
    const clic = (c, t) => { sAuto(t, "clic"); return presion(c, t); };
    const dobleClic = (c, t) => { sAuto(t, "doble_clic"); presion(c, t); presion(c, t + 0.2); };   // el segundo clic suena 2 dB más bajo
    /** Clic derecho (abre un menú contextual): mismo gesto, clic apenas más suave. */
    const clicDerecho = (c, t) => { sAuto(t, "clic_derecho"); return presion(c, t); };
    /** Flecha ↔ mano (sobre enlaces y botones de páginas web). */
    const mano = (c, t, siMano = true) => {
      sAuto(t, "mano"); marca(c, t);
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

    // ---------- terminal viva (terminal() / terminal_vivo() del kit) ----------
    const claseLinea = (s) => {
      const t = String(s ?? "").trim();
      if (/^(✓|✔|√|ok\b|OK\b|PASS|Success|Done|added|\+)/.test(t)) return "ok";
      if (/^(⚠|warn|WARN|!)/.test(t)) return "warn";
      if (/^(✗|✘|×|x |error|Error|ERR|FAIL)/.test(t)) return "err";
      if (/^(\$|#|>|\.\.\.)/.test(t)) return "dim";
      return "";
    };
    /** Terminal viva sobre un .tm vacío (terminal() → "<sid>-tm", o terminal_vivo(id) en el panel de VS Code).
     *  Rejilla real: alto de línea 1,32 × fs, columnas por el ancho (avance 0,602 em), corte duro en la columna, las
     *  filas aparecen de golpe (sets) y la pantalla sube por FILAS ENTERAS al llegar abajo. Arranca con "Last login"
     *  (si el HTML lo trae) y un prompt con el caret de bloque parpadeando.
     *  op: { fs, padX, padY, usuario, host, carpeta, promptTexto, inicio (s del primer prompt; null = sin prompt), mostrar }
     *  Devuelve T:
     *    T.prompt(t)                         prompt nuevo con caret parpadeando
     *    T.escribir(cmd, t, {velocidad, pegar, pausa, cursor}) → t del Enter   (más de 46 caracteres: se pega de una)
     *    T.imprimir(lineas, t, {gap}) → {fin, filas}   líneas "texto" o {texto, cls: "ok warn err dim acc b", pausa, html}
     *                                        (el color sale del inicio: ✓/ok verde, warn ámbar, error rojo, $/# gris)
     *    T.linea(texto, t, cls)              una línea suelta
     *    T.resaltar(fila, t, color)          barra de acento que crece detrás de la fila de resultado (y la pone en negrita)
     *    T.ejecutar(cmd, salida, t, {espera, gap, resaltar, prompt, promptTras, …}) → {enter, fin, filas, resultado}
     *    T.carpeta(dir)                      el prompt sigue a un cd (o { carpeta } en T.ejecutar)
     *    T.punto(fila, ax, ay)               punto lógico de una fila (para M.cam / M.camL), con el scroll de ese momento */
    const terminal = (id, op = {}) => {
      const host = document.getElementById(id);
      if (!host) throw new Error("M.terminal: no existe #" + id);
      const ds = host.dataset;
      const fs = +(op.fs ?? ds.fs ?? 13), lh = Math.round(fs * 1.32 * 10) / 10;
      const padX = +(op.padX ?? ds.padx ?? 8), padY = +(op.padY ?? ds.pady ?? 6);
      Object.assign(host.style, { fontSize: fs + "px", lineHeight: lh + "px" });
      const caja = conVisibles(() => ({ w: host.clientWidth, h: host.clientHeight, o: P("#" + id, 0, 0) }), op.mostrar);
      const sc = nodo("div", "tm-sc", null, host);
      sc.style.padding = `${padY}px ${padX}px`;
      const cols = Math.max(12, Math.floor((caja.w - padX * 2) / (fs * 0.602)));
      const cap = Math.max(2, Math.floor((caja.h - padY * 2) / lh));
      const capTras = Math.max(2, Math.floor((caja.h - padY) / lh));   // después del primer scroll el relleno de arriba ya se fue
      const user = op.usuario ?? ds.user ?? "dayanne", maq = op.host ?? ds.host ?? "MacBook-Pro", dir = op.carpeta ?? ds.dir ?? "~";
      // prompt de zsh; si deja menos de un tercio de la fila para el comando, se acorta como un prompt con tema
      const armarPrompt = (dir) => {
        const p = `${user}@${maq} ${dir} % `;
        if (p.length <= cols * 0.66) return p;
        const d = String(dir).replace(/\/+$/, "").split("/").pop() || "~";
        const intentos = [`${user}@${maq} ${d} % `, `${user} ${d} % `, `${d} % `, "% "];
        return intentos.find((x) => x.length <= cols * 0.66) || intentos[intentos.length - 1];
      };
      let pr = op.promptTexto ?? armarPrompt(dir);
      if (ds.titulo) { const tt = document.getElementById(ds.titulo); if (tt) tt.textContent = `${user} — -zsh — ${cols}×${cap}`; }
      const dk = host.classList.contains("dk");
      let n = 0, subidas = 0, scrollY = 0;
      const T = { id, el: host, cols, cap, lh, fs, textoPrompt: pr, fila: null, caret: null };
      const fila = (html, t, cls = "") => {
        const r = nodo("div", "tm-r" + (cls ? " " + cls : ""), html || "&nbsp;", sc);
        r.style.height = lh + "px";
        r.__i = n++; r.__t = t;
        if (t > 0) { r.style.visibility = "hidden"; tl.set(r, { visibility: "visible" }, t); }
        if (n - subidas > (subidas ? capTras : cap)) {
          subidas = n - capTras;
          scrollY = subidas * lh + padY;   // filas enteras, sin media fila cortada bajo el borde
          tl.set(sc, { y: -scrollY }, Math.max(0, t));
        }
        r.__y = scrollY;
        return r;
      };
      const partir = (s) => {
        const ch = Array.from(String(s ?? ""));
        if (!ch.length) return [""];
        const out = [];
        for (let i = 0; i < ch.length; i += cols) out.push(ch.slice(i, i + cols).join(""));
        return out;
      };
      const clases = (cls) => String(cls || "").split(/\s+/).filter(Boolean).map((c) => "t-" + c).join(" ");
      let pend = null;   // caret del último prompt: parpadea hasta la siguiente acción
      const asentar = (t, queda = 0) => { if (pend) parpadeo(pend.caret, pend.desde, t, queda); pend = null; };
      finales.push(() => asentar(null));
      T.prompt = (t) => {
        asentar(t);
        const r = fila(`<span class="t-pr">${esc(pr)}</span><span class="t-tx"></span><span class="caret"></span>`, t);
        T.fila = r; T.caret = r.querySelector(".caret");
        pend = { caret: T.caret, desde: t };
        return r;
      };
      T.escribir = (cmd, t, g = {}) => {
        if (!T.fila) T.prompt(t - 0.4);
        const caret = T.caret;
        asentar(t, 1);   // fijo mientras escribe
        const tx = T.fila.querySelector(".t-tx");
        const ch = Array.from(String(cmd));
        const cabe = Math.max(4, cols - pr.length);
        const cab = ch.slice(0, cabe), resto = ch.slice(cabe);
        const spans = letras(tx, cab);
        const pega = g.pegar ?? ch.length > 46;
        let fin;
        if (pega) { spans.forEach((s) => tl.set(s, { display: "inline" }, t)); sAuto(t, "atajo"); fin = t + 0.05; }
        else {
          const ts = tiemposTecleo(cab, t, g.velocidad);
          spans.forEach((s, i) => tl.set(s, { display: "inline" }, ts[i]));
          fin = ts.length ? ts[ts.length - 1] : t;
          sAuto(t, "escribir", { dur: Math.max(0.12, fin - t + 0.06) });
        }
        for (let i = 0; i < resto.length; i += cols) fila(esc(resto.slice(i, i + cols).join("")), fin);
        if (g.cursor !== false) ocultarPuntero(t, g.cursor);
        const enter = fin + (g.pausa ?? 0.28);
        sAuto(enter, "enter");
        tl.set(caret, { opacity: 0 }, enter);
        T.fila = null; T.caret = null;
        return enter;
      };
      T.imprimir = (lineas, t, g = {}) => {
        const gap = g.gap ?? 0.06;
        let tt = t;
        const hechas = [];
        (lineas || []).forEach((ln, i) => {
          const o = ln && typeof ln === "object" ? ln : { texto: ln };
          if (o.pausa) { tt += o.pausa; if (g.sonido !== false) sAuto(tt, "linea"); }
          if (o.html != null) hechas.push(fila(o.html, tt, clases(o.cls)));
          else {
            const cls = clases(o.cls ?? claseLinea(o.texto));
            for (const parte of partir(o.texto)) hechas.push(fila(esc(parte), tt, cls));
          }
          if (i < lineas.length - 1) tt += gap;
        });
        if (hechas.length && g.sonido !== false) sAuto(t, "linea");
        return { fin: tt, filas: hechas };
      };
      T.linea = (texto, t, cls) => T.imprimir([{ texto, cls }], t, { sonido: false }).filas;
      T.resaltar = (r, t, color) => {
        if (!r) return;
        const col = color || (dk ? "#3fc56b" : "#1f9d55");
        const b = nodo("i", "tm-hl", null, null);
        sc.insertBefore(b, sc.firstChild);
        Object.assign(b.style, { top: `${padY + r.__i * lh}px`, height: `${lh}px`, background: rgba(col, 0.16), boxShadow: `inset 3px 0 0 ${col}`, opacity: 0 });
        tl.fromTo(b, { scaleX: 0, opacity: 0 }, { scaleX: 1, opacity: 1, duration: 0.35, ease: "power3.out", immediateRender: false }, t);
        tl.set(r, { fontWeight: 700 }, t);
      };
      T.ejecutar = (cmd, salida, t, g = {}) => {
        const enter = T.escribir(cmd, t, g);
        if (g.carpeta) T.carpeta(g.carpeta);
        const out = T.imprimir(salida, enter + (g.espera ?? 0.25), g);
        let res = null;
        if (g.resaltar !== false && out.filas.length) {
          res = typeof g.resaltar === "number" ? out.filas[g.resaltar < 0 ? out.filas.length + g.resaltar : g.resaltar]
            : [...out.filas].reverse().find((r) => r.classList.contains("t-ok"));
          if (res) T.resaltar(res, res.__t + 0.12, g.color);
        }
        if (g.prompt !== false) T.prompt(out.fin + (g.promptTras ?? 0.35));
        return { enter, fin: out.fin, filas: out.filas, resultado: res };
      };
      /** Cambia la carpeta del prompt (después de un cd); vale para los prompts siguientes. */
      T.carpeta = (d) => { pr = armarPrompt(d); T.textoPrompt = pr; };
      T.punto = (r, ax = 0, ay = 0.5) => ({ x: caja.o.x + padX + ax * cols * fs * 0.602, y: caja.o.y + padY + r.__i * lh + lh * ay - r.__y });
      if (ds.login) T.linea(ds.login, 0);
      const ini = op.inicio === undefined ? 0 : op.inicio;
      if (ini !== null) T.prompt(ini);
      return T;
    };

    // ---------- barra de direcciones (safari() y navegador()) ----------
    /** Escribe una dirección y carga la página, como en el Mac: al hacer clic (t) la URL vieja queda seleccionada con
     *  el anillo de foco; la primera tecla la reemplaza; el texto mantiene su final a la vista; Enter ~0,22 s después
     *  de la última tecla; barra azul de 2,5 px (~0,9 s) y la página cambia de golpe.
     *  g: { sale: "#pag1", entra: "#pag2", display, titulo (pestaña), favicon (html), dominio (texto final),
     *       anterior (texto seleccionado), espera (clic → 1.ª tecla, 0,35), velocidad, pegar, pausa, carga (0,9), cambio (0,6), cursor }
     *  El clic en la barra lo pone la escena (M.clic). Devuelve { enter, cargada, cambio }. */
    const navegar = (sid, t, url, g = {}) => {
      const $ = (s) => document.querySelector(s);
      const inp = $(`#${sid}-in`), load = $(`#${sid}-load`);
      if (!inp) throw new Error(`M.navegar: ${sid} no tiene campo de dirección (#${sid}-in)`);
      const tx = inp.querySelector(".tx"), car = inp.querySelector(".icaret");
      const vieja = g.anterior ?? inp.dataset.url ?? "";
      const capa = nodo("span", "a-k", null, tx);   // una capa por navegación (se puede navegar varias veces)
      capa.style.display = "none";
      const sel = vieja ? nodo("span", "sel-old", esc(vieja), capa) : null;
      const chars = Array.from(String(url));
      const spans = letras(capa, chars);
      const t1 = t + (g.espera ?? 0.35);
      tl.set(inp, { visibility: "visible" }, t);
      tl.set(capa, { display: "inline" }, t);
      if (sel) { tl.set(car, { opacity: 0 }, t); tl.set(sel, { display: "none" }, t1); tl.set(car, { opacity: 1 }, t1); }   // con selección no hay caret
      else parpadeo(car, t, t1, 1);
      let fin;
      if (g.pegar) { spans.forEach((s) => tl.set(s, { display: "inline" }, t1)); sAuto(t1, "atajo"); fin = t1 + 0.04; }
      else {
        const ts = tiemposTecleo(chars, t1, g.velocidad);
        spans.forEach((s, i) => tl.set(s, { display: "inline" }, ts[i]));
        fin = ts.length ? ts[ts.length - 1] : t1;
        sAuto(t1, "escribir", { dur: fin - t1 + 0.08 });
      }
      if (g.cursor !== false) ocultarPuntero(t1, g.cursor);
      const enter = fin + (g.pausa ?? 0.22);
      sAuto(enter, "enter");
      const tE = enter + 0.04;
      tl.set(inp, { visibility: "hidden" }, tE);
      tl.set(capa, { display: "none" }, tE);
      // el texto sin foco: Safari muestra solo el dominio; el navegador, dominio y ruta en gris
      const limpia = String(g.dominio ?? url).replace(/^https?:\/\//, "");
      const dom = inp.__dom || $(`#${sid}-dom`);
      const esNav = !!dom.closest(".nv-url");
      const [d0, ...ruta] = limpia.split("/");
      const html = esNav ? esc(d0) + (ruta.length && ruta.join("/") ? `<span class="nv-path">/${esc(ruta.join("/"))}</span>` : "") : esc(g.dominio ?? d0);
      const nuevo = nodo("span", dom.className.replace(/\ba-dom2\b/, "").trim() + " a-dom2", html, null);
      dom.parentNode.insertBefore(nuevo, dom.nextSibling);
      tl.set(dom, { display: "none" }, tE);
      tl.set(nuevo, { display: "block" }, tE);
      inp.__dom = nuevo;
      const ics = document.querySelectorAll(`#${sid}-lock .nv-ic`);   // navegador: la lupa de la pestaña nueva pasa a candado
      if (ics.length === 2) { tl.set(ics[0], { display: "flex" }, tE); tl.set(ics[1], { display: "none" }, tE); }
      inp.dataset.url = "https://" + limpia;
      // carga
      const ld = g.carga ?? 0.9, t0 = enter + 0.06;
      sAuto(t0, "carga", { dur: ld });
      tl.fromTo(load, { opacity: 1, scaleX: 0.04 }, { scaleX: 1, duration: ld, ease: "power1.inOut", immediateRender: false }, t0);
      tl.to(load, { opacity: 0, duration: 0.18 }, t0 + ld);
      const tC = t0 + ld * (g.cambio ?? 0.6);
      if (g.sale) tl.set(g.sale, { display: "none" }, tC);
      if (g.entra) tl.set(g.entra, { display: g.display ?? "block" }, tC);
      // pestaña: spinner en lugar del favicon mientras carga, después título y favicon nuevos
      const fav = $(`#${sid}-fav`), tt = $(`#${sid}-tt`);
      if (fav) {
        const sp = nodo("i", "nv-spin", null, fav);
        const viejo = [...fav.children].filter((c) => c !== sp);
        tl.set(viejo, { display: "none" }, t0);
        tl.set(sp, { display: "block" }, t0);
        tl.fromTo(sp, { rotation: 0 }, { rotation: 360 * Math.max(1, Math.round(ld / 0.6)), duration: ld, ease: "none", immediateRender: false }, t0);
        tl.set(sp, { display: "none" }, tC);
        if (g.favicon) { const nf = nodo("span", "nv-fav2", g.favicon, fav); nf.style.display = "none"; tl.set(nf, { display: "grid" }, tC); }
        else tl.set(viejo, { display: "" }, tC);
      }
      if (tt && g.titulo) {
        const cur = tt.__actual || tt;
        const nt = nodo("span", "nv-tt", esc(g.titulo), null);
        nt.style.display = "none";
        cur.parentNode.insertBefore(nt, cur.nextSibling);
        tl.set(cur, { display: "none" }, tC);
        tl.set(nt, { display: "block" }, tC);
        tt.__actual = nt;
      }
      return { enter, cargada: t0 + ld, cambio: tC };
    };

    // ---------- formularios web (formulario_web() del kit, o cualquier campo con .tw + .icaret) ----------
    /** Enfoca un campo (anillo de foco), esconde el placeholder con la primera tecla y escribe su .tw con ritmo humano.
     *  El caret parpadea antes y después, fijo mientras escribe; el siguiente M.campo (o M.desenfocar(t)) le quita el foco.
     *  g: { espera (0,35), paso, pegar, hasta (desenfoque explícito), cursor }.
     *  Devuelve el tiempo de la última tecla. */
    let campoAbierto = null;   // el campo con foco: lo desenfoca el siguiente M.campo (o M.desenfocar, o el final)
    const desenfocar = (t) => {
      if (!campoAbierto) return;
      const { car, ring, desde } = campoAbierto;
      if (car) parpadeo(car, desde, t, 0);
      if (ring && t != null) tl.set(ring, { opacity: 0 }, t);
      campoAbierto = null;
    };
    finales.push(() => desenfocar(null));
    const campo = (sel, t, g = {}) => {
      desenfocar(t);
      const el = document.querySelector(sel);
      if (!el) throw new Error("M.campo: no existe " + sel);
      const ring = el.querySelector(".wf-ring"), ph = el.querySelector(".wf-ph"), car = el.querySelector(".icaret"), tw = el.querySelector(".tw");
      if (!tw.id) tw.id = (el.id || "campo") + "-tx";
      const t1 = t + (g.espera ?? 0.35);
      if (ring) tl.set(ring, { opacity: 1 }, t);
      if (car) parpadeo(car, t, t1, 1);
      if (ph) tl.set(ph, { display: "none" }, t1);
      const fin = type("#" + tw.id, t1, g.paso, { pegar: g.pegar, cursor: g.cursor });
      campoAbierto = { car, ring, desde: fin + 0.3 };
      if (g.hasta != null) desenfocar(g.hasta);
      return fin;
    };
    /** Envía un formulario_web: el botón se hunde, muestra un spinner girando (tween) y después el estado de éxito.
     *  g: { espera (1,1 s ocupado) }. El clic lo pone la escena. Devuelve el tiempo en que aparece el éxito. */
    const enviar = (fid, t, g = {}) => {
      const espera = g.espera ?? 1.1, t0 = t + 0.06;
      tl.to(`#${fid}-btn`, { scale: 0.97, duration: 0.07, yoyo: true, repeat: 1 }, t);
      tl.set(`#${fid}-lbl`, { visibility: "hidden" }, t0);
      tl.set(`#${fid}-busy`, { visibility: "visible" }, t0);
      tl.fromTo(`#${fid}-spin`, { rotation: 0 }, { rotation: 360 * Math.max(1, Math.round(espera / 0.7)), duration: espera, ease: "none", immediateRender: false }, t0);
      const tOk = t0 + espera;
      tl.set(`#${fid}-ok`, { display: "flex" }, tOk);
      tl.fromTo(`#${fid}-ok`, { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, tOk);
      tl.fromTo(`#${fid}-check`, { scale: 0.4 }, { scale: 1, duration: 0.45, ease: "back.out(2)", immediateRender: false }, tOk + 0.05);
      sAuto(tOk + 0.05, "respuesta");
      return tOk;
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

    return { tl, E, SC, P, medir, posicionarJunto, fin, fout, up, pop, ocultar, on, off, clase, type, pegar, enter, parpadeo,
      terminal, navegar, campo, desenfocar, enviar, tiemposTecleo, finales,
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
      M.finales.splice(0).forEach((f) => f());   // carets que siguen parpadeando, puntero que vuelve tras escribir
      window.__sonidos = M.sonidos.sort((a, b) => a.t - b.t);
      window.__timelines[id] = M.tl;
      M.tl.seek(0);
    });
  }

  return { iniciar };
})();
