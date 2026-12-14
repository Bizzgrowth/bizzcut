// HOOK v4 — sigue la narración de Dayanne:
// 0–4  "¿Cuántas veces has abierto Claude… has pedido algo,"
// 4–7.5 "has copiado la respuesta y la has pegado en otro lado…"
// 7.5–11 "…veinte veces al día?"
// 11–14 "Eso no es trabajar con IA. Eso es usarla como un buscador con esteroides."
// 14–19 "…un entorno donde la IA no solo responde: ejecuta."
// 19–22 "Y eso es lo que vamos a montar hoy."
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

function build() {
  const R = document.getElementById("root").getBoundingClientRect();
  const P = (sel, ax = 0.5, ay = 0.5) => {
    const r = document.querySelector(sel).getBoundingClientRect();
    return { x: r.left - R.left + r.width * ax, y: r.top - R.top + r.height * ay };
  };
  const pt = { copy: P("#h-copy"), body: P("#mw-body", 0.08, 0.12) };
  // posición de "copy" tras correr la ventana del chat (x -330, escala .86 alrededor del centro)
  const chatC = P("#chatwin");

  const tl = gsap.timeline({ paused: true });
  const E = "power3.out";
  const fin = (sel, t, d = 0.3) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d }, t);
  const fout = (sel, t, d = 0.35) => tl.to(sel, { opacity: 0, duration: d }, t);
  const up = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.55, ease: E, ...extra }, t);
  const on = (sel, t, disp = "block") => tl.set(sel, { display: disp }, t);
  const off = (sel, t) => tl.set(sel, { display: "none" }, t);
  const type = (sel, t, step) => {
    const cs = document.querySelectorAll(sel + " .c");
    cs.forEach((c, i) => tl.set(c, { display: "inline" }, t + i * step + ((i * 7) % 5) * 0.005));
    return t + cs.length * step;
  };
  const curTo = (t, p, d = 0.7) => tl.to("#hc", { x: p.x, y: p.y, duration: d, ease: "power2.inOut" }, t);
  const press = (t) => tl.to("#hc", { scale: 0.85, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, t);
  const blink = (t) => tl.to("#ck1-e", { scaleY: 0.1, transformOrigin: "50% 50%", duration: 0.07, yoyo: true, repeat: 1 }, t);
  const walk = (t0, t1, step = 0.14) => {
    const n = Math.max(1, Math.floor((t1 - t0) / step));
    tl.to("#ck1-la", { y: -0.6, duration: step, yoyo: true, repeat: n, ease: "none" }, t0);
    tl.to("#ck1-lb", { y: -0.6, duration: step, yoyo: true, repeat: n, ease: "none" }, t0 + step);
  };

  tl.set(["#h-q", "#h-a", "#mailwin", "#mail1", "#mail2", "#cnt", "#search", "#h-lA", "#hB", "#h-spin", "#stackt", "#hc",
    "#mw-paste", "#mw-caret", "#hf0-n", "#hf1-n", "#hf2-n", "#h-lB", "#sr0", "#sr1", "#sr2"], { opacity: 0 }, 0);
  off("#h-cp2", 0);

  // ---- pedir algo
  tl.set("#h-ph", { opacity: 0 }, 0.35);
  const tq = type("#h-type", 0.4, 0.032);
  tl.set("#h-type", { opacity: 0 }, tq + 0.15);
  tl.set("#h-ph", { opacity: 1 }, tq + 0.2);
  up("#h-q", tq + 0.15, { duration: 0.4 });
  fin("#h-a", tq + 0.6, 0.15);
  [0, 1, 2, 3].forEach((i) => fin(`#h-a${i}`, tq + 0.6 + i * 0.28, 0.2));
  tl.set("#h-copy", { opacity: 0 }, 0);
  fin("#h-copy", tq + 1.8, 0.2);

  // ---- copiar y pegar en otro lado
  tl.fromTo("#hc", { x: 1480, y: 960, opacity: 0 }, { x: 1480, y: 960, opacity: 1, duration: 0.2 }, 3.7);
  curTo(3.9, pt.copy, 0.75);
  press(4.75);
  off("#h-cp1", 4.8);
  on("#h-cp2", 4.8, "inline");
  tl.to("#h-copy", { borderColor: "#3f8f6b", color: "#3f8f6b", duration: 0.15 }, 4.8);
  tl.to("#chatwin", { x: -330, scale: 0.86, duration: 0.75, ease: "power2.inOut" }, 5.3);
  tl.fromTo("#mailwin", { opacity: 0, x: 420 }, { opacity: 1, x: 0, duration: 0.75, ease: "power2.inOut" }, 5.3);
  curTo(5.5, pt.body, 0.75);
  press(6.3);
  tl.set("#mw-caret", { opacity: 1 }, 6.35);
  tl.set("#mw-caret", { opacity: 0 }, 6.75);
  fin("#mw-paste", 6.75, 0.15);
  fout("#hc", 7.3, 0.2);

  // ---- veinte veces al día
  tl.fromTo("#cnt", { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 7.6);
  let tc = 7.6, gap = 0.36;
  for (let k = 1; k <= 20; k++) {
    tl.set(`#n${k}`, { opacity: 1 }, tc);
    if (k > 1) tl.set(`#n${k - 1}`, { opacity: 0 }, tc);
    tc += gap;
    gap = Math.max(0.075, gap * 0.86);
  }
  const ghostX0 = chatC.x - 330 - 210, ghostY0 = 330;
  let tg = 7.9;
  [0.5, 0.42, 0.36, 0.3, 0.26, 0.22, 0.2].forEach((g, i) => {
    tl.fromTo(`#gh${i}`, { x: ghostX0 - 520, y: ghostY0 - 300, opacity: 0, scale: 1 },
      { x: ghostX0 - 520, y: ghostY0 - 300, opacity: 1, duration: 0.08 }, tg);
    tl.to(`#gh${i}`, { x: 1080 - 520, y: 400 - 300, scale: 0.7, opacity: 0, duration: 0.42, ease: "power2.in" }, tg + 0.08);
    tg += g;
  });
  fin("#mail1", 8.7, 0.2);
  fin("#mail2", 9.5, 0.2);

  // ---- buscador con esteroides
  tl.to(["#chatwin", "#mailwin", "#mail1", "#mail2", "#cnt"], { opacity: 0, duration: 0.4 }, 10.9);
  tl.fromTo("#search", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, 11.3);
  tl.fromTo("#s-bolt", { scale: 0, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.45, ease: "back.out(3)" }, 12.1);
  tl.to("#search", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 12.5);
  tl.to("#search", { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 12.95);

  // ---- responde vs ejecuta
  tl.to("#search", { x: -480, scale: 0.6, opacity: 0.55, duration: 0.8, ease: "power2.inOut" }, 14.0);
  up("#h-lA", 14.6);
  tl.set("#hB", { opacity: 1 }, 14.2);
  tl.fromTo("#h-cw", { y: -560 }, { y: 0, duration: 0.55, ease: "power2.in" }, 14.25);
  tl.to("#ck1", { scaleY: 0.82, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 1 }, 14.8);
  fin("#h-spin", 15.1, 0.2);
  let k = 0;
  for (let t = 15.1; t < 17.9; t += 0.12, k++) {
    tl.set(`#h-spin-g${k % 6}`, { opacity: 1 }, t);
    tl.set(`#h-spin-g${k % 6}`, { opacity: 0 }, t + 0.12);
  }
  off("#h-t1", 15.9);
  on("#h-t2", 15.9, "inline");
  walk(15.9, 17.7);
  blink(15.4);
  const FT = { PDF: 215, JPG: 480, MP4: 745 };
  document.querySelectorAll(".pileB .doc").forEach((d, i) => {
    tl.set(d, { rotation: +d.dataset.r }, 0);
    const kind = d.querySelector("b").textContent;
    const dx = FT[kind] - 512 - parseFloat(d.style.left), dy = 260 - parseFloat(d.style.top);
    tl.to(d, { x: dx, y: dy, rotation: 0, scale: 0.4, opacity: 0, duration: 0.4, ease: "power2.in" }, 16.0 + i * 0.18);
    const f = { PDF: "#hf0", JPG: "#hf1", MP4: "#hf2" }[kind];
    tl.to(f, { scale: 1.07, duration: 0.08, yoyo: true, repeat: 1 }, 16.4 + i * 0.18);
  });
  fout("#h-spin", 17.9, 0.2);
  ["#hf0-n", "#hf1-n", "#hf2-n"].forEach((s, i) => tl.fromTo(s, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, 17.9 + i * 0.08));
  tl.to("#h-cw", { y: -70, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, 18.1);
  up("#h-lB", 18.3);

  // ---- eso es lo que vamos a montar hoy
  tl.to(["#search", "#h-lA", "#h-lB", "#h-folders"], { opacity: 0, duration: 0.4 }, 19.3);
  tl.to("#h-cw", { x: -480, y: 380, duration: 1.0, ease: "power2.inOut" }, 19.4);
  walk(19.4, 20.4);
  ["#sr0", "#sr1", "#sr2"].forEach((s, i) => tl.fromTo(s, { opacity: 0, y: 40, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(2)" }, 19.9 + i * 0.16));
  up("#stackt", 20.6);
  blink(21.1);
  tl.to("#h-cw", { y: 340, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, 21.3);

  window.__timelines["hook"] = tl;
  tl.seek(0);
}

document.fonts.ready.then(build);
