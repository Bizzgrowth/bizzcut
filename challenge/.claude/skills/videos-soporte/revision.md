# Revisión de una escena (antes de render y de entrega)

Mira `salida/fotos/<escena>/hoja.jpg`, con fotos en el inicio, en cada beat y en el final.

**Contenido**
- [ ] ¿Corresponde al bloque del guion? ¿El hook acompaña frase por frase?
- [ ] ¿Cero diálogo de Dayanne escrito en pantalla? Solo pantallas, pasos y palabras clave.
- [ ] ¿Los pasos son lógicos y completos? ¿Alguien que nunca lo hizo entiende qué pasó y por qué?
- [ ] ¿Cero menciones a Jonathan?

**Realismo**
- [ ] ¿La app ocupa la pantalla completa? ¿La barra de menú corresponde a la app activa?
- [ ] ¿Textos de la interfaz en su idioma real? ¿Usuario `dayanne`?
- [ ] ¿Nada de lo rechazado? Ventanas flotando, chips, teclas ⌘ dibujadas, selección falsa, caricaturas o puntitos.

**Técnica**
- [ ] ¿El cursor cae exactamente sobre el botón o enlace? (Siempre medido con `M.medir`.)
- [ ] ¿Algún texto cortado, encimado o ilegible en el encuadre con zoom?
- [ ] ¿La escena arranca y termina limpia, con calma al final para cortar?
- [ ] ¿Nada se salta? Todo archivo que se crea se ve aparecer **y abrir** (Reveal in Finder → doble clic → Safari).
- [ ] ¿Cámara pulida? Ninguna línea cortada por los bordes en planos sostenidos, nada de medio cuadro vacío, ningún fotograma en blanco, ningún atenuado lavado (mínimo 55 %; mejor un recuadro suave).
- [ ] ¿Los documentos se ven bien, también los "malos"? Captura real bien tipografiada; las comparaciones van con recortes grandes, nunca con miniaturas de página entera.
- [ ] Después del render, hoja de fotogramas del MP4 (`ffmpeg … tile=4x5`) revisada con ojo de editor.
- [ ] En el MP4: `ffprobe` → `level=40`, 30 fps y el número exacto de fotogramas (duración x 30).
- [ ] `journalctl -k -b 0 | grep -ciE 'gpu reset|ring gfx timeout|VM fault'` = 0.
