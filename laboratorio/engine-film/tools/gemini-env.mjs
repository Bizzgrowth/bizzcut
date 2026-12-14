// Reads GEMINI_API_KEY from Prime/.env into memory only — never printed or written anywhere.
import { readFileSync } from 'node:fs';
export function geminiKey() {
  if (process.env.GEMINI_API_KEY) return process.env.GEMINI_API_KEY;
  const env = readFileSync('C:/Users/Jonathan Paredes/Documents/Prime/.env', 'utf8');
  const m = env.match(/^\s*GEMINI_API_KEY\s*=\s*["']?([^"'\r\n]+)["']?/m);
  if (!m) throw new Error('GEMINI_API_KEY not found in Prime/.env');
  return m[1].trim();
}
