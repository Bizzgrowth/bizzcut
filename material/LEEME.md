# material/

Aquí va **todo el material en crudo** tal como sale del celular o la cámara: muchas tomas, varias sesiones, sin ordenar. No va al repo (está en `.gitignore`).

Ejemplo de orden (no es obligatorio; el inventario busca videos en todas las subcarpetas):

```
material/
  2026-12-sesion-clinica/
    IMG_0412.MOV
    IMG_0413.MOV
    ...
```

Primer paso, siempre:

```bash
python kit/herramientas/inventario.py material/2026-12-sesion-clinica
```

Deja `material/2026-12-sesion-clinica/_inventario/inventario.md`: qué dice cada toma, qué frases se repitieron y cuál conviene usar. Ver `docs/01-flujo.md`.
