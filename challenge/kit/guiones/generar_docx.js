// Convierte un guion escrito en texto (formato del kit) al .docx de narración aprobado.
// Réplica exacta del docx del Día 1 tal como lo dejó Jonathan:
//   título solo (NADA de instructora, duración, convenciones, tablas ni colores),
//   bloques "N · Nombre  (mm:ss – mm:ss)", marcas [CÁMARA]/[PANTALLA], diálogo, listas, prompts, notas,
//   y al final "Texto para la descripción del video" con los comandos en Consolas.
// Mejoras de maquetación (sin agregar contenido): cada bloque queda entero en su página
// y la descripción empieza en página nueva (en el Día 1 un bloque y la última línea quedaban partidos).
//
// Uso: node generar_docx.js guion.md salida.docx
//
// Formato de entrada (ver ../ejemplos/dia-01/guion.md):
//   # Título del día                      → título (solo la primera línea "# ")
//   ## 1 · Gancho  (00:00 – 00:45)        → bloque
//   [CÁMARA]   /   [PANTALLA] detalle      → marca de toma (detalle en cursiva)
//   > texto                               → prompt que se escribe en pantalla (cursiva, sangría)
//   (Nota: texto)                         → nota de grabación/edición
//   - item   /   1. item                  → listas
//   ```  …  ```                           → comandos (Consolas)
//   # Texto para la descripción del video  → sección final (cualquier "# " después del título)
//   **negrita** dentro de cualquier línea
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, LevelFormat, AlignmentType } = require('docx');

const [, , IN, OUT] = process.argv;
if (!IN || !OUT) { console.error('Uso: node generar_docx.js guion.md salida.docx'); process.exit(1); }
const FONT = 'Calibri';

const runs = (text, base = {}) => text.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(part =>
  part.startsWith('**') ? new TextRun({ ...base, text: part.slice(2, -2), bold: true }) : new TextRun({ ...base, text: part }));

// ---------- 1) líneas → elementos ----------
const els = [];
let enCodigo = false, titulo = false, desc = false;
for (const raw of fs.readFileSync(IN, 'utf8').split(/\r?\n/)) {
  const l = raw.trimEnd();
  if (l.startsWith('```')) { enCodigo = !enCodigo; continue; }
  if (enCodigo) { els.push({ t: 'codigo', x: l }); continue; }
  if (!l.trim()) continue;
  if (l.startsWith('# ')) {
    if (!titulo) { titulo = true; els.push({ t: 'titulo', x: l.slice(2) }); }
    else { desc = true; els.push({ t: 'h1', x: l.slice(2) }); }
  } else if (l.startsWith('## ')) els.push({ t: 'h2', x: l.slice(3) });
  else if (/^\[(CÁMARA|PANTALLA|CAMARA)\]/.test(l)) { const m = l.match(/^\[([^\]]+)\]\s*(.*)$/); els.push({ t: 'marca', x: m[1], d: m[2] }); }
  else if (l.startsWith('> ')) els.push({ t: 'prompt', x: l.slice(2) });
  else if (/^\(Nota:/i.test(l)) els.push({ t: 'nota', x: l.replace(/^\(|\)$/g, '') });
  else if (l.startsWith('- ')) els.push({ t: 'vineta', x: l.slice(2) });
  else if (/^\d+\.\s/.test(l) && !desc) els.push({ t: 'num', x: l.replace(/^\d+\.\s/, '') });
  else if (/^\d+\.\s/.test(l) && desc) {
    // en la descripción el número va en negrita junto a la etiqueta: "**1. Descarga VS Code:** resto"
    const m = l.match(/^(\d+\.)\s+\*\*([^*]+)\*\*(.*)$/);
    els.push({ t: 'p', x: m ? `**${m[1]} ${m[2]}**${m[3]}` : l });
  } else els.push({ t: 'p', x: l });
}

// ---------- 2) elementos → párrafos (con el espaciado exacto del Día 1) ----------
const children = [];
let lista = 0;
desc = false;   // se vuelve a marcar al llegar a la sección de descripción
els.forEach((e, i) => {
  const ant = els[i - 1] || {}, sig = els[i + 1] || {};
  // mantener cada bloque junto: todo párrafo de un bloque "se queda con el siguiente" salvo el último del bloque
  const finBloque = !sig.t || sig.t === 'h2' || sig.t === 'h1';
  const keepNext = !desc || e.t === 'h1' ? !finBloque : false;
  const tras = ant.t === 'vineta' || ant.t === 'num';
  if (e.t !== 'num' && ant.t === 'num') lista++;
  if (e.t === 'titulo') children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun(e.x)] }));
  else if (e.t === 'h1') { desc = true; children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun(e.x)] })); }
  else if (e.t === 'h2') children.push(new Paragraph({ keepNext: true, keepLines: true, heading: HeadingLevel.HEADING_2, children: [new TextRun(e.x)] }));
  else if (e.t === 'marca') children.push(new Paragraph({ keepNext: true, keepLines: true, spacing: { before: 80, after: 100 }, children: [
    new TextRun({ text: `[${e.x}]`, bold: true }), ...(e.d ? [new TextRun({ text: `  ${e.d}`, italics: true })] : [])] }));
  else if (e.t === 'prompt') children.push(new Paragraph({ keepNext, keepLines: true, indent: { left: 567 }, spacing: { before: 80, after: 160 }, children: [new TextRun({ text: e.x, italics: true })] }));
  else if (e.t === 'nota') children.push(new Paragraph({ keepNext, keepLines: true, spacing: { before: 60, after: 140 }, children: [new TextRun({ text: e.x, italics: true, size: 20 })] }));
  else if (e.t === 'vineta') children.push(new Paragraph({ keepNext, keepLines: true, numbering: { reference: 'bullets', level: 0 }, spacing: { after: 80 }, children: runs(e.x) }));
  else if (e.t === 'num') children.push(new Paragraph({ keepNext, keepLines: true, numbering: { reference: 'pasos', level: 0, instance: lista + 1 }, spacing: { after: 80 }, children: runs(e.x) }));
  else if (e.t === 'codigo') children.push(new Paragraph({ keepLines: true, indent: { left: 567 }, spacing: { after: 120 }, children: [new TextRun({ text: e.x, font: 'Consolas', size: 20 })] }));
  else {   // párrafo normal: 120 antes si viene justo después de una lista; 60 después si le sigue un comando
    children.push(new Paragraph({ keepNext: keepNext || sig.t === 'codigo', keepLines: true,
      spacing: { before: tras ? 120 : 0, after: sig.t === 'codigo' ? 60 : 140 }, children: runs(e.x) }));
  }
});

const doc = new Document({
  creator: 'Dayanne',
  styles: {
    default: { document: { run: { font: FONT, size: 23 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { size: 44, bold: true, font: FONT }, paragraph: { spacing: { after: 240 } } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', run: { size: 30, bold: true, font: FONT }, paragraph: { spacing: { before: 320, after: 160 } } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', run: { size: 25, bold: true, font: FONT }, paragraph: { spacing: { before: 280, after: 80 } } },
    ],
  },
  numbering: { config: [
    { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
    { reference: 'pasos', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
  ] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } }, children }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log('→ ' + OUT); });
