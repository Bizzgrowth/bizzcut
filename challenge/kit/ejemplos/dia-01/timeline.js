// Día 1 · Tu stack IA — coreografía (v3).
// Las posiciones del cursor y de la cámara se miden del layout real antes de armar el timeline.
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

const SC = 1.25;

function build() {
  // ---------- medición (escenas visibles temporalmente) ----------
  const scenes = [...document.querySelectorAll(".scene")];
  const saved = scenes.map((s) => s.getAttribute("style"));
  scenes.forEach((s) => { s.style.display = "block"; s.style.visibility = "visible"; s.style.opacity = "1"; });
  const menuT = document.querySelector("#s5-m6");
  document.querySelector("#s5-tm").style.left =
    (menuT.getBoundingClientRect().left - menuT.closest(".screen").getBoundingClientRect().left) / SC + "px";
  {
    const f = document.querySelector("#v8-f-index"), sr = f.closest(".screen").getBoundingClientRect(), fr = f.getBoundingClientRect();
    const ctx = document.querySelector("#s8-ctx");
    ctx.style.left = (fr.left - sr.left) / SC + 60 + "px";
    ctx.style.top = (fr.top - sr.top) / SC + 14 + "px";
  }
  const P = (sel, ax = 0.5, ay = 0.5) => {
    const el = document.querySelector(sel);
    const r = el.getBoundingClientRect(), s = el.closest(".screen").getBoundingClientRect();
    return { x: (r.left - s.left + r.width * ax) / SC, y: (r.top - s.top + r.height * ay) / SC };
  };
  const pt = {
    vssBtn: P("#vss-btn"), dl: P("#sf4-dl"), pop: P("#s4-pop"), app: P("#s4-app"), apps: P("#s4-sb-2"),
    openBtn: P("#v5a-openfolder"), nf: P("#s5-nf"), nd: P("#s5-nd"), crear: P("#s5-crear"), abrir: P("#s5-abrir"),
    trust: P("#s5-trust"), yes: P("#s5-yes"), mTerm: P("#s5-m6"), newTerm: P("#s5-tm-i0"), term5: P("#v5b-term", 0.3, 0.2),
    term6a: P("#v6-term", 0.42, 0.12), term6b: P("#v6-term", 0.42, 0.5), term6L: P("#v6-term", 0, 0),
    term7: P("#v7-term", 0.32, 0.22), term7url: P("#v7-term", 0.4, 0.45), term7top: P("#v7-term", 0.2, 0.08),
    auth: P("#l-auth"), authorize: P("#l-authorize"), copy: P("#l-copy"),
    in8: P("#d-in", 0.4, 0.5), term8: P("#v8-term", 0.42, 0.35), file8: P("#v8-f-index"), ed8: P("#v8 .v-edc", 0.35, 0.3),
    wa: P("#s-wa"), reveal: P("#s8-ctx-i2", 0.3, 0.5), html8: P("#s8-html", 0.5, 0.35),
  };
  scenes.forEach((s, i) => (saved[i] === null ? s.removeAttribute("style") : s.setAttribute("style", saved[i])));

  // ---------- utilidades ----------
  const tl = gsap.timeline({ paused: true });
  const E = "power3.out";
  const fin = (sel, t, d = 0.3) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d }, t);
  const fout = (sel, t, d = 0.3) => tl.to(sel, { opacity: 0, duration: d }, t);
  const up = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.6, ease: E, ...extra }, t);
  const hide0 = (sels, t) => tl.set(sels, { opacity: 0 }, t);
  const on = (sel, t, disp = "block") => tl.set(sel, { display: disp }, t);
  const off = (sel, t) => tl.set(sel, { display: "none" }, t);
  const type = (sel, t, step = 0.045) => {
    const cs = document.querySelectorAll(sel + " .c");
    cs.forEach((c, i) => tl.set(c, { display: "inline" }, t + i * step + ((i * 7) % 5) * 0.006));
    return t + cs.length * step;
  };
  const curIn = (c, t, p) => tl.fromTo(`#${c}`, { x: p.x, y: p.y, opacity: 0 }, { x: p.x, y: p.y, opacity: 1, duration: 0.2 }, t);
  const curTo = (c, t, p, d = 0.7) => tl.to(`#${c}`, { x: p.x, y: p.y, duration: d, ease: "power2.inOut" }, t);
  const press = (c, t) => tl.to(`#${c}`, { scale: 0.86, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, t);
  const cam = (id, t, s, p, d = 0.9) => {
    let x = 960 - p.x * SC * s, y = 540 - p.y * SC * s;
    x = Math.min(0, Math.max(1920 - 1920 * s, x));
    y = Math.min(0, Math.max(1080 - 1080 * s, y));
    tl.to(`#${id}`, { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
  };
  const camL = (id, t, s, left, yc, d = 0.9) => {
    let x = 36 - left * SC * s, y = 540 - yc * SC * s;
    x = Math.min(0, Math.max(1920 - 1920 * s, x));
    y = Math.min(0, Math.max(1080 - 1080 * s, y));
    tl.to(`#${id}`, { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
  };
  const camReset = (id, t, d = 0.8) => tl.to(`#${id}`, { scale: 1, x: 0, y: 0, duration: d, ease: "power2.inOut" }, t);
  const spin = (sid, t0, t1) => {
    let k = 0;
    for (let t = t0; t < t1 - 0.01; t += 0.12, k++) {
      const g = `#${sid}-g${k % 6}`;
      tl.set(g, { opacity: 1 }, t);
      tl.set(g, { opacity: 0 }, t + 0.12);
    }
  };
  const blink = (id, t) => tl.to(`#${id}-e`, { scaleY: 0.1, transformOrigin: "50% 50%", duration: 0.07, yoyo: true, repeat: 1 }, t);
  const walk = (id, t0, t1, step = 0.14) => {
    const n = Math.max(1, Math.floor((t1 - t0) / step));
    tl.to(`#${id}-la`, { y: -0.6, duration: step, yoyo: true, repeat: n, ease: "none" }, t0);
    tl.to(`#${id}-lb`, { y: -0.6, duration: step, yoyo: true, repeat: n, ease: "none" }, t0 + step);
  };
  const bob = (id, t0, t1, amp = -5, step = 0.32) => {
    const n = Math.max(1, Math.floor((t1 - t0) / step));
    tl.to(`#${id}`, { y: amp, duration: step, yoyo: true, repeat: n % 2 ? n : n - 1, ease: "sine.inOut" }, t0);
  };

  // =============== 01 · HOOK (0–14) ===============
  hide0(["#h-q", "#h-a", "#h-a0", "#h-a1", "#h-a2", "#h-a3", "#h-slowf", "#h-lA", "#hB", "#h-lB", "#hf0-n", "#hf1-n", "#hf2-n", "#cur1", "#h-spin"], 0);
  hide0([...Array(9).keys()].map((i) => `#pa${i}`), 0);
  tl.set("#h-ph", { opacity: 0 }, 0.3);
  const tq = type("#h-type", 0.35, 0.034);
  tl.set("#h-type", { opacity: 0 }, tq + 0.2);
  tl.set("#h-ph", { opacity: 1 }, tq + 0.25);
  up("#h-q", tq + 0.2, { duration: 0.45 });
  fin("#h-a", tq + 0.7, 0.2);
  ["#h-a0", "#h-a1", "#h-a2", "#h-a3"].forEach((s, i) => fin(s, tq + 0.7 + i * 0.35, 0.25));
  document.querySelectorAll("#h-pileA .doc").forEach((d, i) => {
    tl.fromTo(d, { opacity: 0, scale: 0.6, rotation: 0 }, { opacity: 1, scale: 1, rotation: +d.dataset.r, duration: 0.35, ease: "back.out(2)" }, 3.9 + i * 0.04);
  });
  fin("#h-slowf", 3.9);
  curIn("cur1", 4.2, { x: 60, y: 250 });
  curTo("cur1", 4.4, { x: -214, y: 84 }, 0.6);
  press("cur1", 5.05);
  tl.to("#pa0", { x: 548, y: 40, rotation: 0, duration: 1.3, ease: "sine.inOut" }, 5.2);
  curTo("cur1", 5.2, { x: 334, y: 124 }, 1.3);
  tl.to("#pa0", { scale: 0.3, opacity: 0, duration: 0.25 }, 6.5);
  fout("#cur1", 6.6, 0.2);
  tl.to("#hA", { scale: 0.62, x: -480, opacity: 0.6, duration: 0.9, ease: "power2.inOut" }, 6.6);
  fin("#h-lA", 7.3);
  tl.set("#hB", { opacity: 1 }, 6.9);
  tl.fromTo("#h-cw", { y: -560 }, { y: 0, duration: 0.55, ease: "power2.in" }, 6.95);
  tl.to("#ck1", { scaleY: 0.82, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 1 }, 7.5);
  blink("ck1", 8.0);
  fin("#h-spin", 7.9, 0.2);
  spin("h-spin", 7.9, 11.0);
  off("#h-t1", 8.9);
  on("#h-t2", 8.9, "inline");
  walk("ck1", 8.9, 10.9);
  const FT = { PDF: 215, JPG: 480, MP4: 745 };
  document.querySelectorAll(".pileB .doc").forEach((d, i) => {
    tl.set(d, { rotation: +d.dataset.r }, 6.9);
    const kind = d.querySelector("b").textContent;
    const dx = FT[kind] - 512 - parseFloat(d.style.left), dy = 260 - parseFloat(d.style.top);
    tl.to(d, { x: dx, y: dy, rotation: 0, scale: 0.4, opacity: 0, duration: 0.42, ease: "power2.in" }, 9.0 + i * 0.2);
    const f = { PDF: "#hf0", JPG: "#hf1", MP4: "#hf2" }[kind];
    tl.to(f, { scale: 1.07, duration: 0.08, yoyo: true, repeat: 1 }, 9.42 + i * 0.2);
  });
  fout("#h-spin", 11.0, 0.2);
  ["#hf0-n", "#hf1-n", "#hf2-n"].forEach((s, i) => tl.fromTo(s, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, 11.0 + i * 0.08));
  tl.to("#h-cw", { y: -70, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, 11.2);
  up("#h-lB", 11.5);
  blink("ck1", 12.6);

  // =============== 02 · BIENVENIDA (14–21) ===============
  tl.fromTo("#s2-k", { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 14.3);
  tl.fromTo("#s2-t", { opacity: 0, scale: 0.95 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 14.5);
  tl.fromTo(".day", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.02 }, 15.0);
  tl.fromTo("#s2-cw", { opacity: 0, x: -80 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, 15.4);
  walk("ck2", 15.4, 15.9);
  tl.to("#s2-cw", { x: 117, duration: 0.5, ease: "none" }, 16.3);
  tl.to("#s2-cw", { y: -150, duration: 0.25, ease: "power2.out" }, 16.3);
  tl.to("#s2-cw", { y: -58, duration: 0.25, ease: "power2.in" }, 16.55);
  tl.to("#d1", { backgroundColor: "#d9653b", borderColor: "#d9653b", color: "#ffffff", duration: 0.2 }, 16.8);
  tl.to("#ck2", { scaleY: 0.82, transformOrigin: "50% 100%", duration: 0.08, yoyo: true, repeat: 1 }, 16.8);
  tl.to(".day:not(#d1)", { borderColor: "#cfdfd4", color: "#3f8f6b", duration: 0.2, stagger: 0.035 }, 17.4);
  blink("ck2", 18.6);
  fout("#s2-a", 20.5, 0.4);

  // =============== 03 · TU STACK (21–35) ===============
  hide0(["#g0", "#g1"], 21);
  up(["#c0", "#c1", "#c2", "#c3"], 21.3, { stagger: 0.7, duration: 0.7 });
  bob("ck3", 24.0, 34.0, -6, 0.4);
  blink("ck3", 25.5);
  blink("ck3", 30.2);
  up("#g0", 28.0);
  up("#g1", 28.6);
  fout("#s3-a", 34.5, 0.4);

  // =============== 04 · DESCARGA VS CODE (35–49) ===============
  hide0(["#s4-pop", "#s4-fapp", "#s4-mbf", "#sf4-dl", "#cur4"], 35);
  curIn("cur4", 35.2, { x: 1100, y: 640 });
  cam("cam4", 35.4, 1.5, pt.vssBtn, 1.0);
  curTo("cur4", 35.8, pt.vssBtn, 0.9);
  press("cur4", 36.9);
  tl.to("#vss-btn", { backgroundColor: "rgba(255,255,255,0.18)", duration: 0.1, yoyo: true, repeat: 1 }, 36.9);
  camReset("cam4", 37.3, 0.8);
  fin("#sf4-dl", 37.3, 0.2);
  tl.fromTo("#sf4-ring", { attr: { "stroke-dashoffset": 59.7 } }, { attr: { "stroke-dashoffset": 0 }, duration: 2.6, ease: "power1.inOut" }, 37.4);
  curTo("cur4", 37.6, pt.dl, 0.7);
  press("cur4", 38.4);
  fin("#s4-pop", 38.5, 0.2);
  cam("cam4", 38.5, 1.6, pt.pop, 0.8);
  tl.fromTo("#s4-bar", { scaleX: 0.45 }, { scaleX: 1, duration: 1.5, ease: "power1.inOut" }, 38.5);
  fout("#s4-pop", 40.3, 0.2);
  camReset("cam4", 40.3, 0.7);
  fin("#s4-mbf", 40.5, 0.01);
  fin("#s4-fapp", 40.5, 0.25);
  curTo("cur4", 40.7, pt.app, 0.8);
  press("cur4", 41.6);
  tl.set("#s4-app", { attr: { class: "fd-item sel" } }, 41.6);
  cam("cam4", 41.9, 1.3, { x: (pt.app.x + pt.apps.x) / 2, y: (pt.app.y + pt.apps.y) / 2 }, 0.8);
  tl.fromTo("#s4-ghost", { x: pt.app.x - 36, y: pt.app.y - 52, opacity: 0 }, { x: pt.app.x - 36, y: pt.app.y - 52, opacity: 0.7, duration: 0.1 }, 41.9);
  tl.to("#s4-ghost", { x: pt.apps.x - 36, y: pt.apps.y - 40, duration: 1.0, ease: "power2.inOut" }, 42.0);
  curTo("cur4", 42.0, pt.apps, 1.0);
  tl.set("#s4-sb-2", { attr: { class: "fs-i drop" } }, 42.9);
  fout("#s4-ghost", 43.1, 0.15);
  fout("#s4-app", 43.1, 0.15);
  tl.set("#s4-sb-2", { attr: { class: "fs-i" } }, 43.4);
  press("cur4", 43.9);
  tl.set("#s4-sb-2", { attr: { class: "fs-i on" } }, 43.95);
  tl.set("#s4-sb-5", { attr: { class: "fs-i" } }, 43.95);
  off("#s4-tt1", 43.95);
  on("#s4-tt2", 43.95, "inline");
  tl.set("#s4-app", { attr: { class: "fd-item" } }, 43.95);
  tl.to("#s4-app", { opacity: 1, duration: 0.2 }, 44.05);
  camReset("cam4", 44.3, 0.8);
  fout("#cur4", 45.2, 0.3);

  // =============== 05 · CARPETA + TERMINAL (49–65) ===============
  hide0(["#s5-a2", "#s5-dim", "#s5-open", "#s5-nd", "#s5-trust", "#s5-tm", "#cur5", "#s5-newrow"], 49);
  off("#v5b-panel", 49);
  curIn("cur5", 49.1, { x: 820, y: 520 });
  cam("cam5", 49.3, 1.6, pt.openBtn, 1.0);
  curTo("cur5", 49.6, pt.openBtn, 0.8);
  press("cur5", 50.5);
  tl.to("#v5a-openfolder", { backgroundColor: "#004b91", duration: 0.08, yoyo: true, repeat: 1 }, 50.5);
  camReset("cam5", 50.7, 0.7);
  fin("#s5-dim", 50.8, 0.2);
  tl.fromTo("#s5-open", { opacity: 0, y: -12 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 50.8);
  curTo("cur5", 51.3, pt.nf, 0.7);
  press("cur5", 52.1);
  tl.fromTo("#s5-nd", { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.25 }, 52.2);
  cam("cam5", 52.3, 1.7, pt.nd, 0.8);
  off("#s5-ph", 52.9);
  type("#s5-name", 52.9, 0.075);
  curTo("cur5", 53.9, pt.crear, 0.5);
  press("cur5", 54.5);
  fout("#s5-nd", 54.6, 0.15);
  tl.set("#s5-newrow", { opacity: 1, attr: { class: "op-r sel" } }, 54.7);
  camReset("cam5", 54.7, 0.6);
  curTo("cur5", 55.0, pt.abrir, 0.6);
  press("cur5", 55.7);
  fout("#s5-open", 55.8, 0.15);
  tl.set("#s5-a2", { opacity: 1 }, 55.9);
  tl.fromTo("#s5-trust", { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 56.0);
  cam("cam5", 56.1, 1.4, pt.trust, 0.8);
  curTo("cur5", 56.4, pt.yes, 0.7);
  press("cur5", 57.3);
  fout("#s5-trust", 57.4, 0.15);
  fout("#s5-dim", 57.4, 0.15);
  camReset("cam5", 57.5, 0.6);
  curTo("cur5", 58.0, pt.mTerm, 0.8);
  cam("cam5", 58.0, 1.7, { x: pt.mTerm.x + 60, y: pt.mTerm.y + 60 }, 0.8);
  press("cur5", 58.9);
  tl.set("#s5-m6", { attr: { class: "mi act" } }, 58.95);
  tl.set("#s5-tm", { opacity: 1 }, 58.95);
  curTo("cur5", 59.2, pt.newTerm, 0.4);
  tl.set("#s5-tm-i0", { backgroundColor: "#0a7aff", color: "#ffffff" }, 59.6);
  press("cur5", 59.7);
  tl.set("#s5-tm", { opacity: 0 }, 59.85);
  tl.set("#s5-m6", { attr: { class: "mi" } }, 59.85);
  on("#v5b-panel", 60.0, "flex");
  cam("cam5", 60.1, 1.5, pt.term5, 0.9);
  fout("#cur5", 60.3, 0.3);

  // =============== 06 · INSTALAR CLAUDE CODE (65–83) ===============
  hide0(["#os0", "#os1", "#os2"], 65);
  off("#i-c1", 65); off("#i-c2", 65);
  up("#s6-a .h2", 65.3);
  up(["#os0", "#os1", "#os2"], 65.7, { stagger: 0.2 });
  tl.fromTo("#os0", { scale: 1 }, { scale: 1.02, duration: 0.35, yoyo: true, repeat: 1 }, 67.0);
  fout("#s6-p", 69.8, 0.5);
  camL("cam6", 70.2, 1.6, pt.term6L.x, pt.term6a.y, 1.0);
  on("#i-c1", 71.2, "inline");
  off("#i-k1", 72.0);
  on("#i-o0", 72.1);
  on("#i-o1", 72.6);
  on("#i-o2", 73.3);
  on("#i-o3", 74.5);
  on("#i-o4", 75.6);
  camL("cam6", 75.6, 1.3, pt.term6L.x, pt.term6b.y, 1.0);
  on("#i-p2", 77.6);
  on("#i-c2", 78.2, "inline");
  off("#i-k2", 79.0);
  on("#i-p3", 79.1);

  // =============== 07 · LOGIN (83–106) ===============
  hide0(["#s7-mbs", "#s7-sf", "#l-codecard", "#l-cp2", "#cur7"], 83);
  off("#l-code", 83);
  cam("cam7", 83.1, 1.35, pt.term7, 0.9);
  const tc = type("#l-cl", 83.8, 0.1);
  off("#l-k0", tc + 0.3);
  off("#l-p0", tc + 0.4);
  on("#l-s1", tc + 0.4, "flex");
  off("#l-s1", 86.0); on("#l-s2", 86.0, "flex");
  off("#l-s2", 86.9); on("#l-s3", 86.9, "flex");
  off("#l-s3", 88.0); on("#l-s4", 88.0, "flex");
  cam("cam7", 88.0, 1.35, pt.term7url, 0.6);
  tl.set("#s7-mbc", { opacity: 0 }, 88.9);
  tl.set("#s7-mbs", { opacity: 1 }, 88.9);
  tl.fromTo("#s7-sf", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 88.9);
  camReset("cam7", 88.9, 0.5);
  curIn("cur7", 89.3, { x: 1050, y: 640 });
  cam("cam7", 89.4, 1.5, pt.auth, 0.9);
  curTo("cur7", 89.6, pt.authorize, 0.8);
  press("cur7", 90.6);
  tl.to("#l-authorize", { backgroundColor: "#3d3a36", duration: 0.08, yoyo: true, repeat: 1 }, 90.6);
  fout("#l-auth", 90.9, 0.15);
  off("#dom1", 90.95); on("#dom2", 90.95, "inline");
  fin("#l-codecard", 91.0, 0.2);
  curTo("cur7", 91.4, pt.copy, 0.6);
  press("cur7", 92.2);
  tl.set("#l-cp1", { opacity: 0 }, 92.25);
  tl.set("#l-cp2", { opacity: 1 }, 92.25);
  fout("#cur7", 93.0, 0.2);
  tl.to("#s7-sf", { opacity: 0, y: 14, duration: 0.3 }, 93.1);
  tl.set("#s7-mbs", { opacity: 0 }, 93.3);
  tl.set("#s7-mbc", { opacity: 1 }, 93.3);
  cam("cam7", 93.2, 1.35, pt.term7url, 0.7);
  on("#l-code", 94.1, "inline");
  on("#l-ok", 94.9);
  off("#l-s4", 96.0); on("#l-s5", 96.0, "flex");
  cam("cam7", 96.0, 1.35, pt.term7, 0.6);
  off("#l-s5", 97.4); on("#l-s6", 97.4, "flex");
  off("#l-s6", 99.2); on("#l-s7", 99.2, "flex");
  camReset("cam7", 99.2, 0.7);
  cam("cam7", 100.2, 1.45, pt.term7top, 1.0);

  // =============== 08 · DEMO (106–129) ===============
  hide0(["#v8-code", "#v8 .v-tabs", "#v8-f-index", "#s8-mbs", "#s8-sf", "#cur8", "#s8-ctx", "#s8-mbf", "#s8-fd"], 106);
  cam("cam8", 106.2, 1.45, pt.in8, 0.9);
  const ta = type("#d-ask", 106.7, 0.03);
  off("#d-ask", ta + 0.3);
  on("#d-u", ta + 0.3);
  on("#d-spin", ta + 0.35);
  spin("d-sp", ta + 0.35, ta + 2.3);
  cam("cam8", ta + 0.4, 1.35, pt.term8, 0.8);
  on("#d-sp0", ta + 1.6); on("#d-r0", ta + 1.6);
  on("#d-sp1", ta + 2.3); on("#d-r1", ta + 2.3);
  off("#d-spin", ta + 2.4);
  on("#d-perm", ta + 2.5);
  const tp = ta + 4.0;
  off("#d-perm", tp);
  tl.set("#d-dot", { color: "#2c7a39" }, tp);
  on("#d-r2", tp);
  fin("#v8-f-index", tp + 0.1, 0.2);
  on("#d-spin", tp + 0.1);
  spin("d-sp", tp + 0.1, tp + 1.1);
  off("#d-spin", tp + 1.1);
  on("#d-sp2", tp + 1.2); on("#d-r3", tp + 1.2); on("#d-r4", tp + 1.2);
  camReset("cam8", tp + 1.8, 0.7);
  curIn("cur8", tp + 2.0, { x: 700, y: 420 });
  curTo("cur8", tp + 2.1, pt.file8, 0.7);
  press("cur8", tp + 2.9);
  tl.set("#v8-f-index", { attr: { class: "ex-f sel" } }, tp + 2.95);
  tl.set("#v8-wm", { opacity: 0 }, tp + 3.0);
  tl.set(["#v8-code", "#v8 .v-tabs"], { opacity: 1 }, tp + 3.0);
  cam("cam8", tp + 3.2, 1.35, pt.ed8, 0.9);
  // abrir index.html en el navegador: clic derecho → Reveal in Finder → doble clic
  const tr = tp + 4.6;
  camReset("cam8", tr, 0.7);
  curTo("cur8", tr + 0.1, { x: pt.file8.x + 10, y: pt.file8.y }, 0.6);
  press("cur8", tr + 0.8);
  tl.set("#s8-ctx", { opacity: 1 }, tr + 0.85);
  cam("cam8", tr + 0.85, 1.6, pt.reveal, 0.6);
  curTo("cur8", tr + 1.1, pt.reveal, 0.45);
  tl.set("#s8-ctx-i2", { backgroundColor: "#0a7aff", color: "#ffffff" }, tr + 1.6);
  press("cur8", tr + 1.7);
  tl.set("#s8-ctx", { opacity: 0 }, tr + 1.85);
  const tf = tr + 2.0;
  tl.set("#s8-mbc", { opacity: 0 }, tf);
  tl.set("#s8-mbf", { opacity: 1 }, tf);
  tl.fromTo("#s8-fd", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.3, ease: E }, tf);
  tl.set("#s8-html", { attr: { class: "fd-item sel" } }, tf);
  cam("cam8", tf + 0.1, 1.5, pt.html8, 0.7);
  curTo("cur8", tf + 0.3, pt.html8, 0.6);
  press("cur8", tf + 1.0);
  press("cur8", tf + 1.2);
  const ts = tf + 1.6;
  tl.set("#s8-mbf", { opacity: 0 }, ts);
  tl.set("#s8-mbs", { opacity: 1 }, ts);
  fout("#cur8", ts - 0.1, 0.1);
  tl.set("#s8-mbs", { opacity: 1 }, ts);
  tl.fromTo("#s8-sf", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, ts);
  camReset("cam8", ts, 0.5);
  curIn("cur8", ts + 0.6, { x: 1100, y: 700 });
  curTo("cur8", ts + 0.8, pt.wa, 0.9);
  tl.to("#s-wa", { scale: 1.04, duration: 0.2 }, ts + 1.7);
  tl.to("#site", { y: -250, duration: 1.4, ease: "power2.inOut" }, ts + 2.6);
  tl.to("#cur8", { y: pt.wa.y - 120, duration: 1.4, ease: "power2.inOut" }, ts + 2.6);
  tl.to("#s-wa", { scale: 1, duration: 0.2 }, ts + 2.6);

  // =============== 09 · RETO + DÍA 2 (129–139) ===============
  hide0(["#s9-b"], 129);
  up("#s9-a .kicker", 129.3);
  up(["#t0", "#t1", "#t2"], 129.6, { stagger: 0.18 });
  fin("#s9-cw", 130.1);
  [0, 1, 2].forEach((i) => {
    const t = 130.9 + i * 0.9;
    tl.to("#s9-cw", { y: -46, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t - 0.2);
    tl.fromTo(`#f${i}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }, t);
  });
  blink("ck9", 133.4);
  fout("#s9-a", 134.4, 0.35);
  tl.set("#s9-b", { opacity: 1 }, 134.8);
  up("#s9-b .kicker", 134.85);
  tl.fromTo("#s9-l1", { opacity: 0, scale: 0.93 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 135.2);
  up("#s9-l2", 135.8);

  window.__timelines["main"] = tl;
  tl.seek(0);
}

document.fonts.ready.then(build);
