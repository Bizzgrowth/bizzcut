// v2_11 · La propuesta real de Casa Marea, v4 clara (25.47 s; tiempos = palabras de Dayanne, relativos al segundo 0)
//   0.00  armada: Chrome con la propuesta arriba del todo (hoja blanca sobre crema)
//   0.60  "mira esto" (0.86): zoom al encabezado (logo, PROPUESTA COMERCIAL, Casa Marea Hotel Boutique, franja), sostenido
//   5.30  "Tenemos el diagnóstico" (5.53–6.69) → ② Diagnóstico: tarjetas 14 / ~70 % / ~18 % / ~6 años (llega 6.05)
//   6.90  "los problemas que identificó durante la reunión" → baja despacio a los problemas y la cita (llega 7.9)
//   8.10  "servicios" (9.14) → ③ Servicios que proponemos (llega 8.85); 9.7–10.85 baja a los servicios mensuales
//  11.15  "…de implementación" → ⑤ Cronograma, tabla por semanas (llega 11.8)
//  12.30  "la inversión" (12.29) → ⑥ tabla (llega 12.95)
//  13.35  "…nuestras tarifas reales" → recuadro $9.520.000 / $2.737.000 al mes (llega 14.0, hasta 14.75)
//  14.75  "los siguientes pasos" (14.95) → ⑧ Siguientes pasos + Aceptación (llega 15.5)
//  16.85  "cerrar el negocio" → firmas y "Gracias por la confianza, Valentina…" (llega 17.75); acercamiento lento
//         hasta 23.8 y quieto hasta el final.
// Coordenadas de la página: px lógicos de la captura (px de la imagen / 2), medidas en recortes con regla.
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const SC = M.SC;

  // ---------- medición ----------
  const PG = M.medir({ a: ["#e11-pg", 0, 0] }).a;      // esquina de la página con scroll 0 (lógico de pantalla)
  const VIS = 864 - PG.y;                                 // alto visible de la página sin zoom
  const SMAX = 6017 - VIS;                                // scroll máximo
  const HOJA = 768;                                       // centro de la hoja blanca (x 328–1208)

  // Plano: escala s (≥ 1.75 → el encuadre cabe dentro de la hoja: sin bandas crema), centrado en la hoja;
  // la fila `top` de la página queda en el borde superior. Encuadre anclado abajo (sin barras de Chrome).
  const plano = (t, d, s, top, ease = "power2.inOut") => {
    const FX = PG.x + HOJA - 768 / s;
    const S = Math.max(0, Math.min(SMAX, PG.y + top - (864 - 864 / s)));
    const FY = PG.y + top - S;                            // arriba del todo el scroll no alcanza: sube el encuadre
    tl.to("#e11-pg", { y: -S, duration: d, ease }, t);
    if (ease === "power2.inOut") M.cam("e11-c", t, s, { x: FX + 768 / s, y: FY + 432 / s }, d);
    else tl.to("#e11-c", { scale: s, x: -FX * SC * s, y: -FY * SC * s, duration: d, ease }, t);
  };

  // ================= 0–5.3 · encabezado =================
  // logo (112) → franja Para/De/Fecha/Validez (339–439; "noviembre de 2026" sobre y 698) → "① Resumen" y dos renglones
  plano(0.6, 1.0, 1.75, 108);

  // ================= 5.3 · ② Diagnóstico =================
  // título (778) + tarjetas (875–977) + problemas (1003–1227)
  plano(5.3, 0.75, 1.75, 735);
  // "los problemas…": baja a la cita "Es la plata que más me duele." (1252–1312)
  plano(6.9, 1.0, 1.75, 824, "sine.inOut");

  // ================= 8.1 · ③ Servicios que proponemos =================
  // título (1373) + sitio web + agente de IA; abajo corta entre renglones (1842–1860)
  plano(8.1, 0.75, 1.75, 1360);
  // baja despacio a los servicios mensuales (operación del agente y mantenimiento, hasta 2100)
  plano(9.7, 1.15, 1.75, 1636, "sine.inOut");

  // ================= 11.15 · ⑤ Cronograma =================
  // título (2838) + tabla hasta Semana 2; abajo corta antes de Semana 3 (3308)
  plano(11.15, 0.65, 1.75, 2810);

  // ================= 12.3 · ⑥ Inversión: tabla =================
  // encabezado de la tabla (3808) → Total proyecto $9.520.000 (4045–4061, sobre y 698) → servicios mensuales
  plano(12.3, 0.65, 1.75, 3774);
  // ================= 13.35 · recuadro $9.520.000 / $2.737.000 al mes =================
  // Total mensual (4274) arriba; recuadro 4337–4532 con las dos cifras sobre y 698
  plano(13.35, 0.65, 1.75, 4200);

  // ================= 14.75 · ⑧ Siguientes pasos + Aceptación =================
  // título (5159), pasos 1–4, "Aceptación" (5396) y la firma de Valentina Ríos (5585–5613)
  plano(14.75, 0.75, 1.75, 5132);

  // ================= 16.85 · firmas y "Gracias por la confianza, Valentina…" =================
  // firmas (5585–5675) + agradecimiento (5764–5806, sobre y 698) + Equipo BizzGrowth + pie; borde inferior dentro de la hoja
  plano(16.85, 0.9, 1.85, 5495);
  plano(18.0, 5.8, 1.95, 5510, "sine.inOut");          // acercamiento lento; quieto desde 23.8
});
