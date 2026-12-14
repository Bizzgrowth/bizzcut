Motor.iniciar("escena", (M) => {
  M.up("#s-a .kicker", 0.3);
  M.up("#s-a .big", 0.6);
  M.aterriza("#cw", "#ck", 1.2, -400);
  M.blink("ck", 2.6);
});
