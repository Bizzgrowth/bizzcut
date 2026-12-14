import { geminiKey } from './gemini-env.mjs';
const r = await fetch('https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000', { headers: { 'x-goog-api-key': geminiKey() } });
const { models } = await r.json();
console.log(models.filter(m => /^models\/gemini-[0-9.]+-(pro|flash)(-preview)?(-[0-9-]+)?$|latest/.test(m.name)).map(m => m.name).join('\n'));
