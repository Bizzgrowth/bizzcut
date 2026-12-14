// Instalar VS Code en Mac: Safari → Descargas → Mostrar en Finder → arrastrar a Aplicaciones → abrir → aviso de macOS → VS Code.
const SC = 1.25;

function build() {
  const P = (sel, ax = 0.5, ay = 0.5) => {
    const el = document.querySelector(sel);
    const r = el.getBoundingClientRect(), s = el.closest(".screen").getBoundingClientRect();
    return { x: (r.left - s.left + r.width * ax) / SC, y: (r.top - s.top + r.height * ay) / SC };
  };
  // la vista de lista de Aplicaciones está oculta: se mide mostrándola un instante
  const apps = document.querySelector("#fv-apps");
  apps.style.display = "block";
  const pt = {
    btn: P("#vss-btn"), dl: P("#sf-dl"), pop: P("#pop"), find: P("#pop-find"), app: P("#fi-app"), appsSb: P("#fi-sb-2"),
    row: P("#row-vsc", 0.2, 0.5), gk: P("#gk"), open: P("#gk-open"),
  };
  apps.style.display = "";

  const tl = gsap.timeline({ paused: true });
  const E = "power3.out";
  const fin = (sel, t, d = 0.3) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d }, t);
  const fout = (sel, t, d = 0.3) => tl.to(sel, { opacity: 0, duration: d }, t);
  const on = (sel, t, disp = "block") => tl.set(sel, { display: disp }, t);
  const off = (sel, t) => tl.set(sel, { display: "none" }, t);
  const curTo = (t, p, d = 0.7) => tl.to("#cur", { x: p.x, y: p.y, duration: d, ease: "power2.inOut" }, t);
  const press = (t) => tl.to("#cur", { scale: 0.86, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, t);
  const cam = (t, s, p, d = 0.9) => {
    let x = 960 - p.x * SC * s, y = 540 - p.y * SC * s;
    x = Math.min(0, Math.max(1920 - 1920 * s, x));
    y = Math.min(0, Math.max(1080 - 1080 * s, y));
    tl.to("#cam", { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
  };
  const camReset = (t, d = 0.8) => tl.to("#cam", { scale: 1, x: 0, y: 0, duration: d, ease: "power2.inOut" }, t);

  tl.set(["#pop", "#mb2", "#app2", "#ghost", "#dim", "#gk", "#mb3", "#app3", "#sf-dl"], { opacity: 0 }, 0);

  // 1 · Descargar desde Safari
  tl.fromTo("#cur", { x: 1100, y: 640, opacity: 0 }, { x: 1100, y: 640, opacity: 1, duration: 0.2 }, 0.2);
  cam(0.4, 1.5, pt.btn, 1.0);
  curTo(0.7, pt.btn, 0.9);
  press(1.7);
  tl.to("#vss-btn", { backgroundColor: "rgba(255,255,255,0.18)", duration: 0.1, yoyo: true, repeat: 1 }, 1.7);
  camReset(2.0, 0.7);
  fin("#sf-dl", 2.1, 0.2);
  tl.fromTo("#sf-ring", { attr: { "stroke-dashoffset": 59.7 } }, { attr: { "stroke-dashoffset": 0 }, duration: 2.4, ease: "power1.inOut" }, 2.2);
  curTo(2.4, pt.dl, 0.7);
  press(3.2);
  fin("#pop", 3.3, 0.2);
  cam(3.3, 1.7, pt.pop, 0.8);
  tl.fromTo("#pop-bar", { scaleX: 0.4 }, { scaleX: 1, duration: 1.3, ease: "power1.inOut" }, 3.3);
  off("#pop-s1", 4.65);
  on("#pop-s2", 4.65);
  fout("#pop-barw", 4.6, 0.15);
  // 2 · Mostrar en Finder
  curTo(4.7, pt.find, 0.5);
  press(5.35);
  tl.set("#mb1", { opacity: 0 }, 5.6);
  tl.set("#mb2", { opacity: 1 }, 5.6);
  fout("#pop", 5.55, 0.1);
  tl.fromTo("#app2", { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.3, ease: E }, 5.6);
  tl.set("#fi-app", { attr: { class: "fd-item sel" } }, 5.6);
  camReset(5.6, 0.6);
  // 3 · Arrastrar a Aplicaciones
  cam(6.3, 1.4, { x: (pt.app.x + pt.appsSb.x) / 2, y: (pt.app.y + pt.appsSb.y) / 2 }, 0.8);
  curTo(6.3, pt.app, 0.8);
  press(7.15);
  tl.fromTo("#ghost", { x: pt.app.x - 36, y: pt.app.y - 52, opacity: 0 }, { x: pt.app.x - 36, y: pt.app.y - 52, opacity: 0.75, duration: 0.1 }, 7.3);
  tl.to("#ghost", { x: pt.appsSb.x - 36, y: pt.appsSb.y - 40, duration: 1.0, ease: "power2.inOut" }, 7.4);
  curTo(7.4, pt.appsSb, 1.0);
  tl.set("#fi-sb-2", { attr: { class: "fs-i drop" } }, 8.3);
  fout("#ghost", 8.55, 0.15);
  fout("#fi-app", 8.55, 0.2);
  tl.set("#fi-sb-2", { attr: { class: "fs-i" } }, 8.8);
  // 4 · Abrir Aplicaciones y la app
  press(9.2);
  tl.set("#fi-sb-2", { attr: { class: "fs-i on" } }, 9.25);
  tl.set("#fi-sb-5", { attr: { class: "fs-i" } }, 9.25);
  off("#f-t1", 9.25); on("#f-t2", 9.25, "inline");
  off("#fv-dl", 9.25); on("#fv-apps", 9.25);
  cam(9.6, 1.5, pt.row, 0.8);
  curTo(9.7, pt.row, 0.8);
  press(10.6);
  tl.set("#row-vsc", { attr: { class: "ls-r sel" } }, 10.65);
  press(10.85);
  fin("#dim", 11.2, 0.2);
  tl.fromTo("#gk", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.25, ease: E }, 11.2);
  cam(11.2, 1.7, pt.gk, 0.8);
  curTo(11.8, pt.open, 0.7);
  press(12.7);
  tl.to("#gk-open", { backgroundColor: "#0060d6", duration: 0.08 }, 12.7);
  fout("#gk", 12.85, 0.15);
  fout("#dim", 12.85, 0.15);
  // 5 · VS Code abierto
  tl.set("#mb2", { opacity: 0 }, 13.1);
  tl.set("#mb3", { opacity: 1 }, 13.1);
  tl.fromTo("#app3", { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.45, ease: E }, 13.1);
  camReset(13.1, 0.8);
  fout("#cur", 13.6, 0.3);

  window.__timelines["install"] = tl;
  tl.seek(0);
}

document.fonts.ready.then(build);
