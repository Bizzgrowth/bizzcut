// Activa la verificación en dos pasos del admin demo (local) y guarda la sesión en el perfil PERFIL.
const puppeteer = require('/home/dikay/Documentos/bizzcut/challenge/kit/herramientas/node_modules/puppeteer-core');
const crypto = require('crypto'), fs = require('fs');
const BASE = 'http://localhost:5280', OUT = process.argv[2];
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const b32 = (s) => { const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'; let bits = ''; for (const c of s.replace(/=+$/, '').toUpperCase()) bits += A.indexOf(c).toString(2).padStart(5, '0');
  const out = []; for (let i = 0; i + 8 <= bits.length; i += 8) out.push(parseInt(bits.slice(i, i + 8), 2)); return Buffer.from(out); };
const totp = (sec) => { const c = Buffer.alloc(8); c.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000))); const h = crypto.createHmac('sha1', b32(sec)).update(c).digest();
  const o = h[h.length - 1] & 15; return String(((h.readUInt32BE(o) & 0x7fffffff) % 1e6)).padStart(6, '0'); };
(async () => {
  const br = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: true, userDataDir: process.env.PERFIL,
    args: ['--no-sandbox', '--use-angle=vulkan', '--enable-features=Vulkan'] });
  const p = await br.newPage(); await p.setViewport({ width: 1536, height: 788, deviceScaleFactor: 1 });
  const shot = async (n) => { await p.screenshot({ path: `${OUT}/${n}.png` }); console.log('---', n, p.url()); console.log((await p.evaluate(() => document.body.innerText)).slice(0, 900)); };
  const clicTexto = async (t) => p.evaluate((t) => { const b = [...document.querySelectorAll('button, a')].find((e) => e.textContent.trim().startsWith(t)); if (b) b.click(); return !!b; }, t);
  await p.goto(BASE + '/login', { waitUntil: 'networkidle2' });
  if (await p.$('input[type=email]')) {
    await p.type('input[type=email]', 'admin@andina-propiedades.test'); await p.type('input[autocomplete=current-password]', 'Admin123!Dev');
    await p.click('button[type=submit]'); await sleep(4000);
  }
  await p.goto(BASE + '/security-setup', { waitUntil: 'networkidle2' }); await sleep(2000);
  console.log('activar', await clicTexto('Activar')); await sleep(2000); await shot('2fa_1');
  const pw = await p.$('input[type=password]'); if (pw) { await pw.type('Admin123!Dev'); await p.keyboard.press('Enter'); await sleep(3000); await shot('2fa_2'); }
  const txt = await p.evaluate(() => document.body.innerText + ' ' + [...document.querySelectorAll('a,img,[data-secret],code')].map((e) => (e.href || e.src || e.textContent || '')).join(' '));
  let m = txt.match(/secret=([A-Z2-7]+)/i) || txt.match(/Clave manual\s+([A-Z2-7 ]{16,})/); if (m) m = [m[0], m[1].replace(/ /g, '')];
  console.log('secreto?', !!m);
  if (m) { fs.writeFileSync(`${OUT}/.secreto`, m[1], { mode: 0o600 });
    const inp = await p.$('input[inputmode=numeric], input[autocomplete=one-time-code], input[name=code], [role=dialog] input:not([type=password])');
    if (inp) { await inp.type(totp(m[1])); await p.keyboard.press('Enter'); await sleep(3000); await shot('2fa_3'); } }
  await br.close();
})();
