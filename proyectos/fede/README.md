# Ejemplo: Clínica Fede

Es el reel de referencia del estilo (81,2 s), un caso de cliente en un consultorio odontológico.

Lo que está aquí es **el estándar aprobado** para subtítulos y escenas. Se copia y se adapta.

| Archivo | Qué es | Tramo del reel |
|---|---|---|
| `capa_subs.html` | Todos los subtítulos de cámara y B-roll, con insignias (diente, Colombia, WhatsApp +99, robot, torta) y el invitado en verde lima. Sin bloques en los tramos con escena | 0–81,2 |
| `subs_gancho.html` | Solo el gancho, para probar rápido | 0–4,8 |
| `escena_bandeja.html` | Bandeja unificada y agente atendiendo | 24,0–37,1 |
| `escena_voz.html` | Agente de voz que llama al lead del anuncio | 43,4–54,0 |
| `escena_resultado.html` | Sin vs. con agente y recorrido del paciente | 67,2–76,0 |

**Por qué no hay `montaje.json`:** este ejemplo se construyó sobre el reel ya editado, porque no había tomas en crudo. Las composiciones son el ejemplo válido; el armado no. Con un reel nuevo se sigue `docs/01-flujo.md` desde las tomas.

**Probar las escenas** (desde la raíz del repo):

```bash
node kit/herramientas/render.js proyectos/fede escena_bandeja.html - --fotos 2,9.5,11 --carpeta proyectos/fede/salida/fotos
node kit/herramientas/render.js proyectos/fede escena_bandeja.html proyectos/fede/salida/escena_bandeja.mp4
```

**Los datos de las escenas** (Laura, Andrés, Camila, Jorge, las horas) son ilustrativos para este caso. En un reel nuevo van los del cliente real.
