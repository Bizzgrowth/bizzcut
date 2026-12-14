// node tools/words.mjs ID-105 x0 y0 x1 y1 [regex]  → words inside a box (pt)
import { REAL } from '../assets/real/data.js';
const [no, ...r] = process.argv.slice(2); const [a, b, c, d] = r.slice(0, 4).map(Number); const re = r[4] ? new RegExp(r[4]) : null;
const s = REAL.hero.find(s => s.no === no);
console.log(s.words.filter(w => w[1] >= a && w[3] <= c && w[2] >= b && w[4] <= d && (!re || re.test(w[0]))).map(w => w.map(v => typeof v === 'number' ? Math.round(v) : v).join(' ')).join('\n'));
