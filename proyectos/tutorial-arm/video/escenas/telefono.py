# Celular genérico de pantalla completa (sin logos de marca) con WhatsApp en modo claro, estilo iOS.
# Todo es ilustrativo: números, nombres y mensajes ficticios.

CSS_PH = """
.ph { position:absolute; width:400px; height:860px; border-radius:66px; background:#2b2b2e; padding:11px;
      box-shadow: 0 40px 90px rgba(60,45,30,.28), 0 6px 18px rgba(60,45,30,.18), inset 0 0 0 2px #4a4a4e, inset 0 0 0 5px #1b1b1d; }
.ph:before, .ph:after { content:""; position:absolute; width:4px; border-radius:2px; background:#3c3c40; }
.ph:before { left:-4px; top:170px; height:64px; box-shadow: 0 84px 0 #3c3c40; }
.ph:after { right:-4px; top:220px; height:96px; }
.ph-scr { position:relative; width:100%; height:100%; border-radius:56px; overflow:hidden; background:#fff; font-family: var(--ui); color:#111; }
.ph-island { position:absolute; top:11px; left:50%; width:116px; height:34px; margin-left:-58px; border-radius:20px; background:#000; z-index:30; }
.ph-sb { position:absolute; top:0; left:0; right:0; height:52px; display:flex; justify-content:space-between; align-items:center;
         padding: 4px 30px 0 46px; font: 600 16px var(--ui); z-index:29; color:#111; }
.ph-sb.w { color:#fff; } .ph-sb svg { display:block; }
.ph-sb .r { display:flex; gap:6px; align-items:center; }
.wa { position:absolute; inset:0; padding-top:52px; background:#f2f2f7; }
.wa-h1 { font: 700 32px var(--ui); letter-spacing:-.02em; padding: 6px 18px 8px; }
.wa-se { margin: 0 16px 14px; height:36px; border-radius:11px; background:#e3e3e8; color:#8a8a8e; font: 400 16px var(--ui); display:flex; align-items:center; gap:7px; padding: 0 10px; }
.wa-g { margin: 0 16px 18px; background:#fff; border-radius:12px; overflow:hidden; }
.wa-pf { display:flex; align-items:center; gap:13px; padding: 12px 14px; }
.wa-av { width:56px; height:56px; border-radius:50%; display:grid; place-items:center; color:#fff; font: 700 20px var(--ui); flex:none; }
.wa-pf b { display:block; font: 600 18px var(--ui); } .wa-pf span { font: 400 14px var(--ui); color:#8a8a8e; }
.wa-r { display:flex; align-items:center; gap:13px; height:46px; padding-left:14px; position:relative; font: 400 16px var(--ui); }
.wa-r + .wa-r:before { content:""; position:absolute; left:55px; right:0; top:0; height:1px; background:#e5e5ea; }
.wa-ic { width:29px; height:29px; border-radius:7px; display:grid; place-items:center; flex:none; }
.wa-r .ch { margin-left:auto; margin-right:14px; color:#c4c4c7; font: 400 22px var(--ui); }
.wa-r.on { background:#e5e5ea; }
.wa-tb { position:absolute; left:0; right:0; bottom:0; height:84px; background:rgba(249,249,249,.96); border-top:1px solid #dcdce0;
         display:flex; justify-content:space-around; padding-top:8px; }
.wa-tb div { display:flex; flex-direction:column; align-items:center; gap:3px; font: 500 10.5px var(--ui); color:#8a8a8e; width:70px; }
.wa-tb div.on { color:#111; }
.wa-nav { height:46px; display:flex; align-items:center; justify-content:center; position:relative; font: 600 17px var(--ui); }
.wa-nav .bk { position:absolute; left:10px; display:flex; align-items:center; gap:2px; font: 400 17px var(--ui); color:#111; }
.wa-hero { display:flex; flex-direction:column; align-items:center; text-align:center; padding: 22px 28px 6px; gap: 14px; }
.wa-hero b { font: 600 19px var(--ui); } .wa-hero span { font: 400 14px var(--ui); color:#6b6b70; line-height:1.35; }
.wa-btn { margin: 14px 16px 26px; height:50px; border-radius:25px; background:#1daa61; color:#fff; display:grid; place-items:center; font: 600 17px var(--ui); }
.wa-cap { margin: 0 32px 7px; font: 400 13px var(--ui); color:#6b6b70; text-transform: uppercase; letter-spacing:.02em; }
.wa-dev { display:flex; align-items:center; gap:13px; padding: 11px 14px; }
.wa-dev b { display:block; font: 500 16px var(--ui); } .wa-dev span { font: 400 13.5px var(--ui); color:#1daa61; }
.wa-foot { margin: 0 32px; font: 400 13px var(--ui); color:#6b6b70; line-height:1.35; }
.qcam { position:absolute; inset:0; background:#0b0b0c; overflow:hidden; }
.qc-bg { position:absolute; left:-40px; right:-40px; top:0; bottom:0; background: radial-gradient(ellipse at 50% 45%, #5c5f66 0%, #2b2d31 55%, #121214 100%); }
.qc-qr { position:absolute; left:50%; top:50%; width:250px; height:250px; margin:-140px 0 0 -125px; background:#fff; border-radius:10px; padding:10px;
          transform: perspective(700px) rotateX(9deg) rotateZ(-2deg); filter: blur(.3px) brightness(.97); }
.qc-qr img { width:100%; height:100%; display:block; }
.qc-vf { position:absolute; left:50%; top:50%; width:262px; height:262px; margin:-146px 0 0 -131px; border-radius:20px; box-shadow: 0 0 0 999px rgba(0,0,0,.52); }
.qc-vf i { position:absolute; width:44px; height:44px; border: 5px solid #fff; }
.qc-vf i:nth-child(1) { left:-4px; top:-4px; border-right:0; border-bottom:0; border-radius: 20px 0 0 0; }
.qc-vf i:nth-child(2) { right:-4px; top:-4px; border-left:0; border-bottom:0; border-radius: 0 20px 0 0; }
.qc-vf i:nth-child(3) { left:-4px; bottom:-4px; border-right:0; border-top:0; border-radius: 0 0 0 20px; }
.qc-vf i:nth-child(4) { right:-4px; bottom:-4px; border-left:0; border-top:0; border-radius: 0 0 20px 0; }
.qc-ln { position:absolute; left:14px; right:14px; top:10px; height:3px; border-radius:2px; background:#21c063; box-shadow: 0 0 14px 3px rgba(33,192,99,.7); }
.qc-t { position:absolute; top:64px; left:0; right:0; text-align:center; color:#fff; font: 600 17px var(--ui); }
.qc-x { position:absolute; top:60px; left:20px; color:#fff; font: 300 30px var(--ui); line-height:1; }
.qc-b { position:absolute; bottom:110px; left:40px; right:40px; text-align:center; color:#fff; font: 400 15px var(--ui); line-height:1.4; }
.qc-ok { position:absolute; left:50%; top:50%; width:96px; height:96px; margin:-64px 0 0 -48px; border-radius:50%; background:#21c063; display:grid; place-items:center;
          box-shadow: 0 10px 30px rgba(33,192,99,.5); }
.tap { position:absolute; width:46px; height:46px; margin:-23px 0 0 -23px; border-radius:50%; background:rgba(40,40,45,.22); border: 2px solid rgba(255,255,255,.7); opacity:0; z-index:40; }
/* chat */
.ch-w { position:absolute; inset:0; background:#efeae2; }
.ch-h { position:absolute; left:0; right:0; top:0; height:104px; padding-top:52px; background:#f7f7f7; border-bottom:1px solid #dedede; display:flex; align-items:center; gap:9px; padding-left:8px; z-index:5; }
.ch-h .bk { color:#111; font: 400 30px var(--ui); margin-top:-4px; } .ch-h .n { font: 600 16.5px var(--ui); } .ch-h .s { font: 400 12.5px var(--ui); color:#6b6b70; }
.ch-h .ico { margin-left:auto; display:flex; gap:22px; padding-right:20px; }
.ch-av { width:38px; height:38px; border-radius:50%; background:#fff; display:grid; place-items:center; border:1px solid #e3e3e3; flex:none; }
.ch-av img { width:22px; }
.ch-m { position:absolute; left:0; right:0; top:104px; bottom:84px; padding: 12px 12px 8px; display:flex; flex-direction:column; justify-content:flex-end; gap:6px; overflow:hidden; }
.ch-day { align-self:center; background:#fff; border-radius:8px; padding: 4px 10px; font: 500 12px var(--ui); color:#55595f; margin-bottom:6px; box-shadow:0 1px .5px rgba(0,0,0,.13); }
.bb { max-width: 296px; padding: 7px 10px 6px; border-radius:12px; font: 400 15.5px/1.32 var(--ui); color:#111; position:relative; box-shadow: 0 1px .5px rgba(0,0,0,.13); }
.bb.in { align-self:flex-start; background:#fff; border-top-left-radius:4px; }
.bb.out { align-self:flex-end; background:#d9fdd3; border-top-right-radius:4px; }
.bb .tm { float:right; margin: 7px 0 -3px 10px; font: 400 11px var(--ui); color:#667781; display:inline-flex; align-items:center; gap:3px; }
.bb b { font-weight:700; }
.ch-typ { align-self:flex-start; background:#fff; border-radius:12px; border-top-left-radius:4px; padding: 11px 14px; display:flex; gap:5px; box-shadow: 0 1px .5px rgba(0,0,0,.13); }
.ch-typ i { width:8px; height:8px; border-radius:50%; background:#9aa0a6; }
.ch-in { position:absolute; left:0; right:0; bottom:0; height:84px; background:#f7f7f7; border-top:1px solid #dedede; display:flex; align-items:flex-start; gap:12px; padding: 9px 14px 0; }
.ch-in .f { flex:1; height:34px; border-radius:17px; background:#fff; border:1px solid #dedede; }
.ph-lbl { position:absolute; font: 700 24px var(--font); color:#6b7078; letter-spacing:.01em; }
"""

BAT = ('<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="currentColor" opacity=".4"/>'
       '<rect x="2" y="2" width="18" height="9" rx="2" fill="currentColor"/><path d="M25 4.5v4c.8-.3 1.3-1.1 1.3-2s-.5-1.7-1.3-2z" fill="currentColor" opacity=".4"/></svg>')
SIG = ('<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/>'
       '<rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>')
WIFI = ('<svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor"><path d="M8.5 2.3c2.4 0 4.6.9 6.2 2.5l1.2-1.2A10.4 10.4 0 008.5.6 10.4 10.4 0 001.1 3.6l1.2 1.2a8.7 8.7 0 016.2-2.5z"/>'
        '<path d="M8.5 5.6c1.5 0 2.9.6 3.9 1.6l1.2-1.2a7.2 7.2 0 00-10.2 0l1.2 1.2c1-1 2.4-1.6 3.9-1.6z"/><path d="M8.5 8.9c.6 0 1.2.3 1.7.7L8.5 11.4 6.8 9.6c.5-.4 1.1-.7 1.7-.7z"/></svg>')


def barra(hora, blanco=False, sid=""):
    i = f' id="{sid}"' if sid else ""
    return f'<div class="ph-sb{" w" if blanco else ""}"{i}><span>{hora}</span><span class="r">{SIG}{WIFI}{BAT}</span></div>'


def telefono(pid, pantallas, hora, x, y, barra_blanca_id=""):
    """pantallas: HTML de las pantallas (absolutas, una encima de otra)."""
    extra = barra(hora, True, barra_blanca_id) if barra_blanca_id else ""
    return (f'<div class="ph" id="{pid}" style="left:{x}px;top:{y}px"><div class="ph-scr">{pantallas}'
            f'{barra(hora, sid=pid + "-sb")}{extra}<div class="ph-island"></div>'
            f'<div class="tap" id="{pid}-tap"></div></div></div>')


def _ic(color, glifo):
    return f'<span class="wa-ic" style="background:{color}">{glifo}</span>'


W = 'fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
G_LISTA = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><path d="M5 4h9M5 8.5h9M5 13h9"/><circle cx="2" cy="4" r=".6" fill="#fff"/><circle cx="2" cy="8.5" r=".6" fill="#fff"/><circle cx="2" cy="13" r=".6" fill="#fff"/></svg>'
G_DIF = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><path d="M2 7v3h3l6 4V3L5 7z"/><path d="M13.5 6.5a3 3 0 010 4"/></svg>'
G_STAR = '<svg width="17" height="17" viewBox="0 0 17 17" fill="#fff"><path d="M8.5 1.5l2.1 4.4 4.8.6-3.5 3.3.9 4.8-4.3-2.4-4.3 2.4.9-4.8L1.6 6.5l4.8-.6z"/></svg>'
G_LAP = f'<svg width="18" height="17" viewBox="0 0 18 17" {W}><rect x="3" y="3" width="12" height="8.5" rx="1.2"/><path d="M1 14h16"/></svg>'
G_KEY = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><circle cx="5.5" cy="8.5" r="3"/><path d="M8.5 8.5H15M12.5 8.5v2.5M15 8.5v2"/></svg>'
G_LOCK = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><rect x="3.5" y="7.5" width="10" height="7" rx="1.5"/><path d="M5.5 7.5V5a3 3 0 016 0v2.5"/></svg>'
G_CHAT = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><path d="M2.5 13.5l1-3A6 6 0 118.5 14a6 6 0 01-3-.8z"/></svg>'
G_BELL = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><path d="M4 12V7.5a4.5 4.5 0 019 0V12l1.3 1.5H2.7zM7 15.2h3"/></svg>'
G_DATA = f'<svg width="17" height="17" viewBox="0 0 17 17" {W}><path d="M5 2.5v12M2.5 12l2.5 2.5L7.5 12M12 14.5v-12M9.5 5L12 2.5 14.5 5"/></svg>'
TB = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'


def _tab(n, svg, on=False):
    return f'<div class="{"on" if on else ""}"><svg width="26" height="24" viewBox="0 0 26 24" {TB}>{svg}</svg>{n}</div>'


TABBAR = ('<div class="wa-tb">' + _tab("Novedades", '<circle cx="13" cy="12" r="8" stroke-dasharray="4 2.2"/><circle cx="13" cy="12" r="4.5"/>')
          + _tab("Llamadas", '<path d="M7 3.5l3 3.5-2 2.4a12 12 0 006.6 6.6l2.4-2 3.5 3-2 3C11 20 5 14 4 5.5z"/>')
          + _tab("Comunidades", '<circle cx="9" cy="9" r="3.2"/><circle cx="17.5" cy="9.5" r="2.6"/><path d="M3.5 19c.6-3.4 2.8-5.3 5.5-5.3s4.9 1.9 5.5 5.3M15 14.2c2.6-.5 5 1 5.6 4.8"/>')
          + _tab("Chats", '<path d="M4.5 19.5l1.3-3.8A8 8 0 1113 20a8 8 0 01-4.2-1.2z"/>')
          + '<div class="on"><svg width="26" height="24" viewBox="0 0 26 24" fill="currentColor"><path d="M13 2.5l2 1.2 2.3-.3.9 2.1 2.1.9-.3 2.3 1.2 2-1.2 2 .3 2.3-2.1.9-.9 2.1-2.3-.3-2 1.2-2-1.2-2.3.3-.9-2.1-2.1-.9.3-2.3-1.2-2 1.2-2-.3-2.3 2.1-.9.9-2.1 2.3.3z"/>'
          '<circle cx="13" cy="12" r="3.3" fill="#f9f9f9"/></svg>Ajustes</div></div>')


def wa_ajustes(sid, nombre="Andina Propiedades", iniciales="AP"):
    filas1 = [("r-lis", "#34a7f0", G_LISTA, "Listas"), ("r-dif", "#21c063", G_DIF, "Mensajes de difusión"),
              ("r-des", "#f5b800", G_STAR, "Mensajes destacados"), ("r-dis", "#00a5a0", G_LAP, "Dispositivos vinculados")]
    filas2 = [("r-cta", "#3478f6", G_KEY, "Cuenta"), ("r-pri", "#00a5d6", G_LOCK, "Privacidad"), ("r-cha", "#21c063", G_CHAT, "Chats"),
              ("r-not", "#ff3b30", G_BELL, "Notificaciones"), ("r-alm", "#21c063", G_DATA, "Almacenamiento y datos")]
    f = lambda fs: "".join(f'<div class="wa-r" id="{sid}-{i}">{_ic(c, g)}<span>{t}</span><span class="ch">›</span></div>' for i, c, g, t in fs)
    lupa = '<svg width="15" height="15" viewBox="0 0 15 15" fill="none" stroke="#8a8a8e" stroke-width="1.7"><circle cx="6.3" cy="6.3" r="4.8"/><path d="M10 10l3.6 3.6"/></svg>'
    return (f'<div class="wa" id="{sid}"><div class="wa-h1">Ajustes</div><div class="wa-se">{lupa}Buscar</div>'
            f'<div class="wa-g"><div class="wa-pf"><div class="wa-av" style="background:#4a866e">{iniciales}</div><div><b>{nombre}</b><span>Disponible</span></div></div></div>'
            f'<div class="wa-g">{f(filas1)}</div><div class="wa-g">{f(filas2)}</div>{TABBAR}</div>')


ILUS = ('<svg width="190" height="120" viewBox="0 0 190 120"><rect x="20" y="14" width="118" height="78" rx="6" fill="#e7f8ee" stroke="#1daa61" stroke-width="3"/>'
        '<path d="M6 100h146l-8 8H14z" fill="#1daa61"/><rect x="132" y="38" width="46" height="76" rx="8" fill="#fff" stroke="#1daa61" stroke-width="3"/>'
        '<circle cx="155" cy="104" r="3" fill="#1daa61"/><path d="M54 52l14 13 26-26" fill="none" stroke="#1daa61" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
BACK = '<svg width="12" height="20" viewBox="0 0 12 20" fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round"><path d="M10 2L2 10l8 8"/></svg>'


def wa_dispositivos(sid, con_dispositivo_id):
    dev = (f'<div class="wa-dev" id="{con_dispositivo_id}">{_ic("#8e8e93", G_LAP)}<div><b>Evolution API</b><span>Activo ahora</span></div></div>')
    return (f'<div class="wa" id="{sid}"><div class="wa-nav"><span class="bk">{BACK}&nbsp;Ajustes</span>Dispositivos vinculados</div>'
            f'<div class="wa-hero">{ILUS}<b>Usa WhatsApp en otros dispositivos</b><span>Usa WhatsApp en navegadores web, computadoras y otros dispositivos.</span></div>'
            f'<div class="wa-btn" id="{sid}-btn">Vincular un dispositivo</div>'
            f'<div class="wa-cap">Estado de los dispositivos</div>'
            f'<div class="wa-g"><div class="wa-pf" id="{sid}-vacio" style="font:400 15px var(--ui);color:#6b6b70">Toca un dispositivo para cerrar la sesión.</div>{dev}</div>'
            f'<div class="wa-foot">Tus mensajes personales están cifrados de extremo a extremo en todos tus dispositivos.</div></div>')


CHECK = '<svg width="50" height="50" viewBox="0 0 50 50" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 26l9 9 18-20"/></svg>'


def wa_camara(sid, qr="capturas/qr_crop.png"):
    return (f'<div class="qcam" id="{sid}"><div class="qc-bg"></div><div class="qc-qr" id="{sid}-qr"><img src="{qr}" alt=""/></div>'
            f'<div class="qc-vf" id="{sid}-vf"><i></i><i></i><i></i><i></i><div class="qc-ln" id="{sid}-ln"></div></div>'
            f'<div class="qc-x">×</div><div class="qc-t">Escanea el código QR</div>'
            f'<div class="qc-b">Apunta tu teléfono a la pantalla de la computadora para escanear el código QR.</div>'
            f'<div class="qc-ok" id="{sid}-ok">{CHECK}</div></div>')


TICKS = ('<svg width="17" height="11" viewBox="0 0 17 11" fill="none" stroke="#53bdeb" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M1 6l3 3 6-7.5M7.5 8.6l.9.9 6-7.5"/></svg>')
ICO_VID = '<svg width="24" height="16" viewBox="0 0 24 16" fill="none" stroke="#111" stroke-width="1.7" stroke-linejoin="round"><rect x="1" y="2" width="15" height="12" rx="3"/><path d="M16 6.5l6-3.5v10l-6-3.5z"/></svg>'
ICO_TEL = '<svg width="19" height="19" viewBox="0 0 19 19" fill="none" stroke="#111" stroke-width="1.7" stroke-linejoin="round"><path d="M4.5 1.5l3 3.5-2 2.4a11 11 0 006 6l2.4-2 3.5 3-1.6 2.6C9.5 17 2 9.5 1.9 3.1z"/></svg>'


def burbuja(bid, lado, html, hora, ticks=False):
    t = TICKS if ticks else ""
    return f'<div class="bb {lado}" id="{bid}">{html}<span class="tm">{hora}{t}</span></div>'


def wa_chat(sid, nombre, avatar_html, mensajes_html, estado_id):
    plus = '<svg width="22" height="22" viewBox="0 0 22 22" stroke="#111" stroke-width="1.8" stroke-linecap="round"><path d="M11 3v16M3 11h16"/></svg>'
    camara = '<svg width="24" height="20" viewBox="0 0 24 20" fill="none" stroke="#111" stroke-width="1.7" stroke-linejoin="round"><path d="M2 6.5A2.5 2.5 0 014.5 4H7l2-2.5h6L17 4h2.5A2.5 2.5 0 0122 6.5v9a2.5 2.5 0 01-2.5 2.5h-15A2.5 2.5 0 012 15.5z"/><circle cx="12" cy="10.5" r="4"/></svg>'
    mic = '<svg width="16" height="22" viewBox="0 0 16 22" fill="none" stroke="#111" stroke-width="1.7" stroke-linecap="round"><rect x="4.5" y="1" width="7" height="13" rx="3.5"/><path d="M1.5 10.5a6.5 6.5 0 0013 0M8 17v4"/></svg>'
    return (f'<div class="ch-w" id="{sid}"><div class="ch-h"><span class="bk">‹</span><span class="ch-av">{avatar_html}</span>'
            f'<div><div class="n">{nombre}</div><div class="s" id="{estado_id}">en línea</div></div><span class="ico">{ICO_VID}{ICO_TEL}</span></div>'
            f'<div class="ch-m" id="{sid}-m">{mensajes_html}</div>'
            f'<div class="ch-in">{plus}<span class="f"></span>{camara}{mic}</div></div>')
