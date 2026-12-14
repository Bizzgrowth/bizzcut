// Devuelve JS (una línea) que pone en el chat real de «Probar» el mensaje del cliente y las respuestas, con las mismas
// clases y atributos de estilo de Angular que usa la página. Uso: node inyectar_prueba.mjs serena_prueba.txt
import { readFileSync } from 'node:fs';
const p = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const js = `(() => { const chat = document.querySelector('[data-chat]'); const ref = chat.querySelector('.ia-suave') || chat;
const attrs = [...ref.attributes].filter(a => a.name.startsWith('_ngcontent'));
const mk = (tag, cls, txt) => { const e = document.createElement(tag); e.className = cls; attrs.forEach(a => e.setAttribute(a.name, '')); e.textContent = txt; return e; };
chat.innerHTML = ''; chat.appendChild(mk('p', 'chat__burbuja chat__burbuja--cliente', ${JSON.stringify(p.cliente)}));
${JSON.stringify(p.respuestas)}.forEach(r => chat.appendChild(mk('button', 'chat__burbuja chat__burbuja--agente', r)));
const b = document.querySelector('[data-reiniciar]'); if (b) b.disabled = false; })()`;
process.stdout.write(js.replace(/\n/g, ' '));
