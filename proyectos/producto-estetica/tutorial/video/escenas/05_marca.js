const VOZ0 = 0, DUR = 19.6;
const PAL = [[0.06, 0.26, "Pero"], [0.26, 0.54, "tú"], [0.54, 0.7, "no"], [0.7, 0.86, "tienes"], [0.86, 1.16, "una"], [1.16, 1.44, "clínica"], [1.44, 1.6, "que"], [1.6, 1.74, "se"], [1.74, 1.92, "llame"], [1.92, 2.3, "Aura…"], [2.56, 2.86, "tienes"], [2.86, 3.24, "tu"], [3.24, 3.52, "propio"], [3.52, 4.0, "negocio."], [4.16, 4.38, "Así"], [4.38, 4.58, "que"], [4.58, 4.78, "vamos"], [4.78, 5.02, "a"], [5.02, 5.56, "convertirla."], [5.7, 6.16, "Supongamos"], [6.16, 6.3, "que"], [6.3, 6.5, "tu"], [6.5, 6.66, "spa"], [6.66, 6.92, "se"], [6.92, 7.16, "llama"], [7.16, 7.7, "Serena"], [7.7, 7.98, "Spa."], [8.1, 8.28, "Le"], [8.28, 8.64, "pedimos"], [8.64, 8.86, "a"], [8.86, 9.12, "Claude:"], [9.32, 9.58, "«Cambia"], [9.58, 9.76, "la"], [9.76, 10.02, "marca"], [10.02, 10.28, "a"], [10.28, 10.6, "Serena"], [10.6, 10.88, "Spa,"], [10.88, 11.16, "con"], [11.16, 11.46, "este"], [11.46, 11.76, "logo"], [11.76, 12.14, "y"], [12.14, 12.42, "estos"], [12.42, 12.82, "tonos."], [12.96, 13.16, "Donde"], [13.16, 13.38, "dice"], [13.38, 14.1, "tratamientos,"], [14.26, 14.38, "pon"], [14.38, 14.88, "servicios,"], [14.88, 15.24, "y"], [15.24, 15.48, "quita"], [15.48, 15.7, "los"], [15.7, 16.06, "módulos"], [16.06, 16.24, "que"], [16.24, 16.46, "no"], [16.46, 16.58, "voy"], [16.58, 16.74, "a"], [16.74, 16.96, "usar»."], [17.2, 17.62, "Listo."], [17.78, 17.96, "El"], [17.96, 18.26, "panel"], [18.26, 18.6, "ya"], [18.6, 18.76, "habla"], [18.76, 19.04, "como"], [19.04, 19.22, "tu"], [19.22, 19.44, "spa."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
const _n = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
function w(q, k = 1, fin = false) { const qq = _n(q); let c = 0; for (const p of PAL) { if (_n(p[2]).startsWith(qq) && ++c === k) return fin ? p[1] : p[0]; } throw new Error('palabra ' + q + ' #' + k); }
// Ayudas comunes (se anteponen a cada escena dentro de Motor.iniciar).
const AY = (M) => {
  const { tl } = M;
  // punto de una captura (coordenadas lógicas de la captura) → coordenadas lógicas de la pantalla
  const pagina = (sid) => M.medir({ p: [`#${sid}-page`, 0, 0] }).p;
  const capa = (a, t, de = null, d = 0) => {
    if (d) { tl.to(a, { opacity: 1, duration: d }, t); if (de) tl.to(de, { opacity: 0, duration: d }, t); }
    else { tl.set(a, { opacity: 1 }, t); if (de) tl.set(de, { opacity: 0 }, t); }
  };
  const caja = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.25 }, t1);
  };
  // título de sección: aparece desde 0, se va en t1
  const titulo = (id, t1) => {
    tl.fromTo(`#${id}-k`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.05);
    tl.fromTo(`#${id}-t`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 0.15);
    tl.to(`#${id}`, { opacity: 0, duration: 0.35, ease: "power1.in" }, t1);
    tl.set(`#${id}`, { display: "none" }, t1 + 0.36);
    M.sonido(0.1, "whoosh", { db: -10 });
  };
  return { pagina, capa, caja, titulo };
};

// v3 · ayudas: resaltado sutil, rótulo discreto, scroll suave de una captura (como la rueda del trackpad)
const V3 = (M) => {
  const { tl } = M;
  const resalte = (id, t0, t1) => {
    tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.45, ease: "power1.in" }, t1);
  };
  const rotulo = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.4 }, t1);
  };
  // scroll de la página: y lógico (positivo hacia abajo), con suavizado de inercia
  const scroll = (sel, t0, y, d) => tl.to(sel, { y: -y, duration: d, ease: "sine.inOut" }, t0);
  // zoom moderado y lento, centrado en un punto lógico de la pantalla (máx. ×1,5)
  const zoom = (t0, s, p, d = 1.4) => M.cam("cam", t0, Math.min(1.5, s), p, d);
  const plano = (t0, d = 1.4) => M.camReset("cam", t0, d);
  return { resalte, rotulo, scroll, zoom, plano };
};

Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const m = M.medir({ inp: ["#in-vacio", 0.3, 0.5], tt: ["#tb-tonos", 0.5, 0.5] }, { mostrar: ["#a-vs", "#tb-tonos"] });
  // «Pero tú no tienes una clínica que se llame Aura»
  W.resalte("#ha", w("aura") - 0.2, w("convertirla") - 0.3);
  // se mantiene el acercamiento leve (barra lateral y tarjetas enteras) y vuelve al plano antes de cambiar de app
  tl.set("#cam", { scale: 1.1, x: 0, y: 0 }, 0);   // sigue el encuadre con que terminó el paso 4
  W.plano(w("convertirla") - 0.75, 0.6);
  // «vamos a convertirla» → VS Code, con la carpeta marca-serena y el logo abierto
  const tV = w("convertirla") + 0.1;
  M.cambiarApp(tV, { menubar: "#mb-s", app: "#sf-app" }, { menubar: "#mb-v", app: "#a-vs" }, 0.3);
  W.rotulo("#rot", tV + 0.3, w("cambia") - 0.3);
  // «Le pedimos a Claude»: clic en la caja del prompt
  M.curIn("cur", w("pedimos") - 0.5, { x: m.inp.x + 260, y: m.inp.y - 120 });
  M.curTo("cur", w("pedimos") - 0.45, m.inp, 0.5);
  M.clic("cur", w("claude") - 0.05);
  M.fout("#cur", w("claude") + 0.25, 0.2);
  const t1 = w("cambia") - 0.05;
  M.off("#in-vacio", t1); M.on("#in-tx", t1);
  const s1 = document.querySelector("#tw-p1").textContent.length;
  const f1 = M.type("#tw-p1", t1, (w("tonos", 1, true) - t1) / s1);
  // «estos tonos»: la pestaña de los tonos
  tl.set("#tb-tonos", { display: "flex" }, w("estos"));
  M.clase("#tb-logo", w("estos"), "v-tab");
  M.clase("#tb-tonos", w("estos"), "v-tab on");
  M.off("#vi-logo", w("estos")); tl.set("#vi-tonos", { opacity: 1 }, w("estos"));
  M.sonido(w("estos"), "clic");
  // los dos adjuntos se completan solos (@)
  const f2 = M.type("#tw-p2", Math.max(f1 + 0.02, w("tonos", 1, true) - 0.05), 0.006);
  const t3 = Math.max(f2 + 0.02, w("donde") - 0.05);
  const s3 = document.querySelector("#tw-p3").textContent.length;
  M.type("#tw-p3", t3, (w("usar", 1, true) - 0.05 - t3) / s3);
  const tE = w("usar", 1, true) + 0.02;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u5", tE);
  // lo que cambia Claude, rápido y en orden, y el resumen en «Listo»
  const pasos = ["#r5", "#e51", "#e52", "#e53", "#w5", "#e54", "#b5"];
  pasos.forEach((p, k) => {
    const t = tE + 0.04 + k * 0.035;
    M.on(p, t); M.clase(p + "-d", t + 0.03, "dot ok"); M.on(p + "-r", t + 0.03);
  });
  M.respuesta("#x5", w("listo") - 0.05);
  // «El panel ya habla como tu spa»: Safari con el panel reconstruido
  const tS = w("ya") + 0.05;
  // (sin fromTo: #sf-app ya tuvo su propio cambio de app al principio)
  M.sonido(tS + 0.15, "cambiar_app");
  tl.set("#mb-v", { opacity: 0 }, tS); tl.set("#mb-s", { opacity: 1 }, tS);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tS);
  tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, tS);
  M.off("#c1", tS); tl.set("#c2", { opacity: 1 }, tS); M.off("#fv1", tS); M.on("#fv2", tS, "inline");
  W.resalte("#hs1", w("habla") + 0.05);
});
