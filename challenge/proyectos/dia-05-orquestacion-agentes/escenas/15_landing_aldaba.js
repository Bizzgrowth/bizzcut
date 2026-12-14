// 15 · Landing de Aldaba (11.1 s; arranca en 5:13.87 del montaje)
//  0.0  Safari carga aldabahotel.co; la portada aparece (Ken Burns lento)
//  0.96 "la página web"                      el texto de la portada sube
//  2.2  "con sus habitaciones" (2.5)          scroll a Habitaciones; entran las tres tarjetas
//  3.7  "sus precios"                         los tres precios laten uno a uno, la cámara se acerca
//  4.7  "sus reservas"                        clic en Reservar (Suite) → ventana de reserva con anticipo por WhatsApp
//  5.7  "me encanta, miren esto"              se cierra; scroll a la terraza: piscina, desayuno, patio, Getsemaní
//  7.7  "y tenemos acá"                       el cursor va al botón flotante de WhatsApp; se abre la etiqueta
//  9.0  "botón de WhatsApp"                   clic → chat de WhatsApp: escribiendo… → mensaje del hotel
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const TOP = 76;            // la página empieza en y = 76 lógico (barra de menú 24 + barra de Safari 52)
  const Y_HAB = 740, Y_TER = 1408 + 70;   // desplazamientos del documento
  const pt = M.medir({ rb2: "#aw-rb2", p0: "#aw-p0", p1: "#aw-p1", p2: "#aw-p2", wa: "#aw-wab" });
  const enHab = (p) => ({ x: p.x, y: p.y - Y_HAB });

  // carga y portada
  M.cargar("sf", 0.0, 0.6);
  tl.fromTo("#aw-hero-img", { opacity: 0, scale: 1.08 }, { opacity: 1, scale: 1.08, duration: 0.5, ease: "power1.out" }, 0.05);
  tl.to("#aw-hero-img", { scale: 1.0, duration: 2.6, ease: "none" }, 0.1);
  tl.fromTo("#aw-hero-tx > *", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, stagger: 0.09, ease: "power3.out" }, 0.55);
  tl.fromTo("#aw-bk", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 1.0);
  tl.fromTo("#aw-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 1.4);

  // habitaciones
  tl.to("#aw-doc", { y: -Y_HAB, duration: 0.85, ease: "power3.inOut" }, 2.15);
  M.clase("#aw-nav", 2.45, "aw-nav sol");
  M.sonido(2.15, "scroll", { db: -8 });
  tl.fromTo(".aw-card", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.55, stagger: 0.12, ease: "power3.out" }, 2.55);

  // precios
  M.cam("cam", 3.55, 1.12, { x: 768, y: enHab(pt.p1).y - 40 }, 0.7);
  [0, 1, 2].forEach((k) => {
    const t = 3.7 + k * 0.22;
    tl.to(`#aw-p${k}`, { scale: 1.16, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, t);
    tl.to(`#aw-p${k} b`, { color: "#c79a55", duration: 0.15 }, t);
    tl.to(`#aw-p${k} b`, { color: "#0f4c4a", duration: 0.4 }, t + 0.6);
    M.sonido(t, "tic", { db: -8, tono: k });
  });

  // reservas
  M.curIn("cur", 3.9, { x: 900, y: 640 });
  M.curTo("cur", 4.0, enHab(pt.rb2), 0.6);
  M.mano("cur", 4.55);
  M.clic("cur", 4.72);
  M.camReset("cam", 4.75, 0.5);
  tl.to("#aw-dim", { opacity: 1, duration: 0.3 }, 4.8);
  tl.fromTo("#aw-modal", { opacity: 0, y: 30, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.5)" }, 4.82);
  M.sonido(4.85, "pop", { db: -5 });
  M.mano("cur", 5.0, false);
  tl.to("#cur", { opacity: 0, duration: 0.2 }, 5.05);
  tl.to(".aw-note", { scale: 1.04, duration: 0.16, yoyo: true, repeat: 1 }, 5.25);

  // me encanta, miren esto: la terraza
  tl.to("#aw-modal", { opacity: 0, y: 20, duration: 0.3 }, 5.75);
  tl.to("#aw-dim", { opacity: 0, duration: 0.3 }, 5.75);
  tl.to("#aw-doc", { y: -Y_TER, duration: 1.0, ease: "power3.inOut" }, 5.9);
  M.sonido(5.9, "scroll", { db: -8 });
  tl.fromTo("#aw-terr-img", { y: 60, scale: 1.12 }, { y: 0, scale: 1.0, duration: 2.6, ease: "power2.out" }, 5.9);
  tl.fromTo("#aw-terr-tx > *", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.55, stagger: 0.1, ease: "power3.out" }, 6.55);
  tl.fromTo(".aw-m", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.5, stagger: 0.12, ease: "power3.out" }, 6.8);

  // y tenemos acá: botón de WhatsApp
  tl.set("#cur", { opacity: 1 }, 7.55);
  M.curIn("cur", 7.55, { x: 1080, y: 520 });
  M.curTo("cur", 7.65, { x: pt.wa.x - 6, y: pt.wa.y - 4 }, 0.85);
  M.mano("cur", 8.4);
  tl.fromTo("#aw-wal", { opacity: 0, x: 14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, 8.35);
  tl.to("#aw-wab", { scale: 1.12, duration: 0.25, ease: "power2.out" }, 8.4);
  tl.to("#aw-wab", { boxShadow: "0 0 0 14px rgba(37,211,102,.22), 0 12px 30px rgba(37,211,102,.45)", duration: 0.4, yoyo: true, repeat: 1 }, 8.45);
  M.clic("cur", 9.05);
  tl.to("#aw-wab", { scale: 1.0, duration: 0.2 }, 9.1);
  tl.to("#aw-wal", { opacity: 0, duration: 0.2 }, 9.1);
  tl.fromTo("#aw-chat", { opacity: 0, scale: 0.85, y: 16 }, { opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.6)" }, 9.12);
  M.sonido(9.15, "pop", { db: -4 });
  tl.fromTo("#aw-typing i", { y: 0 }, { y: -4, duration: 0.22, stagger: 0.1, yoyo: true, repeat: 3, ease: "sine.inOut" }, 9.45);
  tl.to("#aw-typing", { opacity: 0, duration: 0.15 }, 10.15);
  tl.fromTo("#aw-msg", { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }, 10.18);
  M.sonido(10.2, "notificacion", { db: -6 });
  M.mano("cur", 10.3, false);
});
