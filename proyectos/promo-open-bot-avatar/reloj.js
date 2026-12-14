// Reloj virtual: el render (render.js) mueve la línea de tiempo GSAP con seek(); los avatares del repo animan con
// performance.now() y requestAnimationFrame. Aquí los dos se atan al tiempo de la línea de tiempo, así cada fotograma
// sale igual siempre (los avatares son deterministas: "no wall clock, no Math.random").
// Debe cargarse ANTES que open-bot-avatar.
(() => {
  window.__T = 0;   // segundos de la composición (lo escribe el driver en cada rAF)
  const real = performance.now.bind(performance);
  performance.now = () => window.__T * 1000;
  const raf = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = cb => raf(() => cb(window.__T * 1000));
  window.__realNow = real;
})();
