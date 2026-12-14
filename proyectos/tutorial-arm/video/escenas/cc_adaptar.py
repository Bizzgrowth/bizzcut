# Transcript de Claude Code de la personalización (lo usan 05_adaptar y 08b_resultado).
from v3 import *  # noqa: F401,F403
from vs import *  # noqa: F401,F403
import html as H

ASK = ("Adapta el proyecto a mi inmobiliaria: Ceiba Propiedades, en el Valle de Aburrá. Nombre y logo propios, paleta verde y dorada, "
       "tipografía Montserrat, textos para la zona, filtros por municipio y barrio, y la marca en la ficha de cada inmueble.")


def dif(gid, nombre, ruta, resumen, filas, did):
    """Update de Claude Code con su diff (filas: (n, signo, texto))."""
    fs = ""
    for i, (n, sg, tx) in enumerate(filas):
        cls = "dl-add" if sg == "+" else "dl-del"
        col = "dfa" if sg == "+" else "dfr"
        fs += tl_(f'     <span class="gr">{n:>4}</span> <span class="{col}">{sg}</span> {H.escape(tx)}', cls, f"{gid}-d{i}")
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'{dot(did)} <b>{nombre}</b>({ruta})', "", f"{gid}-1")
            + f'<div class="h" id="{gid}-res">' + tl_(f'  {G}└</span>  {resumen}') + fs + '</div></div>')


PREVIO = ('<div id="g-ban">' + banner() + '</div>'
         + tl_(f'<span class="umsg">❯ {ASK}</span>', "w h", "t-u")
         + herramienta("g-rd", "Read", "apps/web/src/features/public-catalog/catalog-hero.tsx", [f"{G}Read 159 lines</span>"], "d-rd")
         + herramienta("g-lg", "Write", "apps/web/public/brand/ceiba/logo.svg", ["Wrote 8 lines · logo de Ceiba (árbol de ceiba, verde y dorado)"], "d-lg")
         + dif("g-th", "Update", "apps/web/src/styles/theme.css", "Updated with 14 additions and 6 removals", [
             (23, "-", "--primary: oklch(0.4 0.095 260);"), (23, "+", "--primary: oklch(0.42 0.09 158);"),
             (128, "+", '@font-face { font-family: "Montserrat Ceiba"; src: url("/fonts/montserrat-var.ttf"); }'),
             (140, "-", '--font-serif: "Newsreader Variable", Georgia, serif;'),
             (140, "+", '--font-serif: "Montserrat Ceiba", "Inter Variable", sans-serif;')], "d-th")
         + dif("g-he", "Update", "apps/web/src/features/public-catalog/catalog-hero.tsx", "Updated with 37 additions and 7 removals", [
             (18, "+", "export const MUNICIPIOS = ['Medellín', 'Envigado', 'Sabaneta', 'Itagüí', 'Bello']"),
             (19, "+", "export const BARRIOS = ['El Poblado', 'Laureles', 'Belén', 'Envigado Centro']"),
             (73, "-", '<section className="… bg-[oklch(0.2_0.045_262)] text-white">'),
             (73, "+", '<section className="… bg-[oklch(0.3_0.07_160)] text-white">'),
             (138, "+", 'placeholder="Barrio o municipio del Valle de Aburrá"')], "d-he")
         + herramienta("g-fi", "Update", "apps/web/src/features/public-catalog/property-detail-page.tsx",
                       ["Updated with 11 additions · franja de marca con el logo en la ficha"], "d-fi")
         + herramienta("g-db", "Bash", "psql -c \"UPDATE tenants SET name='Ceiba Propiedades', logo_url='/brand/ceiba/logo.svg', public_settings=…\"",
                       ["UPDATE 1 · Andina Propiedades → Ceiba Propiedades · titular: «Tu próximo hogar en el Valle de Aburrá.»"], "d-db")
         + '<div class="h" id="g-ans">' + tl_("")
         + tl_('● Listo. Tu inmobiliaria ahora es <b>Ceiba Propiedades</b>, en el portal y en el panel:', "", "a-0")
         + tl_('  - Nombre, logo nuevo, paleta verde y dorada y tipografía Montserrat', "", "a-1")
         + tl_('  - Portal con textos del Valle de Aburrá y filtros por municipio y barrio', "", "a-2")
         + tl_('  - Ficha de cada inmueble con la franja de la marca · 4 archivos', "", "a-3")
         + '</div>'
)
COLA = (f'<div class="h" id="t-spin">{tl_("")}{tl_(spinner("sp", "Working… <span class=gr>(esc to interrupt)</span>"))}</div>'
         + '<div id="t-inw">' + tl_("")
         + input_box(f'❯ <span class="tw" id="t-ask">{ASK}</span><span class="caret"></span>', "t-in") + '</div>')
