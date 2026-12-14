// Utilidades compartidas por las escenas de la app de Claude (S2–S4 y S9)
window.AC = (() => {
  // logo de Claude (el del kit: rayos de largo desigual, naranja)
  const RAYS = [[0, 6.0], [30, 15.7], [58, 8.2], [90, 13.9], [118, 6.0], [150, 17.4], [180, 7.8], [208, 14.8], [238, 6.0], [270, 16.6], [300, 9.1], [330, 13.0]];
  const burst = (px, color = "#d97757", sw = 10) =>
    `<svg class="burst" width="${px}" height="${px}" viewBox="0 0 100 100"><g stroke="${color}" stroke-width="${sw}" stroke-linecap="round">` +
    RAYS.map(([a, y]) => `<line x1="50" y1="50" x2="50" y2="${y}" transform="rotate(${a} 50 50)"/>`).join("") + `</g></svg>`;

  // cursor de macOS (flecha negra con borde blanco), a 2x
  const cursor = id => `<div class="cur" id="${id}"><svg viewBox="0 0 17 25" width="40" height="58"><path d="M1.5 1.5v19.2l4.6-4.4 3 6.8 3.1-1.3-3-6.7h6.3z" fill="#000" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/></svg></div>`;

  const ico = {
    chat: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/></svg>',
    proj: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linejoin="round"><path d="M3 7h7l2 2h9v10H3z"/></svg>',
    art: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linejoin="round"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></svg>',
    code: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/></svg>',
    plus: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
    sliders: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.9" stroke-linecap="round"><path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/></svg>',
    clock: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/></svg>',
    up: '<svg viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 13V3M3.5 7.5L8 3l4.5 4.5"/></svg>',
    check: '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    pen: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l4-1 11-11-3-3L5 16z"/></svg>',
    cap: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linejoin="round"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/></svg>',
    cup: '<svg viewBox="0 0 24 24" fill="none" stroke="#5e5d59" stroke-width="1.8" stroke-linecap="round"><path d="M5 9h11v6a4 4 0 01-4 4H9a4 4 0 01-4-4zM16 11h2a2 2 0 010 4h-2"/></svg>',
    play: '<svg viewBox="0 0 24 24" width="46" height="46"><path d="M8 5.5v13l10.5-6.5z" fill="#1f1e1d"/></svg>',
    film: '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M10 9.5v5l4.5-2.5z" fill="#fff"/></svg>',
    folder: '<svg viewBox="0 0 34 28"><path d="M1 4a3 3 0 013-3h8l3 3h15a3 3 0 013 3v17a3 3 0 01-3 3H4a3 3 0 01-3-3z" fill="#5aa8f0"/><path d="M1 9h32v15a3 3 0 01-3 3H4a3 3 0 01-3-3z" fill="#7cc0f7"/></svg>',
  };

  // tecleo determinista: devuelve el HTML de los caracteres (spans .ch ocultos) y una función que los programa en el timeline
  const rnd = s => () => ((s = (s * 16807) % 2147483647) / 2147483647);
  function tecleo(texto) { return [...texto].map(c => `<span class="ch">${c === " " ? " " : c}</span>`).join(""); }
  function teclear(tl, contenedor, t0, t1, semilla = 7) {
    const chs = [...contenedor.querySelectorAll(".ch")], r = rnd(semilla);
    const w = chs.map((c, i) => (0.72 + 0.56 * r()) * (i && chs[i - 1].textContent === " " ? 1.4 : 1));
    const tot = w.reduce((a, b) => a + b, 0); let acc = 0;
    chs.forEach((c, i) => { tl.set(c, { display: "inline" }, t0 + (t1 - t0) * acc / tot); acc += w[i]; });
  }

  // cámara: el punto (fx, fy) del mundo queda en el centro de la pantalla; s = zoom; rx/ry/rz en grados
  function cam(tl, sel, t, dur, { fx, fy, s = 1, rx = 0, ry = 0, rz = 0, z = 0 }, ease = "power3.inOut") {
    const v = { transformOrigin: `${fx}px ${fy}px`, x: 540 - fx, y: 960 - fy, z, scale: s, rotationX: rx, rotationY: ry, rotation: rz };
    if (dur <= 0) tl.set(sel, v, t); else tl.to(sel, { ...v, duration: dur, ease }, t);
  }

  // posición de un elemento relativa a un ancestro (sin transformaciones)
  function pos(el, anc) {
    let x = 0, y = 0, e = el;
    while (e && e !== anc) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; }
    return { x, y, w: el.offsetWidth, h: el.offsetHeight, cx: x + el.offsetWidth / 2, cy: y + el.offsetHeight / 2 };
  }

  return { burst, cursor, ico, tecleo, teclear, cam, pos, rnd };
})();
