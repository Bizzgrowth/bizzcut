Escena((M) => {
  const C = "#p6-in", H = "h6";
  // ---------- «se convierte en el tutorial»: lo grabado se encoge al recuadro de la esquina ----------
  const BX = { left: 676, top: 1096, w: 212, h: 212 }, sc = 0.33;
  M.tl.set("#box6", { left: 0, top: 0, width: 1080, height: 1920, borderRadius: 0, boxShadow: "0 0 0 0px #fff8ee" }, 0);
  M.tl.set("#box6-in", { scale: 1, x: 0, y: 0 }, 0);
  const t0 = B.convierte - 0.1, dT = 0.85;
  M.tl.to("#uc6", { opacity: 0, duration: 0.25 }, t0 - 0.1);
  M.tl.to("#box6", { left: BX.left, top: BX.top, width: BX.w, height: BX.h, borderRadius: 34, boxShadow: "0 0 0 6px #fff8ee, 0 18px 40px rgba(70,35,10,.35)", duration: dT, ease: "power3.inOut" }, t0);
  M.tl.to("#box6-in", { scale: sc, x: BX.w / 2 - 540 * sc, y: BX.h / 2 + 18 - 700 * sc, duration: dT, ease: "power3.inOut" }, t0);
  M.tl.set("#box6", { backgroundColor: "rgba(0,0,0,0)" }, t0 + dT);
  M.tl.fromTo("#p6", { opacity: 0, y: 70, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "power3.out" }, t0 + 0.35);
  // Arturo sigue explicando en su recuadro
  H_.setCam(M, "pz", { s: 1.0 });
  H_.respira(M, "pc", DUR); H_.parpadeos(M, "pc", 0.6, DUR);
  // la boca solo se mueve con SU frase citada («lo que entra», «lo que sale», «lo que te queda»), no con el narrador
  let dentro = false;
  const suyas = PALS.filter((p) => { if (p.w.startsWith("«")) dentro = true; const r = dentro; if (p.w.includes("»")) dentro = false; return r; });
  H_.boca(M, "pc", "sonrisa", 0);
  suyas.forEach((p) => H_.habla(M, "pc", p.t0, Math.max(p.t0 + 0.12, p.t1 + 0.04), "sonrisa"));
  H_.hojas(M, "#pz-planta .hoja", DUR);
  // ---------- «lo que entra»: la columna se llena (la selección baja celda por celda, como al teclear + Enter) ----------
  const ENTRA = [120, 60, 40, 48, 90, 12];
  H_.sel(M, H, "B2", B.entra - 0.25, 0.2);
  M.tl.fromTo(`#${H}-B1`, { backgroundColor: "#fdf2e3" }, { backgroundColor: "#ffd9a8", duration: 0.2, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false }, B.entra);
  for (let k = 0; k < 6; k++) {
    const t = B.entra + k * 0.2;
    M.tl.fromTo(`#${H}-B${k + 2} .v`, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.14, ease: "power2.out", immediateRender: false }, t);
    H_.sel(M, H, `B${k + 3 > 7 ? 7 : k + 3}`, t + 0.12);
  }
  // ---------- «lo que sale» ----------
  H_.sel(M, H, "C2", B.sale - 0.2, 0.2);
  M.tl.fromTo(`#${H}-C1`, { backgroundColor: "#fdf2e3" }, { backgroundColor: "#ffd9a8", duration: 0.2, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false }, B.sale);
  for (let k = 0; k < 6; k++) {
    const t = B.sale + k * 0.12;
    M.tl.fromTo(`#${H}-C${k + 2} .v`, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.12, ease: "power2.out", immediateRender: false }, t);
    if (k < 5) H_.sel(M, H, `C${k + 3}`, t + 0.08);
  }
  // ---------- «y aparecen las fórmulas»: clic en D2, se escribe =B2-C2, Enter y se arrastra hacia abajo ----------
  const pD2 = H_.pCelda(H, "D2", C), pB = H_.pCelda(H, "B5", C, 0.6, 0.6);
  const asa0 = H_.LP(`#${H}-D2`, C, 1, 1), asa1 = H_.LP(`#${H}-D7`, C, 1, 1);
  M.curIn("p6-cur", B.sale - 0.3, { x: pB.x + 40, y: pB.y + 60 });
  M.curTo("p6-cur", B.clicD2 - 0.45, pD2, 0.45);
  M.clic("p6-cur", B.clicD2);
  H_.sel(M, H, "D2", B.clicD2 + 0.03);
  // la fórmula: en la barra (se teclea) y en la celda, con las referencias de colores
  document.getElementById(`${H}-ft`).innerHTML = "=B2-C2".split("").map((c) => `<span class="c">${c}</span>`).join("");
  const fin = M.type(`#${H}-ft`, B.tipo, 0.065, { cursor: false });
  M.tl.set(`#${H}-fk`, { opacity: 1 }, B.tipo);
  M.tl.set(`#${H}-D2 .f`, { display: "block", clipPath: "inset(0 100% 0 0)" }, B.tipo);
  M.tl.to(`#${H}-D2 .f`, { clipPath: "inset(0 0% 0 0)", duration: fin - B.tipo, ease: "steps(6)" }, B.tipo);
  const cb = H_.caja(H, "B2"), cc = H_.caja(H, "C2");
  M.tl.set(`#${H}-rb`, { ...cb, opacity: 0 }, 0); M.tl.set(`#${H}-rc`, { ...cc, opacity: 0 }, 0);
  M.tl.set(`#${H}-rb`, { opacity: 1 }, B.tipo + 0.13);
  M.tl.set(`#${H}-rc`, { opacity: 1 }, B.tipo + 0.33);
  // Enter: aparece el resultado
  M.tl.set([`#${H}-rb`, `#${H}-rc`, `#${H}-fk`], { opacity: 0 }, B.enter);
  M.tl.set(`#${H}-D2 .f`, { display: "none" }, B.enter);
  M.tl.fromTo(`#${H}-D2 .v`, { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, B.enter);
  // arrastrar el agarrador hasta D7
  M.curTo("p6-cur", B.enter + 0.05, { x: asa0.x + 1, y: asa0.y + 1 }, 0.22);
  M.clic("p6-cur", B.arr0 - 0.02);
  const cD = H_.caja(H, "D2:D7");
  M.tl.set(`#${H}-fb`, { left: cD.left, top: cD.top, width: cD.width, height: H_.caja(H, "D2").height, opacity: 1 }, B.arr0);
  M.tl.to(`#${H}-fb`, { height: cD.height, duration: B.arr1 - B.arr0, ease: "power2.inOut" }, B.arr0);
  M.curTo("p6-cur", B.arr0, { x: asa1.x + 1, y: asa1.y + 1 }, B.arr1 - B.arr0);
  M.tl.set(`#${H}-fb`, { opacity: 0 }, B.arr1 + 0.02);
  H_.sel(M, H, "D2:D7", B.arr1 + 0.02);
  for (let k = 3; k <= 7; k++) M.tl.fromTo(`#${H}-D${k} .v`, { opacity: 0 }, { opacity: 1, duration: 0.1, immediateRender: false }, B.arr1 + 0.04 + (k - 3) * 0.03);
  M.curTo("p6-cur", B.arr1 + 0.3, { x: asa1.x + 60, y: asa1.y + 40 }, 0.4);
  // ---------- «lo que te queda»: la fila del total ----------
  ["A8", "B8", "C8", "D8"].forEach((c) => M.tl.set(`#${H}-${c} .v`, { opacity: 0 }, 0));
  const pD8 = H_.pCelda(H, "D8", C);
  M.curTo("p6-cur", B.selTot - 0.4, pD8, 0.4);
  M.clic("p6-cur", B.selTot);
  H_.sel(M, H, "D8", B.selTot + 0.03);
  M.tl.set(`#${H}-ft`, { innerHTML: "=B2-C2" }, B.arr1 + 0.05);
  M.tl.set(`#${H}-ft`, { innerHTML: "" }, B.selTot + 0.03);
  M.tl.set(`#${H}-ft`, { innerHTML: "=SUMA(D2:D7)" }, B.tot - 0.1);
  const cR = H_.caja(H, "D2:D7");
  M.tl.set(`#${H}-rb`, { ...cR, opacity: 1 }, B.tot - 0.1);
  M.tl.set(`#${H}-rb`, { opacity: 0 }, B.tot + 0.35);
  ["A8", "B8", "C8", "D8"].forEach((c, k) => M.tl.fromTo(`#${H}-${c} .v`, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.15, ease: "power2.out", immediateRender: false }, B.tot + k * 0.05));
  // «y el total se pinta de verde»
  M.tl.fromTo(`#${H}-D8`, { scale: 1 }, { scale: 1.1, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.exacta);
  M.tl.to(`#${H}-D8`, { backgroundColor: "#bfeccb", color: "#0f6b33", duration: 0.4, ease: "power2.out" }, B.pinta);
  M.tl.fromTo(`#${H}-D8`, { scale: 1 }, { scale: 1.12, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.verde - 0.05);
  M.tl.set(`#${H}-sel`, { opacity: 0 }, B.verde + 0.3);
  M.tl.to("#p6-cur", { opacity: 0, duration: 0.2 }, B.verde + 0.3);
  // ---------- «cada cosa, en la palabra exacta»: la palabra queda pegada a lo que hizo ----------
  const tg = [["#tg6-0", `#${H}-B1`], ["#tg6-1", `#${H}-C1`], ["#tg6-2", `#${H}-D1`]];
  tg.forEach(([t, c], k) => {
    const p = H_.LP(c, C, 0.5, 0);
    const w = document.querySelector(t).offsetWidth;
    M.tl.set(t, { x: p.x - w / 2, y: p.y - 13 }, 0);
    M.tl.fromTo(t, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }, B.tag0 + k * 0.45);
    M.tl.fromTo(t, { scale: 1 }, { scale: 1.15, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.exacta);
  });
  M.tl.fromTo([`#${H}-B2`, `#${H}-B3`, `#${H}-B4`, `#${H}-B5`, `#${H}-B6`, `#${H}-B7`], { backgroundColor: "rgba(255,217,168,0)" }, { backgroundColor: "rgba(255,217,168,.6)", duration: 0.2, yoyo: true, repeat: 1, immediateRender: false }, B.tag0);
  M.tl.fromTo([`#${H}-C2`, `#${H}-C3`, `#${H}-C4`, `#${H}-C5`, `#${H}-C6`, `#${H}-C7`], { backgroundColor: "rgba(255,217,168,0)" }, { backgroundColor: "rgba(255,217,168,.6)", duration: 0.2, yoyo: true, repeat: 1, immediateRender: false }, B.tag0 + 0.45);
  // ---------- «y Arturo, tranquilo, en una esquina» ----------
  M.tl.to("#v-tut", { scale: 1.04, transformOrigin: "760px 1180px", duration: DUR - B.arturo + 0.3, ease: "sine.inOut" }, B.arturo - 0.3);
  M.tl.to("#box6", { scale: 1.06, transformOrigin: "50% 50%", duration: 0.5, ease: "back.out(1.6)" }, B.arturo);
  H_.boca(M, "pc", "feliz", B.arturo);
  H_.parpados(M, "pc", 0.45, B.tranquilo, 0.3);
  H_.asiente(M, "pc", B.tranquilo + 0.1, 1, 6);
  const lids = document.querySelectorAll("#pc-par .lid");
  M.tl.to(lids[1], { scaleY: 1, transformOrigin: "50% 0%", duration: 0.1, ease: "power1.in" }, B.esquina);   // guiño
  M.tl.to(lids[1], { scaleY: 0.45, transformOrigin: "50% 0%", duration: 0.12, ease: "power1.out" }, B.esquina + 0.32);
  H_.cejas(M, "pc", B.esquina, { y: -5 });
});
