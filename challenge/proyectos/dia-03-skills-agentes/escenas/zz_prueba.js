Motor.iniciar("escena", M => {
  ["#l2","#l3","#l4"].forEach(s => gsap.set(s, {opacity: 0}));
  M.tl.set("#l1", {opacity: 0}, 1); M.tl.set("#l2", {opacity: 1}, 1);
  M.tl.set("#l2", {opacity: 0}, 2); M.tl.set("#l3", {opacity: 1}, 2);
  M.tl.set("#l3", {opacity: 0}, 3); M.tl.set("#l4", {opacity: 1}, 3);
});
