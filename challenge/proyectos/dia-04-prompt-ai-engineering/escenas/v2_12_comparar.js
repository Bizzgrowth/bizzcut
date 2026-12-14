// v2_12 · Comparar → la fórmula (21.23 s; tiempos = palabras de Dayanne, relativos al segundo 0)
//  0.00  ya armada: "Sin contexto" | "Con contexto" + fila A ($28.000.000 ↔ Total proyecto $8.000.000 / $9.520.000)
//  0.73  "tuvimos": fila B (Conserje IA ↔ Agente de IA para Instagram y WhatsApp)
//  1.27  "todo": fila C (hotel de 40–120 habitaciones ↔ 14 habitaciones · ~70 % · ~18 %)
//  3.43  "no tuvo que estar adivinando": marcas ámbar "tuvo que suponer" (3.43 · 3.70 · 3.97); 4.55 el "?" late
//  6.60  "todo el contexto" (6.87): marcas verdes con el archivo de origen (6.60 · 6.87 · 7.14); 7.0 el ✓ late
//  8.51  "un buen prompt": + buen prompt
//  9.09  "Entonces": salen los pares · 9.45 "La fórmula" y los huecos
// 11.84  "mejores modelos": Misma IA · 15.29 "información": + Contexto (archivos 15.5–16.0)
// 16.53  "buen prompt": + Buen prompt (piezas 16.75–17.35) · 19.23 "resultado": = Resultado útil · 19.59 "útil": ✓
// 20.65  "negocio": latido final · quieta hasta 21.23
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const E = "power3.out";

  // ------------------------------------------------------------------ medidas
  // "+ buen prompt" va justo después del título "Con contexto" (medido, no a ojo)
  const m = M.medir({ hdFin: ["#e12-hdt1", 1, 0.5] });
  const bp = document.querySelector("#e12-bp");
  bp.style.left = Math.round(m.hdFin.x + 24) + "px";
  bp.style.top = Math.round(m.hdFin.y - bp.offsetHeight / 2 + 4) + "px";

  // ================================================================ parte 1 · los pares
  // fila A ya está en el fotograma 0; B y C entran fila por fila (izquierda, luego derecha)
  const fila = (f, t) => {
    tl.fromTo(`#e12-c${f}0`, { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, t);
    tl.fromTo(`#e12-c${f}1`, { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, t + 0.12);
    M.sonido(t, "whoosh", { db: -14 });
  };
  fila("B", 0.73);
  fila("C", 1.27);

  // "tuvo que suponer" (ámbar) · nunca rojo
  const marcaAmb = (f, t) => {
    tl.fromTo(`#e12-m${f}0`, { opacity: 0, scale: 1.12 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, t);
    tl.fromTo(`#e12-t${f}0`, { opacity: 0, y: 10, scale: 0.85 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(2.2)", transformOrigin: "0% 100%" }, t + 0.06);
    tl.to(`#e12-c${f}0 .e12-fr`, { boxShadow: "0 0 0 3px #d98a1c, 0 22px 40px -22px rgba(217,138,28,.45)", duration: 0.3 }, t);
    M.sonido(t, "tic", { db: -8 });
  };
  marcaAmb("A", 3.43);
  marcaAmb("B", 3.70);
  marcaAmb("C", 3.97);
  tl.to("#e12-hic0", { rotation: -14, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 4.55);

  // con contexto (verde): cada dato con el archivo del que salió
  const marcaVer = (f, t, extra) => {
    tl.fromTo(`#e12-m${f}1`, { opacity: 0, scale: 1.12 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, t);
    if (extra) tl.fromTo(extra, { opacity: 0, scale: 1.12 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", stagger: 0.1 }, t + 0.1);
    tl.fromTo(`#e12-t${f}1`, { opacity: 0, y: 10, scale: 0.85 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(2.2)", transformOrigin: "0% 100%" }, t + 0.06);
    tl.to(`#e12-c${f}1 .e12-fr`, { boxShadow: "0 0 0 3px #3f8f6b, 0 22px 40px -22px rgba(63,143,107,.45)", duration: 0.3 }, t);
    M.sonido(t, "aceptar", { db: -10 });
  };
  marcaVer("A", 6.60);
  marcaVer("B", 6.87);
  marcaVer("C", 7.14, ["#e12-mC2", "#e12-mC3"]);
  tl.to("#e12-hic1", { scale: 1.16, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, 6.95);

  // "un buen prompt"
  tl.fromTo("#e12-bp", { opacity: 0, x: -24, scale: 0.85 }, { opacity: 1, x: 0, scale: 1, duration: 0.4, ease: "back.out(2)", transformOrigin: "0% 50%" }, 8.51);
  M.sonido(8.51, "pop", { db: -5 });

  // "Entonces…": salen los pares
  const salen = ["#e12-hd0", "#e12-hd1", "#e12-bp", "#e12-cA0", "#e12-cA1", "#e12-cB0", "#e12-cB1", "#e12-cC0", "#e12-cC1"];
  tl.to(salen, { opacity: 0, y: -30, duration: 0.32, ease: "power2.in", stagger: 0.03 }, 9.09);
  M.sonido(9.09, "whoosh", { db: -10 });

  // ================================================================ parte 2 · la fórmula
  tl.fromTo("#e12-ft", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 9.45);
  tl.fromTo(["#e12-h0", "#e12-h1", "#e12-h2", "#e12-h3"], { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.4, ease: E, stagger: 0.1 }, 9.65);

  const termino = (k, t, op) => {
    if (op) {
      tl.fromTo(op, { opacity: 0, scale: 0.3, rotation: -90 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.2)" }, t - 0.12);
      M.sonido(t - 0.12, "tic", { db: -8 });
    }
    tl.to(`#e12-h${k}`, { opacity: 0, duration: 0.2 }, t);
    tl.fromTo(`#e12-t${k}`, { opacity: 0, y: 34, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)" }, t);
    M.sonido(t, "pop", { db: -4, tono: k });
  };
  const chips = (sels, t, paso) => sels.forEach((s, j) => {
    tl.fromTo(s, { opacity: 0, y: 12, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }, t + j * paso);
  });

  // 1 · Misma IA ("mejores modelos")
  termino(0, 11.84);
  tl.fromTo("#e12-clw", { y: -40 }, { y: 0, duration: 0.45, ease: "bounce.out" }, 11.9);
  M.blink("e12-cl", 13.3);
  // 2 · + Contexto ("información")
  termino(1, 15.29, "#e12-op0");
  chips(["#e12-a0", "#e12-a1", "#e12-a2", "#e12-a3"], 15.5, 0.14);
  // 3 · + Buen prompt ("buen prompt")
  termino(2, 16.53, "#e12-op1");
  chips(["#e12-p0", "#e12-p1", "#e12-p2", "#e12-p3", "#e12-p4"], 16.75, 0.12);
  M.blink("e12-cl", 17.6);
  // = Resultado útil ("resultado útil")
  tl.fromTo("#e12-op2", { opacity: 0, scale: 0.3, rotation: -90 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.2)" }, 19.11);
  tl.to("#e12-h3", { opacity: 0, duration: 0.2 }, 19.23);
  tl.fromTo("#e12-res", { opacity: 0, y: 40, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)" }, 19.23);
  tl.fromTo("#e12-ok", { scale: 0.3, rotation: -40 }, { scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2.4)" }, 19.59);
  tl.fromTo("#e12-lista", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 19.75);
  M.sonido(19.23, "zap", { db: -5 });
  M.exito(19.6);
  M.salta("#e12-clw", 19.65, -34);
  // "negocio": un latido de toda la fórmula y quieta
  ["#e12-t0", "#e12-t1", "#e12-t2"].forEach((s, k) => tl.to(`${s} .e12-cic`, { scale: 1.1, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 20.65 + k * 0.08));
  tl.to("#e12-ok", { scale: 1.1, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out" }, 20.9);
});
