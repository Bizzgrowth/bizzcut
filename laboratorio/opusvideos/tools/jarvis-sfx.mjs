// Diseño sonoro de demos/jarvis.html (versión A), sintetizado desde cero y sincronizado con su línea de tiempo.
// Uso: node tools/jarvis-sfx.mjs audio/jarvis-sfx.wav
// Sin dependencias ni samples: cada sonido es una función del tiempo, igual que el video.

import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

const SR = 48000, DUR = 24, N = SR * DUR, TAU = Math.PI * 2;
const dry = [new Float32Array(N), new Float32Array(N)];   // fondo musical, sin eco
const fx = [new Float32Array(N), new Float32Array(N)];    // efectos, pasan por el eco

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const prog = (t, a, b) => clamp((t - a) / (b - a));
let seed = 1;
const rand = () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

// escribe fn(u, s) en [t0, t0+len): u = 0..1 dentro del sonido, s = segundos desde su inicio. pan: -1 izq … 1 der
function put(bus, t0, len, pan, fn) {
  const i0 = Math.round(t0 * SR), n = Math.round(len * SR), l = Math.cos((pan + 1) * Math.PI / 4), r = Math.sin((pan + 1) * Math.PI / 4);
  for (let i = 0; i < n && i0 + i < N; i++) {
    if (i0 + i < 0) continue;
    const v = fn(i / n, i / SR);
    bus[0][i0 + i] += v * l; bus[1][i0 + i] += v * r;
  }
}

// tono con barrido de frecuencia f0→f1 y caída exponencial
function tone(t0, len, f0, f1, amp, pan = 0, decay = 5) {
  let ph = 0;
  put(fx, t0, len, pan, u => {
    ph += TAU * f0 * Math.pow(f1 / f0, u) / SR;
    return Math.sin(ph) * amp * Math.exp(-decay * u) * Math.min(1, u * len * 400);
  });
}

// ruido filtrado con barrido de frecuencia de corte; shape(u) es la envolvente
function whoosh(t0, len, c0, c1, amp, shape, pan0 = 0, pan1 = 0) {
  let lo = 0, lo2 = 0;
  const i0 = Math.round(t0 * SR), n = Math.round(len * SR);
  for (let i = 0; i < n && i0 + i < N; i++) {
    const u = i / n, fc = c0 * Math.pow(c1 / c0, u), a = 1 - Math.exp(-TAU * fc / SR), b = 1 - Math.exp(-TAU * fc * .35 / SR);
    const x = rand() * 2 - 1;
    lo += a * (x - lo); lo2 += b * (x - lo2);
    const v = (lo - lo2) * amp * shape(u) * 2.5, pan = pan0 + (pan1 - pan0) * u;
    fx[0][i0 + i] += v * Math.cos((pan + 1) * Math.PI / 4); fx[1][i0 + i] += v * Math.sin((pan + 1) * Math.PI / 4);
  }
}
const swell = u => Math.sin(Math.PI * u) ** 2, rise = u => u * u * (1 - prog(u, .93, 1)), fall = u => (1 - u) ** 2 * Math.min(1, u * 40);

function click(t, amp, pan) {
  const f = 1700 + rand() * 1100;
  put(fx, t, .02, pan, (u, s) => ((rand() * 2 - 1) * .5 * Math.exp(-u * 14) + Math.sin(TAU * f * s) * Math.exp(-u * 7)) * amp);
}
function pad(t0, len, freqs, amp, attack, release) {
  freqs.forEach((f, k) => [-1, 1].forEach(side => {
    const det = f * (1 + side * .0025), lfo = .13 + k * .05;
    put(dry, t0, len, side * .6, (u, s) => {
      const e = Math.min(1, s / attack) * Math.min(1, (len - s) / release);
      return (Math.sin(TAU * det * s) + .3 * Math.sin(TAU * det * 2 * s) + .12 * Math.sin(TAU * det * 3 * s)) * amp * e * (.75 + .25 * Math.sin(TAU * lfo * s + k));
    });
  }));
}

// ── fondo: zumbido grave continuo y acorde final ───────────────────────────
pad(0, DUR, [55, 82.41, 110], .045, 1.5, 1);
pad(4, 15, [164.81, 220], .012, 4, 3);                       // crece durante entrenamiento y ensamblaje
pad(19, 5, [110, 164.81, 220, 277.18, 329.63, 440], .03, .7, 1);   // La mayor: "en línea"

// ── 1 · arranque (0–4): tecleo y líneas de log ─────────────────────────────
for (let k = 0; k < 20; k++) click(.3 + k / 28, .11, -.3);
for (let k = 0; k < 26; k++) click(2.9 + k / 28, .11, -.3);
[1.3, 1.6, 1.9].forEach(t => tone(t, .09, 880, 880, .09, -.2, 4));
tone(2.2, .16, 660, 620, .09, -.2, 3);

// ── 2 · entrenamiento (4–9): las partículas convergen, la red aprende ──────
whoosh(3.7, 3, 180, 3200, .2, rise, -.8, .8);
tone(6.6, .9, 70, 45, .3, 0, 4);                              // la esfera termina de formarse
const SCALE = [0, 3, 5, 7, 10];                               // pentatónica menor
for (let t = 5, k = 0; t < 8.6; k++) {
  const p = prog(t, 5, 8.6), step = Math.floor(p * 14) + (k % 3);
  const f = 330 * 2 ** ((SCALE[step % 5] + 12 * Math.floor(step / 5)) / 12);
  tone(t, .05, f, f, .035, k % 2 ? .6 : -.6, 5);
  t += 1 / (6 + 12 * p);
}

// ── 3 · ensamblaje (9–14): el núcleo se compacta, anillos y módulos ────────
tone(8.8, 1.2, 620, 110, .09, 0, 2);
whoosh(8.8, 1.2, 2600, 220, .12, swell);
whoosh(9.4, .7, 300, 2400, .1, swell, -1, -.3);               // paneles entran
whoosh(9.4, .7, 300, 2400, .1, swell, 1, .3);
for (let k = 0; k < 4; k++) {
  whoosh(9 + k * .25, 1.4, 350 + k * 120, 1500 + k * 300, .06, swell, k % 2 ? .5 : -.5, k % 2 ? -.5 : .5);
  tone(10.4 + k * .25, .16, 150, 62, .22, 0, 4);              // el anillo encaja
  click(10.4 + k * .25, .1, 0);
}
for (let i = 0; i < 6; i++) {                                 // cada módulo llega a OK
  const t = 11.4 + i * .5;
  tone(t, .09, 1318.5, 1318.5, .06, -.7, 3);
  tone(t + .07, .3, 1760, 1760, .07, -.7, 6);
}
tone(13.4, .7, 392, 880, .05, 0, 1.5);                        // se activa la voz

// ── 5 · en línea (19–24): subida, impacto y título ─────────────────────────
whoosh(18.2, .82, 260, 7000, .26, rise, -.6, .6);
tone(18.2, .82, 180, 760, .06, 0, -1.5);
tone(19, 1.6, 68, 34, .4, 0, 3.5);
whoosh(19, 1.1, 5000, 300, .22, fall);
for (let i = 0; i < 12; i++) tone(19.8 + i * .11, .06, 2093 + (i % 2) * 523, 2093 + (i % 2) * 523, .03, -.6 + i * .11, 5);
tone(21, .9, 440, 880, .035, 0, 2);                           // la línea naranja se abre

// ── mezcla: eco estéreo en los efectos, fundidos y normalizado ─────────────
[[.23, .3], [.31, .3]].forEach(([delay, fb], ch) => {
  const d = Math.round(delay * SR), wet = new Float32Array(N), src = fx[ch], other = fx[1 - ch];
  for (let i = d; i < N; i++) wet[i] = (src[i - d] * .7 + other[i - d] * .3 + wet[i - d]) * fb;
  for (let i = 0; i < N; i++) dry[ch][i] += src[i] + wet[i] * .8;
});
let peak = 0;
for (const ch of dry) for (let i = 0; i < N; i++) {
  const t = i / SR;
  ch[i] = Math.tanh(ch[i] * 1.4) * prog(t, 0, .4) * (1 - prog(t, 23.3, 24));
  peak = Math.max(peak, Math.abs(ch[i]));
}

const out = resolve(process.argv[2] ?? 'audio/jarvis-sfx.wav'), pcm = Buffer.alloc(44 + N * 4);
pcm.write('RIFF', 0); pcm.writeUInt32LE(36 + N * 4, 4); pcm.write('WAVEfmt ', 8);
pcm.writeUInt32LE(16, 16); pcm.writeUInt16LE(1, 20); pcm.writeUInt16LE(2, 22); pcm.writeUInt32LE(SR, 24);
pcm.writeUInt32LE(SR * 4, 28); pcm.writeUInt16LE(4, 32); pcm.writeUInt16LE(16, 34); pcm.write('data', 36); pcm.writeUInt32LE(N * 4, 40);
for (let i = 0; i < N; i++) for (let ch = 0; ch < 2; ch++) pcm.writeInt16LE(Math.round(dry[ch][i] / peak * .85 * 32767), 44 + i * 4 + ch * 2);
mkdirSync(dirname(out), { recursive: true });
writeFileSync(out, pcm);
console.log(`listo: ${out} (${DUR}s, pico original ${peak.toFixed(2)})`);
