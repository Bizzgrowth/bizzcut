// Text-to-speech for the narration. Usage: node tools/tts.mjs <voice> <out.wav> <direction> <text...>
// direction is a short delivery note ("in a warm, calm, confident voice"); it is phrased as
// `Say <direction>: "<text>"` so the model performs it instead of reading it aloud.
import { writeFileSync } from 'node:fs';
import { geminiKey } from './gemini-env.mjs';
const [voice, out, direction, ...words] = process.argv.slice(2);
const text = words.join(' ');
const model = process.env.TTS_MODEL ?? 'gemini-3.8-flash-tts';
const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
  method: 'POST', headers: { 'x-goog-api-key': geminiKey(), 'content-type': 'application/json' },
  body: JSON.stringify({
    contents: [{ role: "user", parts: [{ text: process.env.LANG_ES ? `Di ${direction}: «${text}»` : `Say ${direction}: "${text}"` }] }],
    generationConfig: { responseModalities: ['AUDIO'], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: voice } } } },
  }),
});
const body = await r.json();
if (!r.ok) { console.log('HTTP', r.status, JSON.stringify(body.error ?? body).slice(0, 600)); process.exit(1); }
const part = body.candidates?.[0]?.content?.parts?.find(p => p.inlineData);
if (!part) { console.log('no audio', JSON.stringify(body).slice(0, 400)); process.exit(1); }
let audio = Buffer.from(part.inlineData.data, 'base64');
const mime = part.inlineData.mimeType;
if (!/wav/.test(mime)) {
  // raw 16-bit mono PCM → WAV
  const rate = +(mime.match(/rate=(\d+)/)?.[1] ?? 24000), h = Buffer.alloc(44);
  h.write('RIFF', 0); h.writeUInt32LE(36 + audio.length, 4); h.write('WAVE', 8); h.write('fmt ', 12); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(1, 22);
  h.writeUInt32LE(rate, 24); h.writeUInt32LE(rate * 2, 28); h.writeUInt16LE(2, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(audio.length, 40);
  audio = Buffer.concat([h, audio]);
}
writeFileSync(out, audio);
console.log(out, mime);
