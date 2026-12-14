// Sends an audio file to a multimodal model and prints its critique. Usage: node tools/listen.mjs <file> <prompt-file> [model]
import { readFileSync } from 'node:fs';
import { geminiKey } from './gemini-env.mjs';
const [file, promptFile, model = 'gemini-pro-latest'] = process.argv.slice(2);
const mime = file.endsWith('.wav') ? 'audio/wav' : 'audio/mpeg';
const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
  method: 'POST', headers: { 'x-goog-api-key': geminiKey(), 'content-type': 'application/json' },
  body: JSON.stringify({ contents: [{ role: 'user', parts: [{ inlineData: { mimeType: mime, data: readFileSync(file).toString('base64') } }, { text: readFileSync(promptFile, 'utf8') }] }] }),
});
const body = await r.json();
if (!r.ok) { console.log('HTTP', r.status, JSON.stringify(body.error ?? body).slice(0, 800)); process.exit(1); }
console.log(body.candidates?.[0]?.content?.parts?.map(p => p.text).join('') ?? JSON.stringify(body).slice(0, 500));
