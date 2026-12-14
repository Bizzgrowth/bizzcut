# Catálogo de Calzado Rivera (fuente única): genera el Excel que «entrega la tienda» y el arreglo CATALOGO del script.
import json, os, sys, shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
T = ["35", "36", "37", "38", "39", "40", "41", "42"]
# [prefijo, nombre, categoría, precio, descripción, sinónimos, foto, color de la foto, {color: [pares por talla 35..42]}]
CAT = [
  ["TBC", "Tenis Blancos Clásicos", "Tenis", 189900, "Tenis de cuero blanco con suela de caucho cosida y plantilla acolchada. Combinan con todo.",
   ["tenis blancos", "tenis de cuero", "zapatillas blancas", "tenis blanco"], "tenis-blancos-clasicos.jpg", "Blanco",
   {"Blanco": [6, 8, 11, 14, 15, 12, 9, 6]}],
  ["TLO", "Tenis de Lona", "Tenis", 119900, "Tenis de lona de caña baja, puntera de caucho y cordones de algodón.",
   ["tenis de lona", "tenis de tela", "tenis casuales"], "tenis-de-lona.jpg", "Azul noche",
   {"Azul noche": [6, 7, 9, 11, 12, 10, 8, 6], "Blanco": [7, 8, 10, 12, 12, 11, 8, 6]}],
  ["TRN", "Tenis Running Ligero", "Tenis", 229900, "Tenis para correr con capellada en malla transpirable y entresuela de espuma liviana.",
   ["tenis para correr", "running", "tenis deportivos"], "tenis-running-ligero.jpg", "Gris grafito",
   {"Gris grafito": [6, 7, 9, 10, 12, 12, 10, 7], "Negro": [6, 7, 9, 11, 12, 12, 10, 7]}],
  ["TPL", "Tenis de Plataforma", "Tenis", 209900, "Tenis de cuero con plataforma de 4 cm y suela antideslizante.",
   ["tenis de plataforma", "tenis altos", "plataforma"], "tenis-de-plataforma.jpg", "Blanco hueso",
   {"Blanco hueso": [8, 10, 12, 12, 10, 8, 6, 0]}],
  ["MOC", "Mocasín de Gamuza", "Mocasines", 219900, "Mocasín en gamuza con herraje metálico y suela de cuero. Para la oficina o el fin de semana.",
   ["mocasin", "mocasines", "zapato sin cordones"], "mocasin-de-gamuza.jpg", "Miel",
   {"Miel": [6, 8, 9, 11, 11, 10, 8, 6], "Negro": [6, 7, 9, 10, 11, 10, 8, 6]}],
  ["OXF", "Zapato Oxford de Cuero", "Zapatos", 249900, "Oxford de cuero liso con cordones y suela de goma. El clásico formal.",
   ["oxford", "zapato formal", "zapato de vestir", "zapato de cordones"], "zapato-oxford.jpg", "Café",
   {"Café": [6, 6, 7, 9, 11, 12, 10, 8], "Negro": [6, 6, 8, 10, 12, 12, 10, 8]}],
  ["BCH", "Botín Chelsea", "Botas y botines", 279900, "Botín Chelsea de cuero con elástico lateral y tira para calzar. Suela de caucho.",
   ["botin", "chelsea", "botin de cuero", "botas cortas"], "botin-chelsea.jpg", "Miel",
   {"Miel": [6, 7, 9, 10, 11, 10, 8, 6], "Negro": [6, 7, 9, 11, 10, 10, 8, 6]}],
  ["BCO", "Bota de Cuero con Cordón", "Botas y botines", 299900, "Bota de cuero engrasado con cordones, forro textil y suela dentada.",
   ["bota", "botas", "bota de cordon", "bota de cuero"], "bota-de-cuero.jpg", "Café oscuro",
   {"Café oscuro": [6, 6, 8, 10, 11, 12, 10, 7]}],
  ["BAL", "Baleta de Cuero", "Baletas", 129900, "Baleta de cuero suave con punta redonda y plantilla acolchada.",
   ["baleta", "baletas", "balerina", "zapato plano"], "baleta-de-cuero.jpg", "Mostaza",
   {"Mostaza": [8, 10, 12, 12, 9, 7, 6, 1], "Negro": [8, 10, 12, 12, 10, 8, 6, 6]}],
  ["SPL", "Sandalia Plana Cruzada", "Sandalias", 99900, "Sandalia plana de cuero con tiras cruzadas y suela flexible.",
   ["sandalia", "sandalias", "sandalia plana", "chancla de cuero"], "sandalia-plana.jpg", "Miel",
   {"Miel": [9, 11, 13, 12, 10, 8, 6, 6], "Negro": [8, 10, 12, 12, 10, 8, 6, 6]}],
  ["SPF", "Sandalia de Plataforma", "Sandalias", 149900, "Sandalia de cuero con plataforma de madera liviana y hebilla al tobillo.",
   ["plataforma", "sandalia alta", "sandalia de plataforma"], "sandalia-de-plataforma.jpg", "Vino",
   {"Vino": [6, 8, 10, 10, 9, 7, 6, 6], "Negro": [6, 8, 10, 10, 9, 7, 6, 6]}],
  ["STC", "Sandalia de Tacón Cuadrado", "Tacones", 189900, "Sandalia de tacón cuadrado de 7 cm con tira al tobillo. Firme para caminar toda la noche.",
   ["tacon", "tacones", "sandalia de tacon", "tacon cuadrado"], "sandalia-tacon-cuadrado.jpg", "Nude",
   {"Nude": [6, 8, 10, 10, 9, 7, 6, 1], "Negro": [6, 8, 10, 10, 9, 7, 6, 6]}],
]
FOTOS = {"TBC": "tbc", "TLO": "tlo", "TRN": "trn", "TPL": "tpl", "MOC": "moc", "OXF": "oxf", "BCH": "bch", "BCO": "bco",
         "BAL": "bal", "SPL": "spl", "SPF": "spf", "STC": "tac"}

def excel(ruta):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Catálogo"
    cab = ["Referencia", "Nombre", "Categoría", "Precio (COP)", "Color"] + [f"T{t}" for t in T] + ["Total pares"]
    ws.append(cab)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="9C5A32"); c.alignment = Alignment(horizontal="center")
    for pre, nom, cat, precio, *_r, colores in CAT:
        for color, st in colores.items():
            ws.append([pre, nom, cat, precio, color] + st + [sum(st)])
    for col, w in zip("ABCDEFGHIJKLMN", [11, 30, 16, 13, 14] + [6] * 8 + [11]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2, min_col=4, max_col=4):
        for c in row: c.number_format = '"$"#,##0'
    ws.freeze_panes = "A2"
    wb.save(ruta)

if __name__ == "__main__":
    marca = sys.argv[1]; fotos_src = sys.argv[2]
    excel(os.path.join(marca, "datos-rivera", "catalogo-calzado-rivera.xlsx"))
    for pre, *_, foto, _c, _cs in CAT:
        shutil.copy(os.path.join(fotos_src, FOTOS[pre] + ".jpg"), os.path.join(marca, "datos-rivera", "fotos", foto))
    js = []
    for pre, nom, cat, precio, desc, sin, foto, cfoto, colores in CAT:
        js.append(f"  [{json.dumps(pre)}, {json.dumps(nom, ensure_ascii=False)}, {json.dumps(cat, ensure_ascii=False)}, {precio}, TALLAS,\n"
                  f"    {json.dumps(desc, ensure_ascii=False)},\n    {json.dumps(sin, ensure_ascii=False)}, {json.dumps(foto)}, {json.dumps(cfoto, ensure_ascii=False)},\n"
                  f"    {{ {', '.join(f'{json.dumps(c, ensure_ascii=False) if not c.isidentifier() else c}: {json.dumps(s)}' for c, s in colores.items())} }}],")
    open(os.path.join(marca, "..", "registro_catalogo.js"), "w").write("\n".join(js) + "\n")
    print(sum(len(c[-1]) * 8 for c in CAT), "variantes;", len(CAT), "referencias")
