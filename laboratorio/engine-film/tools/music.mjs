// Generates the score with the music model. Usage: node tools/music.mjs <model> <out-basename>
// The prompt lives in audio/music-brief.txt so every take is reproducible.
import { readFileSync, writeFileSync } from 'node:fs';
import { geminiKey } from './gemini-env.mjs';
const [model = 'lyria-3.5', base = 'audio/music-take1'] = process.argv.slice(2);
const prompt = readFileSync('audio/music-brief.txt', 'utf8');
const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
  method: 'POST', headers: { 'x-goog-api-key': geminiKey(), 'content-type': 'application/json' },
  body: JSON.stringify({ contents: [{ role: 'user', parts: [{ text: prompt }] }] }),
});
const body = await r.json();
if (!r.ok) { console.log('HTTP', r.status, JSON.stringify(body.error ?? body).slice(0, 800)); process.exit(1); }
let n = 0;
for (const c of body.candidates ?? []) for (const p of c.content?.parts ?? []) {
  if (p.inlineData) { const ext = (p.inlineData.mimeType.split('/')[1] || 'bin').replace('mpeg', 'mp3').split(';')[0]; const f = `${base}${n ? '-' + n : ''}.${ext}`; writeFileSync(f, Buffer.from(p.inlineData.data, 'base64')); console.log('audio', p.inlineData.mimeType, '→', f); n++; }
  else if (p.text) console.log('text:', p.text.slice(0, 1500));
}
console.log('finish:', JSON.stringify((body.candidates ?? []).map(c => [c.finishReason, c.finishMessage])), 'feedback:', JSON.stringify(body.promptFeedback ?? null));
console.log('usage:', JSON.stringify(body.usageMetadata ?? {}));
