import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 15 · La landing de Aldaba en Safari (reemplaza 5:13.9–5:24.9 del montaje, sincronizada con lo que dice Dayanne):
#  0.96 "la página web" · 2.5 "con sus habitaciones" · 3.7 "sus precios" · 4.7 "sus reservas" · 5.7 "me encanta, miren esto"
#  7.7 "y tenemos acá" · 9.0 "botón de WhatsApp".
# Fotos reales CC0 (assets/aldaba_web/CREDITOS.md). Datos del brief: 14 habitaciones, Calle de la Media Luna, tarifas de temporada alta,
# desayuno típico y wifi, piscina en la terraza, reservas por WhatsApp con anticipo del 50 %.
# En el montaje Dayanne va arriba a la derecha: esa esquina no lleva nada importante.
from componentes import *  # noqa: E402,F403

DUR = 11.1
IMG = "assets/aldaba_web/"
WA = ('<svg width="{s}" height="{s}" viewBox="0 0 32 32"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.2-.6-.4z"/></svg>')
CAL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
PER = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-7 8-7s7 2.5 8 7"/></svg>'
CHK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

HAB = [("hab_estandar", "Estándar", "2 personas · cama doble", "$480.000"),
       ("hab_superior", "Superior con balcón", "2 personas · balcón a la calle", "$620.000"),
       ("hab_suite", "Suite con terraza", "2 adultos + 1 niño · terraza", "$890.000")]
cards = "".join(
    f'<div class="aw-card" id="aw-c{k}"><div class="aw-ph"><img src="{IMG}{f}.jpg" alt=""/></div>'
    f'<div class="aw-cb"><div class="aw-cn">{n}</div><div class="aw-cs">{s}</div>'
    f'<div class="aw-cf"><div class="aw-pr" id="aw-p{k}"><b>{p}</b><span>COP / noche</span></div>'
    f'<span class="aw-rb" id="aw-rb{k}">Reservar</span></div></div></div>'
    for k, (f, n, s, p) in enumerate(HAB))

PAGINA = f'''
<div class="aw">
  <div class="aw-nav" id="aw-nav">
    <div class="aw-logo"><b>Aldaba</b><span>HOTEL BOUTIQUE · GETSEMANÍ</span></div>
    <div class="aw-links"><span>Habitaciones</span><span>La casa</span><span>Terraza</span><span>Getsemaní</span><span>Contacto</span></div>
    <span class="aw-navb">Reservar</span>
  </div>
  <div class="aw-doc" id="aw-doc">
    <section class="aw-hero">
      <img class="aw-hero-img" id="aw-hero-img" src="{IMG}portada.jpg" alt=""/>
      <div class="aw-hero-g"></div>
      <div class="aw-hero-tx" id="aw-hero-tx">
        <div class="aw-k">CALLE DE LA MEDIA LUNA · CARTAGENA</div>
        <h1>Tu casa en el corazón de <i>Getsemaní</i></h1>
        <p>Catorce habitaciones en una casona colonial, con desayuno típico y piscina en la terraza.</p>
        <div class="aw-btns"><span class="aw-b1">Ver habitaciones</span><span class="aw-b2">{WA.format(s=18)} Escríbenos por WhatsApp</span></div>
      </div>
      <div class="aw-bk" id="aw-bk">
        <div class="aw-bkf"><small>LLEGADA</small><span>{CAL} 18 dic</span></div>
        <div class="aw-bkf"><small>SALIDA</small><span>{CAL} 21 dic</span></div>
        <div class="aw-bkf"><small>HUÉSPEDES</small><span>{PER} 2 adultos</span></div>
        <span class="aw-bkb">Ver disponibilidad</span>
      </div>
    </section>
    <section class="aw-rooms">
      <div class="aw-sh"><div><div class="aw-k aw-kd">HABITACIONES</div><h2>Elige tu <i>habitación</i></h2></div>
        <p>Tarifas por noche en temporada alta (15 dic – 15 ene). Incluyen desayuno típico y wifi.</p></div>
      <div class="aw-cards">{cards}</div>
    </section>
    <section class="aw-terr" id="aw-terr">
      <img class="aw-terr-img" id="aw-terr-img" src="{IMG}piscina.jpg" alt=""/>
      <div class="aw-terr-g"></div>
      <div class="aw-terr-tx" id="aw-terr-tx"><div class="aw-k">LA TERRAZA</div><h2>Piscina en la terraza,<br/><i>sol de Cartagena</i></h2></div>
      <div class="aw-mini">
        <div class="aw-m" id="aw-m0"><img src="{IMG}desayuno.jpg" alt=""/><div><b>Desayuno típico</b><span>incluido todas las mañanas</span></div></div>
        <div class="aw-m" id="aw-m1"><img src="{IMG}patio.jpg" alt=""/><div><b>Patio colonial</b><span>para leer y descansar</span></div></div>
        <div class="aw-m" id="aw-m2"><img src="{IMG}getsemani.jpg" alt=""/><div><b>Getsemaní a pie</b><span>calles, color y música</span></div></div>
      </div>
    </section>
  </div>
  <div class="aw-modal" id="aw-modal">
    <div class="aw-mdh"><img src="{IMG}hab_suite.jpg" alt=""/><div><small>RESERVAR</small><b>Suite con terraza</b><span>2 adultos + 1 niño</span></div></div>
    <div class="aw-mdr"><div class="aw-bkf"><small>LLEGADA</small><span>{CAL} jue 18 dic</span></div><div class="aw-bkf"><small>SALIDA</small><span>{CAL} dom 21 dic</span></div></div>
    <div class="aw-tot"><span>3 noches × $890.000</span><b>$2.670.000</b></div>
    <div class="aw-note">{CHK} Anticipo del 50 % por transferencia · confirmamos por escrito</div>
    <span class="aw-mdb">{WA.format(s=20)} Reservar por WhatsApp</span>
  </div>
  <div class="aw-chat" id="aw-chat">
    <div class="aw-chh"><span class="aw-cha">{WA.format(s=22)}</span><div><b>Aldaba Hotel Boutique</b><span>Responde en minutos</span></div></div>
    <div class="aw-chb">
      <div class="aw-typing" id="aw-typing"><i></i><i></i><i></i></div>
      <div class="aw-msg" id="aw-msg">¡Hola! Soy Aldaba. ¿Para qué fechas quieres venir? Te ayudo con tu reserva.</div>
    </div>
    <div class="aw-chi"><span>Escribe un mensaje…</span><span class="aw-chs">{WA.format(s=18)}</span></div>
  </div>
  <div class="aw-wa" id="aw-wa"><span class="aw-wal" id="aw-wal">Escríbenos por WhatsApp</span><span class="aw-wab" id="aw-wab">{WA.format(s=30)}</span></div>
</div>'''

CSS = '''
@font-face { font-family: "Cormorant"; src: url("fonts/cormorant_CormorantGaramond.ttf") format("truetype"); font-weight: 300 700; }
@font-face { font-family: "Cormorant"; src: url("fonts/cormorant_CormorantGaramond-Italic.ttf") format("truetype"); font-weight: 300 700; font-style: italic; }
.aw { position: absolute; inset: 0; overflow: hidden; background: #f4ede2; font-family: var(--font); color: #10302f;
  --pet: #0f4c4a; --pet2: #0b3a39; --arena: #e8d6b8; --arena2: #f4ede2; --oro: #c79a55; }
.aw i { font-style: italic; }
.aw-nav { position: absolute; left: 0; right: 0; top: 0; height: 68px; z-index: 20; display: flex; align-items: center; padding: 0 44px; gap: 40px;
  color: #fff; transition: none; }
.aw-nav.sol { background: rgba(244, 237, 226, .94); color: var(--pet); box-shadow: 0 1px 0 rgba(15, 76, 74, .12); }
.aw-logo { display: flex; flex-direction: column; line-height: 1; }
.aw-logo b { font: 600 30px "Cormorant", serif; letter-spacing: .01em; }
.aw-logo span { font-size: 9.5px; font-weight: 600; letter-spacing: .22em; opacity: .85; margin-top: 3px; }
.aw-links { display: flex; gap: 30px; font-size: 14.5px; font-weight: 600; margin-left: 40px; }
.aw-navb { margin-left: auto; padding: 10px 20px; border-radius: 999px; background: var(--arena); color: var(--pet2); font-size: 14px; font-weight: 800; }
.aw-doc { position: absolute; left: 0; top: 0; width: 1536px; }
.aw-hero { position: relative; height: 788px; overflow: hidden; background: #2a2018; }
.aw-hero-img { position: absolute; left: 0; top: -60px; width: 1536px; height: 900px; object-fit: cover; object-position: 50% 42%; transform-origin: 60% 40%; }
.aw-hero-g { position: absolute; inset: 0; background: linear-gradient(90deg, rgba(8, 34, 33, .82) 0%, rgba(8, 34, 33, .55) 38%, rgba(8, 34, 33, .05) 70%),
  linear-gradient(0deg, rgba(8, 34, 33, .55), rgba(8, 34, 33, 0) 40%); }
.aw-hero-tx { position: absolute; left: 70px; top: 190px; width: 640px; color: #fff; }
.aw-k { font-size: 12.5px; font-weight: 800; letter-spacing: .24em; color: var(--arena); }
.aw-kd { color: var(--oro); }
.aw-hero-tx h1 { font: 500 76px/1.0 "Cormorant", serif; letter-spacing: -.01em; margin: 18px 0 18px; }
.aw-hero-tx h1 i { color: var(--arena); font-weight: 500; }
.aw-hero-tx p { font-size: 19px; line-height: 1.5; color: rgba(255, 255, 255, .88); max-width: 520px; margin: 0; font-weight: 400; }
.aw-btns { display: flex; gap: 14px; margin-top: 30px; }
.aw-b1 { padding: 15px 26px; border-radius: 999px; background: var(--arena); color: var(--pet2); font-weight: 800; font-size: 15px; }
.aw-b2 { display: flex; align-items: center; gap: 9px; padding: 14px 24px; border-radius: 999px; border: 1.5px solid rgba(255, 255, 255, .7); color: #fff;
  font-weight: 700; font-size: 15px; }
.aw-bk { position: absolute; left: 70px; bottom: 54px; display: flex; align-items: stretch; gap: 0; background: #fff; border-radius: 18px; padding: 8px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, .25); }
.aw-bkf { display: flex; flex-direction: column; gap: 5px; padding: 10px 26px 10px 18px; border-right: 1px solid #ece4d6; }
.aw-bkf small { font-size: 10.5px; font-weight: 800; letter-spacing: .16em; color: #8a7f6c; }
.aw-bkf span { display: flex; align-items: center; gap: 8px; font-size: 16px; font-weight: 700; color: var(--pet); }
.aw-bkb { align-self: center; margin-left: 10px; padding: 15px 24px; border-radius: 12px; background: var(--pet); color: #fff; font-weight: 800; font-size: 15px; }
.aw-rooms { padding: 92px 70px 70px; background: var(--arena2); }
.aw-sh { display: flex; align-items: flex-end; justify-content: space-between; margin-bottom: 36px; }
.aw-sh h2, .aw-terr-tx h2 { font: 500 56px/1.02 "Cormorant", serif; margin: 12px 0 0; color: var(--pet2); }
.aw-sh h2 i { color: var(--oro); }
.aw-sh p { width: 420px; font-size: 16px; line-height: 1.5; color: #5d6a64; margin: 0 0 6px; }
.aw-cards { display: flex; gap: 26px; }
.aw-card { flex: 1; background: #fff; border-radius: 22px; overflow: hidden; box-shadow: 0 14px 36px rgba(15, 76, 74, .1); }
.aw-ph { height: 250px; overflow: hidden; }
.aw-ph img { width: 100%; height: 100%; object-fit: cover; display: block; }
.aw-cb { padding: 22px 24px 24px; }
.aw-cn { font: 600 31px "Cormorant", serif; color: var(--pet2); }
.aw-cs { font-size: 14.5px; color: #6b746f; margin-top: 4px; }
.aw-cf { display: flex; align-items: flex-end; justify-content: space-between; margin-top: 20px; }
.aw-pr { display: flex; flex-direction: column; transform-origin: 0 100%; }
.aw-pr b { font-size: 30px; font-weight: 800; letter-spacing: -.02em; color: var(--pet); }
.aw-pr span { font-size: 12.5px; color: #8a7f6c; font-weight: 600; }
.aw-rb { padding: 12px 20px; border-radius: 999px; background: var(--pet); color: #fff; font-size: 14px; font-weight: 800; }
.aw-terr { position: relative; height: 788px; overflow: hidden; background: #0b3a39; }
.aw-terr-img { position: absolute; left: 0; top: -40px; width: 1536px; height: 900px; object-fit: cover; object-position: 50% 60%; }
.aw-terr-g { position: absolute; inset: 0; background: linear-gradient(0deg, rgba(8, 34, 33, .85) 0%, rgba(8, 34, 33, .2) 55%, rgba(8, 34, 33, .1) 100%); }
.aw-terr-tx { position: absolute; left: 70px; bottom: 236px; color: #fff; }
.aw-terr-tx h2 { color: #fff; font-size: 64px; }
.aw-terr-tx h2 i { color: var(--arena); }
.aw-mini { position: absolute; left: 70px; right: 300px; bottom: 60px; display: flex; gap: 22px; }
.aw-m { flex: 1; display: flex; align-items: center; gap: 16px; padding: 12px; border-radius: 18px; background: rgba(255, 255, 255, .95); }
.aw-m img { width: 96px; height: 76px; object-fit: cover; border-radius: 12px; display: block; }
.aw-m b { display: block; font: 600 25px "Cormorant", serif; color: var(--pet2); }
.aw-m span { font-size: 13.5px; color: #6b746f; }
.aw-modal { position: absolute; left: 488px; top: 120px; width: 560px; z-index: 40; background: #fff; border-radius: 24px; padding: 22px;
  box-shadow: 0 40px 90px rgba(5, 25, 24, .4); opacity: 0; }
.aw-mdh { display: flex; gap: 18px; align-items: center; }
.aw-mdh img { width: 150px; height: 104px; border-radius: 14px; object-fit: cover; display: block; }
.aw-mdh small { font-size: 11px; font-weight: 800; letter-spacing: .18em; color: var(--oro); }
.aw-mdh b { display: block; font: 600 34px "Cormorant", serif; color: var(--pet2); line-height: 1.05; }
.aw-mdh span { font-size: 14px; color: #6b746f; }
.aw-mdr { display: flex; margin-top: 18px; border: 1px solid #ece4d6; border-radius: 14px; }
.aw-mdr .aw-bkf { flex: 1; }
.aw-mdr .aw-bkf:last-child { border-right: 0; }
.aw-tot { display: flex; justify-content: space-between; align-items: baseline; margin-top: 18px; font-size: 15px; color: #5d6a64; }
.aw-tot b { font-size: 28px; color: var(--pet); letter-spacing: -.02em; }
.aw-note { display: flex; align-items: center; gap: 8px; margin-top: 10px; padding: 10px 14px; border-radius: 12px; background: #eef5f1; color: #2f7a57;
  font-size: 13.5px; font-weight: 700; }
.aw-mdb { display: flex; align-items: center; justify-content: center; gap: 10px; margin-top: 16px; padding: 16px; border-radius: 14px; background: #25d366;
  color: #fff; font-size: 17px; font-weight: 800; }
.aw-dim { position: absolute; inset: 0; background: rgba(5, 25, 24, .45); z-index: 35; opacity: 0; }
.aw-wa { position: absolute; right: 34px; bottom: 30px; z-index: 50; display: flex; align-items: center; gap: 12px; }
.aw-wab { width: 66px; height: 66px; border-radius: 50%; background: #25d366; color: #fff; display: grid; place-items: center;
  box-shadow: 0 12px 30px rgba(37, 211, 102, .45); }
.aw-wab svg { display: block; }
.aw-wal { padding: 12px 18px; border-radius: 999px; background: #fff; color: #10302f; font-size: 15px; font-weight: 800; box-shadow: 0 10px 26px rgba(0, 0, 0, .15);
  opacity: 0; white-space: nowrap; }
.aw-chat { position: absolute; right: 34px; bottom: 112px; width: 360px; z-index: 50; border-radius: 22px; overflow: hidden; background: #efe7dc;
  box-shadow: 0 30px 70px rgba(5, 25, 24, .35); opacity: 0; transform-origin: 100% 100%; }
.aw-chh { display: flex; align-items: center; gap: 12px; padding: 16px 18px; background: #075e54; color: #fff; }
.aw-cha { width: 42px; height: 42px; border-radius: 50%; background: #25d366; display: grid; place-items: center; }
.aw-cha svg { display: block; }
.aw-chh b { display: block; font-size: 16px; }
.aw-chh span { font-size: 12.5px; opacity: .85; }
.aw-chb { min-height: 120px; padding: 18px; position: relative; }
.aw-typing { display: inline-flex; gap: 5px; padding: 12px 14px; border-radius: 14px; background: #fff; }
.aw-typing i { width: 7px; height: 7px; border-radius: 50%; background: #9aa5a0; display: block; }
.aw-msg { position: absolute; left: 18px; right: 40px; top: 18px; padding: 12px 14px; border-radius: 4px 14px 14px 14px; background: #fff; font-size: 15px;
  line-height: 1.45; color: #1f2c2a; opacity: 0; box-shadow: 0 1px 1px rgba(0, 0, 0, .06); }
.aw-chi { display: flex; align-items: center; justify-content: space-between; margin: 0 12px 12px; padding: 10px 10px 10px 16px; border-radius: 999px;
  background: #fff; color: #9aa5a0; font-size: 14px; }
.aw-chs { width: 36px; height: 36px; border-radius: 50%; background: #25d366; color: #fff; display: grid; place-items: center; }
.aw-chs svg { display: block; }
'''

CUERPO = pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha="vie 30 oct", hora="11:58")
    + f'<div class="app">{safari("sf", "index.html", PAGINA.replace("<div class=\"aw-modal\"", "<div class=\"aw-dim\" id=\"aw-dim\"></div><div class=\"aw-modal\""), tinte="#f4ede2")}</div>'
    + CURSOR("cur"))

escribir("15_landing_aldaba", DUR, escena("s", 0, DUR, CUERPO), css_extra=CSS)
