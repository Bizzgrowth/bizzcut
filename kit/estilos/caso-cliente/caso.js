// Estilo "caso cliente violeta": subtítulos de 3 niveles e insignias, animados con GSAP en la línea de tiempo `tl`.
// Tiempos en segundos de la composición. Ver docs/02-subtitulos.md y docs/03-escenas.md.
//
// CC.subtitulos(tl, cont, bloques)
//   bloque: { t0, t1, x=.5, y=.725, abajo (px: base del bloque), alinear: "centro"|"zigzag", invitado, ancho=.52, claveMax=210,
//             lineas: [{ nivel: "relleno"|"clave"|"remate", palabras: [["Acompañame", 0.0], ["a", 0.64]] }],
//             insignia: { icono: "diente"|"colombia"|"<svg…>"|emoji, t, burbuja } }
//   modo: "aparecer" (sobre cámara: cada palabra entra cuando se dice) o "tenue" (gráficos: se ven al 35 % hasta su tiempo).
//   La clave entra con pop + desenfoque.
//   Zona segura: cada bloque se ajusta solo para no quedar debajo de la interfaz de Reels/TikTok (ver CC.ZONA).
(function () {
  const ICONOS = {
    whatsapp: '<svg viewBox="0 0 48 48"><path d="M24 5a19 19 0 0 0-16.3 28.8L5 43l9.5-2.5A19 19 0 1 0 24 5z" fill="none" stroke="#fff" stroke-width="3.6"/><path d="M16.6 14.6c1-1 2.7-1 3.3.4l1.7 3.8c.3.8 0 1.7-.6 2.3l-1.3 1.3c1.5 2.9 3.8 5.2 6.7 6.7l1.3-1.3c.6-.6 1.5-.9 2.3-.6l3.8 1.7c1.4.6 1.4 2.3.4 3.3-2.1 2.1-5.2 2.7-8.8.8-4.2-2.3-7.6-5.7-9.8-9.8-1.9-3.6-1.3-6.7.8-8.8z" fill="#fff"/></svg>',
    robot: '<svg viewBox="0 0 120 120"><circle cx="60" cy="14" r="7" fill="#fff"/><rect x="57" y="18" width="6" height="14" rx="3" fill="#fff"/><rect x="8" y="50" width="14" height="28" rx="7" fill="#E9DBFF"/><rect x="98" y="50" width="14" height="28" rx="7" fill="#E9DBFF"/><rect x="18" y="30" width="84" height="70" rx="30" fill="#fff"/><rect x="28" y="44" width="64" height="38" rx="19" fill="#2A0E4A"/><ellipse cx="46" cy="63" rx="8" ry="10" fill="#8CF5FF"/><ellipse cx="74" cy="63" rx="8" ry="10" fill="#8CF5FF"/><path d="M50 90 Q60 96 70 90" stroke="#C9B3EE" stroke-width="5" fill="none" stroke-linecap="round"/></svg>',
    torta: '<span style="font-size:96px;line-height:1">🎂</span>',
    diente: '<svg viewBox="0 0 64 64"><path fill="#fff" d="M18 6c-8 0-13 7-12 16 1 8 5 13 7 22 2 9 3 15 8 15 4 0 5-6 6-12 1-4 2-6 5-6s4 2 5 6c1 6 2 12 6 12 5 0 6-6 8-15 2-9 6-14 7-22 1-9-4-16-12-16-6 0-9 3-14 3S24 6 18 6z"/></svg>',
    // silueta real de Colombia (Natural Earth 1:50m, dominio público), con la bandera en proporción 2:1:1
    colombia: '<svg viewBox="0 0 64 64" style="width:94%;height:94%"><defs><clipPath id="cc-col"><path d="M37.5 5.9 L36.7 6.2 L36.1 6.4 L35.3 6.6 L34.4 8.2 L33.7 8.4 L33.3 8.9 L32.9 9.4 L32.7 9.7 L32.3 10.5 L32.0 11.5 L31.9 12.1 L31.8 12.9 L31.6 13.3 L31.4 13.7 L31.1 14.0 L30.8 14.5 L30.6 14.8 L31.2 14.9 L31.6 14.7 L32.0 15.1 L32.3 15.1 L32.8 16.0 L33.0 16.8 L33.4 17.3 L33.8 17.6 L34.0 18.4 L33.9 18.7 L33.6 19.5 L33.6 20.2 L33.7 20.7 L34.2 20.9 L34.7 21.4 L34.9 21.9 L35.5 22.3 L36.5 22.1 L37.0 22.2 L37.8 22.3 L38.5 22.3 L39.2 22.0 L39.7 22.0 L40.1 22.1 L40.6 22.3 L41.0 22.4 L41.4 22.4 L42.2 23.3 L42.8 24.0 L43.2 24.5 L43.8 25.2 L44.2 25.2 L44.6 25.2 L44.9 25.0 L45.4 24.9 L46.1 25.1 L47.0 25.1 L48.1 25.0 L48.8 24.8 L49.5 24.7 L50.0 24.8 L50.3 25.0 L50.5 25.5 L50.0 26.2 L49.8 26.6 L49.8 27.1 L49.6 27.5 L49.3 27.7 L49.2 28.1 L49.2 28.5 L49.2 29.2 L49.1 30.1 L49.1 30.6 L49.3 31.1 L49.3 31.7 L49.5 32.0 L49.7 32.8 L49.9 33.1 L50.3 33.4 L50.8 34.1 L50.8 34.5 L50.2 35.1 L49.1 36.1 L49.7 36.4 L50.0 36.7 L50.6 37.2 L50.9 37.5 L51.2 37.7 L51.2 38.1 L51.4 38.6 L51.5 38.9 L51.6 39.3 L51.8 39.6 L52.0 40.1 L52.1 40.5 L52.2 40.9 L52.3 41.2 L52.3 41.7 L51.7 41.8 L51.6 41.1 L51.6 40.3 L51.2 39.6 L50.9 38.9 L50.6 38.7 L50.1 38.8 L49.5 39.3 L49.2 39.8 L48.8 39.9 L48.3 39.5 L48.1 39.2 L47.8 39.4 L47.9 39.8 L47.1 40.0 L46.3 40.0 L45.5 40.0 L44.8 40.0 L44.2 40.0 L43.7 39.9 L43.3 39.8 L42.8 39.9 L42.4 40.0 L42.4 40.6 L42.4 41.4 L42.4 42.2 L42.8 42.2 L43.3 42.2 L43.8 42.3 L44.2 42.2 L44.5 42.5 L44.7 42.9 L44.7 43.2 L44.7 43.6 L44.3 43.7 L43.9 43.5 L43.5 43.4 L43.1 43.6 L42.7 43.7 L42.3 43.8 L41.9 43.8 L41.7 44.3 L41.7 45.1 L41.6 45.7 L41.6 46.2 L42.1 46.8 L42.5 47.1 L42.7 47.3 L43.1 47.5 L43.2 47.9 L43.2 48.3 L43.4 48.7 L43.6 49.0 L43.7 49.3 L43.9 49.8 L43.8 50.5 L43.6 51.2 L43.5 51.7 L43.4 52.6 L43.2 53.5 L43.0 54.7 L42.8 55.9 L42.6 57.0 L42.4 58.1 L42.2 59.2 L42.1 59.9 L41.6 59.5 L41.2 59.2 L41.1 58.8 L40.7 58.6 L40.3 58.8 L39.5 58.5 L39.8 57.9 L40.5 56.8 L40.9 56.1 L41.4 55.4 L41.6 55.0 L41.3 54.6 L40.9 54.3 L40.5 54.1 L40.2 54.0 L39.7 53.9 L38.8 53.2 L38.4 53.2 L37.9 53.5 L37.5 53.6 L37.0 53.5 L36.7 53.2 L36.3 53.1 L35.8 53.0 L35.4 53.5 L35.0 53.6 L34.5 53.8 L33.9 53.9 L33.5 53.8 L33.1 53.7 L32.5 53.9 L32.0 53.8 L31.6 53.5 L31.3 53.2 L31.4 52.8 L31.2 52.1 L30.9 51.7 L30.4 51.6 L30.1 51.3 L30.2 50.9 L29.9 50.5 L29.6 50.0 L29.1 49.9 L28.7 49.6 L28.3 49.2 L27.9 49.1 L27.5 48.9 L27.4 48.5 L27.2 48.1 L27.1 47.7 L26.8 47.3 L26.4 47.0 L26.0 46.8 L25.8 46.4 L25.3 46.4 L25.0 46.2 L24.7 45.9 L24.2 46.1 L23.6 45.9 L23.1 45.6 L22.5 45.5 L22.2 45.3 L21.9 44.9 L21.6 44.6 L20.9 44.3 L20.5 44.4 L20.4 44.7 L19.8 45.0 L19.3 44.9 L18.7 44.9 L18.1 44.6 L17.5 44.6 L17.1 44.4 L16.9 43.6 L16.4 43.5 L16.2 43.1 L15.7 43.0 L15.0 42.8 L14.5 42.5 L14.0 42.3 L13.4 41.7 L12.8 41.5 L12.3 41.0 L12.1 40.7 L11.7 40.3 L11.9 39.9 L12.4 39.6 L13.2 39.8 L13.2 39.3 L13.0 38.9 L13.0 38.0 L13.3 37.6 L13.7 37.4 L14.1 37.3 L14.7 37.4 L15.0 37.2 L15.3 36.9 L15.5 36.6 L15.8 36.4 L16.2 36.1 L16.1 35.7 L16.6 35.4 L16.9 34.9 L17.0 34.5 L17.4 34.1 L17.6 33.7 L18.2 32.6 L17.7 32.8 L17.6 32.2 L17.2 32.5 L17.0 32.1 L17.1 31.7 L16.7 31.6 L16.9 31.3 L17.3 31.0 L17.4 30.3 L17.5 29.9 L17.3 29.5 L17.2 28.7 L17.2 28.3 L17.2 27.9 L16.6 27.2 L17.4 26.7 L17.6 26.4 L17.3 25.6 L16.9 25.0 L16.9 24.7 L17.2 23.9 L17.0 23.3 L16.4 22.8 L16.2 22.4 L15.7 21.8 L15.4 21.5 L15.7 20.8 L15.9 20.5 L15.9 20.0 L16.2 20.1 L16.5 20.4 L17.3 19.9 L17.3 19.4 L17.7 19.1 L17.5 18.3 L17.1 17.7 L16.8 17.2 L17.1 16.7 L17.6 17.2 L18.0 17.6 L18.5 18.1 L18.7 18.4 L18.9 18.7 L18.7 19.0 L19.2 19.1 L19.2 17.9 L19.0 17.3 L18.7 17.0 L19.1 16.7 L19.5 16.6 L20.9 15.6 L21.3 14.6 L21.7 14.3 L22.1 14.1 L22.6 14.1 L23.0 14.0 L23.0 13.3 L23.0 12.7 L23.2 12.2 L23.1 11.8 L23.3 11.4 L23.0 11.6 L23.3 11.1 L23.5 10.4 L24.2 9.7 L24.7 9.3 L25.4 8.6 L27.0 8.9 L27.4 8.8 L26.8 9.0 L26.9 9.5 L27.3 9.4 L27.5 9.0 L27.8 8.5 L27.8 7.9 L28.3 7.7 L28.8 7.8 L29.2 7.9 L29.6 7.9 L30.8 7.8 L32.8 6.4 L33.7 6.1 L34.3 5.8 L34.6 5.3 L34.7 4.8 L35.3 4.7 L36.1 4.0 L36.5 4.0 L37.7 4.3 L38.0 4.9 L38.1 5.3 L37.6 5.7Z"/></clipPath><linearGradient id="cc-col-brillo" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient></defs><g clip-path="url(#cc-col)"><rect width="64" height="32" fill="#FCD116"/><rect y="32" width="64" height="14" fill="#003893"/><rect y="46" width="64" height="18" fill="#CE1126"/><rect width="64" height="64" fill="url(#cc-col-brillo)"/></g><path d="M37.5 5.9 L36.7 6.2 L36.1 6.4 L35.3 6.6 L34.4 8.2 L33.7 8.4 L33.3 8.9 L32.9 9.4 L32.7 9.7 L32.3 10.5 L32.0 11.5 L31.9 12.1 L31.8 12.9 L31.6 13.3 L31.4 13.7 L31.1 14.0 L30.8 14.5 L30.6 14.8 L31.2 14.9 L31.6 14.7 L32.0 15.1 L32.3 15.1 L32.8 16.0 L33.0 16.8 L33.4 17.3 L33.8 17.6 L34.0 18.4 L33.9 18.7 L33.6 19.5 L33.6 20.2 L33.7 20.7 L34.2 20.9 L34.7 21.4 L34.9 21.9 L35.5 22.3 L36.5 22.1 L37.0 22.2 L37.8 22.3 L38.5 22.3 L39.2 22.0 L39.7 22.0 L40.1 22.1 L40.6 22.3 L41.0 22.4 L41.4 22.4 L42.2 23.3 L42.8 24.0 L43.2 24.5 L43.8 25.2 L44.2 25.2 L44.6 25.2 L44.9 25.0 L45.4 24.9 L46.1 25.1 L47.0 25.1 L48.1 25.0 L48.8 24.8 L49.5 24.7 L50.0 24.8 L50.3 25.0 L50.5 25.5 L50.0 26.2 L49.8 26.6 L49.8 27.1 L49.6 27.5 L49.3 27.7 L49.2 28.1 L49.2 28.5 L49.2 29.2 L49.1 30.1 L49.1 30.6 L49.3 31.1 L49.3 31.7 L49.5 32.0 L49.7 32.8 L49.9 33.1 L50.3 33.4 L50.8 34.1 L50.8 34.5 L50.2 35.1 L49.1 36.1 L49.7 36.4 L50.0 36.7 L50.6 37.2 L50.9 37.5 L51.2 37.7 L51.2 38.1 L51.4 38.6 L51.5 38.9 L51.6 39.3 L51.8 39.6 L52.0 40.1 L52.1 40.5 L52.2 40.9 L52.3 41.2 L52.3 41.7 L51.7 41.8 L51.6 41.1 L51.6 40.3 L51.2 39.6 L50.9 38.9 L50.6 38.7 L50.1 38.8 L49.5 39.3 L49.2 39.8 L48.8 39.9 L48.3 39.5 L48.1 39.2 L47.8 39.4 L47.9 39.8 L47.1 40.0 L46.3 40.0 L45.5 40.0 L44.8 40.0 L44.2 40.0 L43.7 39.9 L43.3 39.8 L42.8 39.9 L42.4 40.0 L42.4 40.6 L42.4 41.4 L42.4 42.2 L42.8 42.2 L43.3 42.2 L43.8 42.3 L44.2 42.2 L44.5 42.5 L44.7 42.9 L44.7 43.2 L44.7 43.6 L44.3 43.7 L43.9 43.5 L43.5 43.4 L43.1 43.6 L42.7 43.7 L42.3 43.8 L41.9 43.8 L41.7 44.3 L41.7 45.1 L41.6 45.7 L41.6 46.2 L42.1 46.8 L42.5 47.1 L42.7 47.3 L43.1 47.5 L43.2 47.9 L43.2 48.3 L43.4 48.7 L43.6 49.0 L43.7 49.3 L43.9 49.8 L43.8 50.5 L43.6 51.2 L43.5 51.7 L43.4 52.6 L43.2 53.5 L43.0 54.7 L42.8 55.9 L42.6 57.0 L42.4 58.1 L42.2 59.2 L42.1 59.9 L41.6 59.5 L41.2 59.2 L41.1 58.8 L40.7 58.6 L40.3 58.8 L39.5 58.5 L39.8 57.9 L40.5 56.8 L40.9 56.1 L41.4 55.4 L41.6 55.0 L41.3 54.6 L40.9 54.3 L40.5 54.1 L40.2 54.0 L39.7 53.9 L38.8 53.2 L38.4 53.2 L37.9 53.5 L37.5 53.6 L37.0 53.5 L36.7 53.2 L36.3 53.1 L35.8 53.0 L35.4 53.5 L35.0 53.6 L34.5 53.8 L33.9 53.9 L33.5 53.8 L33.1 53.7 L32.5 53.9 L32.0 53.8 L31.6 53.5 L31.3 53.2 L31.4 52.8 L31.2 52.1 L30.9 51.7 L30.4 51.6 L30.1 51.3 L30.2 50.9 L29.9 50.5 L29.6 50.0 L29.1 49.9 L28.7 49.6 L28.3 49.2 L27.9 49.1 L27.5 48.9 L27.4 48.5 L27.2 48.1 L27.1 47.7 L26.8 47.3 L26.4 47.0 L26.0 46.8 L25.8 46.4 L25.3 46.4 L25.0 46.2 L24.7 45.9 L24.2 46.1 L23.6 45.9 L23.1 45.6 L22.5 45.5 L22.2 45.3 L21.9 44.9 L21.6 44.6 L20.9 44.3 L20.5 44.4 L20.4 44.7 L19.8 45.0 L19.3 44.9 L18.7 44.9 L18.1 44.6 L17.5 44.6 L17.1 44.4 L16.9 43.6 L16.4 43.5 L16.2 43.1 L15.7 43.0 L15.0 42.8 L14.5 42.5 L14.0 42.3 L13.4 41.7 L12.8 41.5 L12.3 41.0 L12.1 40.7 L11.7 40.3 L11.9 39.9 L12.4 39.6 L13.2 39.8 L13.2 39.3 L13.0 38.9 L13.0 38.0 L13.3 37.6 L13.7 37.4 L14.1 37.3 L14.7 37.4 L15.0 37.2 L15.3 36.9 L15.5 36.6 L15.8 36.4 L16.2 36.1 L16.1 35.7 L16.6 35.4 L16.9 34.9 L17.0 34.5 L17.4 34.1 L17.6 33.7 L18.2 32.6 L17.7 32.8 L17.6 32.2 L17.2 32.5 L17.0 32.1 L17.1 31.7 L16.7 31.6 L16.9 31.3 L17.3 31.0 L17.4 30.3 L17.5 29.9 L17.3 29.5 L17.2 28.7 L17.2 28.3 L17.2 27.9 L16.6 27.2 L17.4 26.7 L17.6 26.4 L17.3 25.6 L16.9 25.0 L16.9 24.7 L17.2 23.9 L17.0 23.3 L16.4 22.8 L16.2 22.4 L15.7 21.8 L15.4 21.5 L15.7 20.8 L15.9 20.5 L15.9 20.0 L16.2 20.1 L16.5 20.4 L17.3 19.9 L17.3 19.4 L17.7 19.1 L17.5 18.3 L17.1 17.7 L16.8 17.2 L17.1 16.7 L17.6 17.2 L18.0 17.6 L18.5 18.1 L18.7 18.4 L18.9 18.7 L18.7 19.0 L19.2 19.1 L19.2 17.9 L19.0 17.3 L18.7 17.0 L19.1 16.7 L19.5 16.6 L20.9 15.6 L21.3 14.6 L21.7 14.3 L22.1 14.1 L22.6 14.1 L23.0 14.0 L23.0 13.3 L23.0 12.7 L23.2 12.2 L23.1 11.8 L23.3 11.4 L23.0 11.6 L23.3 11.1 L23.5 10.4 L24.2 9.7 L24.7 9.3 L25.4 8.6 L27.0 8.9 L27.4 8.8 L26.8 9.0 L26.9 9.5 L27.3 9.4 L27.5 9.0 L27.8 8.5 L27.8 7.9 L28.3 7.7 L28.8 7.8 L29.2 7.9 L29.6 7.9 L30.8 7.8 L32.8 6.4 L33.7 6.1 L34.3 5.8 L34.6 5.3 L34.7 4.8 L35.3 4.7 L36.1 4.0 L36.5 4.0 L37.7 4.3 L38.0 4.9 L38.1 5.3 L37.6 5.7Z" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>',
  };
  const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");

  function bloque(tl, cont, b) {
    const W = cont.clientWidth, H = cont.clientHeight;
    const el = document.createElement("div");
    el.className = "cc-sub" + (b.invitado ? " invitado" : "") + (b.alinear === "zigzag" ? " zigzag" : "");
    el.style.left = (b.x ?? 0.5) * W + "px"; el.style.top = (b.y ?? 0.725) * H + "px";
    let primera = true;
    const palabras = [];
    b.lineas.forEach((l) => {
      const ln = document.createElement("span");
      ln.className = `l ${l.nivel}${l.nivel === "relleno" && primera ? " primera" : ""}`;
      if (l.nivel === "relleno") primera = false;
      l.palabras.forEach(([w, t], i) => {
        const p = document.createElement("span"); p.className = "p"; p.innerHTML = esc(w);
        ln.appendChild(p); if (i < l.palabras.length - 1) ln.appendChild(document.createTextNode(" "));
        palabras.push({ el: p, t, clave: l.nivel === "clave" });
      });
      el.appendChild(ln);
    });
    cont.appendChild(el);
    // la clave se ajusta al ancho del cuadro
    el.querySelectorAll(".clave").forEach((c) => {
      c.style.fontSize = "100px";
      const w = c.getBoundingClientRect().width;
      c.style.fontSize = Math.max(92, Math.min(b.claveMax ?? 210, (100 * (b.ancho ?? 0.52) * W) / w)) + "px";
    });
    // abajo: el borde INFERIOR del bloque queda en esa altura (px de un cuadro de 1080×1920), sea cual sea su alto.
    // Así todos los subtítulos de cámara comparten la misma base, pegada al límite de abajo de la zona segura.
    if (b.abajo != null) {
      const r = el.getBoundingClientRect(), c = cont.getBoundingClientRect();
      el.style.top = parseFloat(el.style.top) + (b.abajo * H / 1920 - (r.bottom - c.top)) + "px";
    }
    zonaSegura(el, cont);
    // animación
    // el centrado va en GSAP (xPercent/yPercent): si se deja en el CSS, GSAP lo lee como px fijos al animar "y" y el
    // bloque baja media altura (así se salían de la zona segura las últimas líneas)
    gsap.set(el, { xPercent: -50, yPercent: -50, x: 0, y: 0 });
    tl.set(el, { autoAlpha: 0 }, 0);
    tl.fromTo(el, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.12, ease: "power2.out" }, b.t0);
    const base = (b.modo ?? "aparecer") === "tenue" ? 0.35 : 0;
    palabras.forEach((p) => {
      tl.set(p.el, { opacity: base }, 0);
      const t = Math.max(b.t0, p.t);
      if (p.clave) {
        tl.fromTo(p.el, { opacity: base, scale: 0.82, filter: "blur(8px)" },
          { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "back.out(2.2)" }, t);
      } else if (base === 0) {
        tl.fromTo(p.el, { opacity: 0, scale: 0.92, filter: "blur(5px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.12, ease: "power2.out" }, t);
      } else {
        tl.to(p.el, { opacity: 1, duration: 0.08 }, t);
      }
    });
    tl.to(el, { autoAlpha: 0, duration: 0.06 }, b.t1 - 0.06);
    for (const n of [].concat(b.insignia || [])) {
      const r = el.getBoundingClientRect(), cr = cont.getBoundingClientRect();
      const ins = document.createElement("div"); ins.className = "cc-ins";
      if (n.tam) Object.assign(ins.style, { width: n.tam + "px", height: n.tam + "px", borderRadius: n.tam * 0.18 + "px" });
      ins.style.left = (n.x ?? b.x ?? 0.5) * W + "px";
      ins.style.top = (n.y != null ? n.y * H : (r.bottom - cr.top + 110)) + "px";
      ins.innerHTML = (ICONOS[n.icono] || n.icono) + (n.burbuja ? `<span class="burbuja">${esc(n.burbuja)}</span>` : "");
      cont.appendChild(ins);
      gsap.set(ins, { xPercent: -50, yPercent: -50, x: 0, y: 0 });
      tl.set(ins, { autoAlpha: 0, scale: 0 }, 0);
      tl.to(ins, { autoAlpha: 1, scale: 1, duration: 0.28, ease: "back.out(2.4)" }, n.t ?? b.t0);
      // crece: { t, s, dy } — la insignia se queda sola y crece cuando el texto se va
      if (n.crece) tl.to(ins, { scale: n.crece.s ?? 1.3, y: n.crece.dy ?? 0, duration: 0.3, ease: "back.out(1.8)" }, n.crece.t);
      tl.to(ins, { autoAlpha: 0, scale: 0.8, duration: 0.1 }, (n.t1 ?? b.t1) - 0.1);
    }
    return el;
  }

  // Zona segura de Reels / TikTok / Shorts en un cuadro de 1080×1920. Fuera de aquí la tapan:
  //   arriba (0–250): encabezado "Reels", cámara, pestañas · abajo (1440–1920): usuario, descripción, música
  //   derecha (940–1080): me gusta, comentarios, compartir, audio · izquierda: 64 px de margen
  // (medidas de reel-studio, scenes/safe-zones.json: TikTok abajo 1440 · Reels 1250 y Shorts 1248 son las de anuncios,
  //  donde además aparece un botón; en publicaciones normales la descripción cerrada ocupa desde ~1440)
  const ZONA = { izq: 64, der: 940, arriba: 270, abajo: 1500 };

  /** Si el subtítulo se sale de la zona segura, primero se achica (si es más ancho que la zona) y después se mueve
   *  hacia adentro. Se mide con todas las palabras puestas, antes de animar. */
  function zonaSegura(el, cont) {
    const k = cont.clientWidth / 1080, Z = { izq: ZONA.izq * k, der: ZONA.der * k, arriba: ZONA.arriba * k, abajo: ZONA.abajo * k };
    const caja = () => { const r = el.getBoundingClientRect(), c = cont.getBoundingClientRect();
      return { l: r.left - c.left, r: r.right - c.left, t: r.top - c.top, b: r.bottom - c.top, w: r.width, h: r.height }; };
    let r = caja();
    const f = Math.min((Z.der - Z.izq) / r.w, (Z.abajo - Z.arriba) / r.h, 1);
    if (f < 1) {
      el.querySelectorAll(".l").forEach((ln) => { ln.style.fontSize = parseFloat(getComputedStyle(ln).fontSize) * f * 0.98 + "px"; });
      r = caja();
    }
    const dx = r.l < Z.izq ? Z.izq - r.l : (r.r > Z.der ? Z.der - r.r : 0);
    const dy = r.t < Z.arriba ? Z.arriba - r.t : (r.b > Z.abajo ? Z.abajo - r.b : 0);
    if (dx || dy) { el.style.left = parseFloat(el.style.left) + dx + "px"; el.style.top = parseFloat(el.style.top) + dy + "px"; }
    el.dataset.zona = f < 1 || dx || dy ? `ajustado (×${f.toFixed(2)}, ${Math.round(dx)}, ${Math.round(dy)})` : "ok";
  }

  function subtitulos(tl, cont, bloques) { return bloques.map((b) => bloque(tl, cont, b)); }

  /** Insignia suelta (para escenas): aparece con pop en t y se va en t1. */
  function insignia(tl, cont, { icono, x, y, t, t1, burbuja, tam = 168 }) {
    const W = cont.clientWidth, H = cont.clientHeight;
    const ins = document.createElement("div"); ins.className = "cc-ins";
    Object.assign(ins.style, { left: x * W + "px", top: y * H + "px", width: tam + "px", height: tam + "px", borderRadius: tam * 0.18 + "px" });
    ins.innerHTML = (ICONOS[icono] || icono) + (burbuja ? `<span class="burbuja">${esc(burbuja)}</span>` : "");
    cont.appendChild(ins);
    tl.set(ins, { autoAlpha: 0, scale: 0 }, 0);
    tl.to(ins, { autoAlpha: 1, scale: 1, duration: 0.28, ease: "back.out(2.4)" }, t);
    if (t1 != null) tl.to(ins, { autoAlpha: 0, scale: 0.8, duration: 0.12 }, t1 - 0.12);
    return ins;
  }

  window.CC = { subtitulos, insignia, ICONOS, ZONA };
})();
