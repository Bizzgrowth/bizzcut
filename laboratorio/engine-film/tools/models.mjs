import { geminiKey } from './gemini-env.mjs';
const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000', { headers: { 'x-goog-api-key': geminiKey() } });
if (!r.ok) { console.log('HTTP', r.status); process.exit(1); }
const { models } = await r.json();
for (const m of models) if (/tts|audio|lyria|music|native|veo|imagen|live/i.test(m.name)) console.log(m.name, '|', (m.supportedGenerationMethods || []).join(','));
console.log('total models:', models.length);
