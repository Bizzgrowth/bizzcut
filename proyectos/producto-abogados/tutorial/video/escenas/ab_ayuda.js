// Barra de direcciones de Safari sin teclear: al hacer clic en el menú del panel, la dirección cambia con la página.
function URLS(M, sid) {
  const { tl } = M;
  let cur = document.querySelector(`#${sid}-dom`);
  return (t, txt) => {
    const n = cur.cloneNode(false);
    n.removeAttribute("id"); n.textContent = txt; n.style.display = "none";
    cur.parentNode.insertBefore(n, cur.nextSibling);
    tl.set(cur, { display: "none" }, t); tl.set(n, { display: "block" }, t);
    cur = n;
  };
}
