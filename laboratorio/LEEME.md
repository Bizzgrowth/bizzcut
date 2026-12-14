# Laboratorio (de OpusVideos)

Aquí está lo propio del laboratorio de video que vivía en `~/Documentos/OpusVideos`. Los clones de terceros (hyperframes, motion-canvas, revideo, theatre, VoiceStudio, anatomy, diagram-design) no se copiaron: se clonan de sus repos si hacen falta. Tampoco se copiaron los renders, fotogramas, videos ni audios.

- `engine-film/` y `bidflow-film/`: motor en canvas 2D (`draw(ctx,t)`) que renderiza por Chrome y CDP a ffmpeg. En `lib/` están el motion blur por subfotogramas, el rack focus, el grano, el escenario 3D con three.js, `v-captions.js` y `format.js` (`?vertical=1`). En `tools/mix.py` está la cadena de voz con EQ, compresor y ducking, a −14 LUFS.
- `bidflow-carousel/`, `bidflow-diagrams/`: carrusel y diagramas de BidFlow.
- `segundo-cerebro/`, `reloj/`, `perfume/`, `ciudad-amanecer/`: pruebas en HyperFrames.
- `opusvideos/`: demos de Jarvis y BidFlow y sus `tools/`.

**Ojo:** se escribió en Windows, con rutas `C:\...` y PowerShell, así que no corre tal cual en Mac ni en Linux. Sirve como fuente de ideas y de código para llevar al kit.

Reglas que venían con el laboratorio:
- nada de paletas oscuras;
- el vertical se diseña para vertical, nunca se recorta del horizontal;
- `--workers 1`;
- en PCs con la RX 560, HyperFrames con GPU cuelga la gráfica.
