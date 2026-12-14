# Cambia la paleta violeta/fucsia de Nativa Moda por la de Calzado Rivera (cuero, espresso, terracota) en todo el panel.
import os, re, sys
RAIZ = sys.argv[1]  # frontend-crm/src
HEX = {
  "#faf5ff": "#fcf8f3", "#f5f3ff": "#fbf7f2", "#ede9fe": "#f5ece2", "#f3e8ff": "#f3e6d9", "#ddd6fe": "#e8d3bf",
  "#c4b5fd": "#d6b394", "#a78bfa": "#c08a5f", "#8b5cf6": "#ad6e42", "#7c3aed": "#9c5a32", "#6d28d9": "#84482a",
  "#5b21b6": "#6e3b22", "#4c1d95": "#57301c", "#2e1065": "#2a1e17",
  "#fdf2f8": "#fff7ed", "#fce7f3": "#ffedd5", "#fbcfe8": "#fed7aa", "#f9a8d4": "#fdba74", "#ec4899": "#ea580c",
  "#db2777": "#c2410c", "#be185d": "#9a3412", "#9d174d": "#7c2d12", "#831843": "#6c2710",
}
RGB = {"124, 58, 237": "156, 90, 50", "109, 40, 217": "132, 72, 42", "46, 16, 101": "42, 30, 23"}
cambios = 0
for d, _, fs in os.walk(RAIZ):
    for f in fs:
        if not f.endswith((".scss", ".ts", ".html", ".css")) or f.endswith(".spec.ts"):
            continue
        p = os.path.join(d, f); s = open(p, encoding="utf-8").read(); o = s
        for a, b in HEX.items():
            s = re.sub(re.escape(a), b, s, flags=re.I)
        for a, b in RGB.items():
            s = re.sub(r"rgba\(\s*" + a.replace(", ", r",\s*") + r"\s*,", f"rgba({b},", s)
        if s != o:
            open(p, "w", encoding="utf-8").write(s); cambios += 1
print("archivos con la paleta nueva:", cambios)
