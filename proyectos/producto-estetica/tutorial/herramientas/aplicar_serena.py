#!/usr/bin/env python3
"""Aplica la marca Serena Spa en la copia local tutorial/marca (lo que en el video hace Claude Code), por los mecanismos
reales del repo: negocio.json (nombre, logo, textos, módulos ocultos), isotipo y favicon en public/, el acento único
($marca-acento) y el fondo del tema, y la tipografía de marca (Cormorant Garamond, local) para el saludo y los títulos."""
import json, os, re, shutil
P = "/home/dikay/Documentos/bizzcut/proyectos/producto-estetica"
M = os.path.join(P, "tutorial", "marca"); F = os.path.join(M, "frontend-crm"); PREP = os.path.join(P, "tutorial", "marca_prep")
def edit(rel, fn):
    p = os.path.join(M, rel); s = open(p, encoding="utf-8").read(); n = fn(s)
    assert n != s, f"sin cambios en {rel}"; open(p, "w", encoding="utf-8").write(n)
# 1 · perfil del negocio
neg = json.load(open(os.path.join(F, "public/assets/negocio.json"), encoding="utf-8"))
ser = json.load(open(os.path.join(PREP, "negocio.serena.json"), encoding="utf-8"))
neg["marca"] = {"nombre": "Serena Spa", "subtitulo": "Bienestar · Bogotá", "logo": "assets/marca-serena.svg"}
neg["ocultar"] = ser["ocultar"]; neg["traducciones"] = ser["traducciones"]
json.dump(neg, open(os.path.join(F, "public/assets/negocio.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
open(os.path.join(F, "public/assets/negocio.json"), "a").write("\n")
# 2 · isotipo y favicon
shutil.copy(os.path.join(PREP, "marca-serena.svg"), os.path.join(F, "public/assets/marca-serena.svg"))
fav = os.path.join(F, "public/favicon.svg")
if os.path.exists(fav):
    shutil.copy(os.path.join(PREP, "marca-serena.svg"), fav)
# 3 · fuentes de marca
os.makedirs(os.path.join(F, "public/assets/fuentes"), exist_ok=True)
for w in ("500", "600"):
    shutil.copy(os.path.join(PREP, "fuentes", f"cormorant-garamond-latin-{w}-normal.woff2"), os.path.join(F, "public/assets/fuentes"))
shutil.copy(os.path.join(PREP, "fuentes", "OFL-cormorant-garamond.txt"), os.path.join(F, "public/assets/fuentes"))
# 4 · acento único y fondo
edit("frontend-crm/src/styles/settings/_colors.scss", lambda s: re.sub(r"^\$marca-acento: #[0-9a-fA-F]{6};", "$marca-acento: #4f6f5e;   // Serena Spa: verde eucalipto", s, count=1, flags=re.M))
def tema(s):
    s = s.replace("#{rgba($marca-morado, 0.09)}", "#{rgba(#b5835a, 0.08)}")   # arena en vez de lavanda
    s += """
//*****************************************************************//
//**** Serena Spa · tipografía de marca                         ****//
//*****************************************************************//
@font-face { font-family: 'Cormorant Garamond'; font-style: normal; font-weight: 500; font-display: swap; src: url('/assets/fuentes/cormorant-garamond-latin-500-normal.woff2') format('woff2'); }
@font-face { font-family: 'Cormorant Garamond'; font-style: normal; font-weight: 600; font-display: swap; src: url('/assets/fuentes/cormorant-garamond-latin-600-normal.woff2') format('woff2'); }
.saludo__titulo, .cabecera-pagina__titulo, .entrar__marca-nombre { font-family: 'Cormorant Garamond', Georgia, serif; font-weight: 600; letter-spacing: 0.005em; }
.saludo__titulo { font-size: 2.125rem; }
"""
    return s
edit("frontend-crm/src/styles/settings/_tema-estetica.scss", tema)
print("Serena Spa aplicada en", M)
