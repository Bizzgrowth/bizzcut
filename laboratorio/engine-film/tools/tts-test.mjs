import { writeFileSync } from 'node:fs';
import { geminiKey } from './gemini-env.mjs';
const [model, out, voice, prompt] = process.argv.slice(2);
const req = { contents: [{ role: 'user', parts: [{ text: prompt }] }], generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: voice } } } } };
const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, { method: 'POST', headers: { 'x-goog-api-key': geminiKey(), 'content-type': 'application/json' }, body: JSON.stringify(req) });
const b = await r.json(); const p = b.candidates?.[0]?.content?.parts?.find(p => p.inlineData);
if (!p) { console.log(out, 'fail', r.status, JSON.stringify(b.error ?? b).slice(0, 300)); process.exit(0); }
let a = Buffer.from(p.inlineData.data, 'base64');
if (!/wav/.test(p.inlineData.mimeType)) { const rate = +(p.inlineData.mimeType.match(/rate=(\d+)/)?.[1] ?? 24000), h = Buffer.alloc(44); h.write('RIFF', 0); h.writeUInt32LE(36 + a.length, 4); h.write('WAVE', 8); h.write('fmt ', 12); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22); h.writeUInt32LE(rate, 24); h.writeUInt32LE(rate * 2, 28); h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(a.length, 40); a = Buffer.concat([h, a]); }
writeFileSync(out, a); console.log(out, 'ok', p.inlineData.mimeType);
