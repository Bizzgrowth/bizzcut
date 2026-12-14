// Mezcla efectos + voz sobre videos/jarvis.mp4 y escribe videos/jarvis-audio.mp4 (el video no se recodifica).
// Uso: node tools/jarvis-mezcla.mjs   (antes: tools/jarvis-sfx.mjs y tools/voz.ps1 para generar los WAV de audio/)

import { spawnSync } from 'node:child_process';
import { existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

function wingetFfmpeg() {
  const packages = join(process.env.LOCALAPPDATA ?? '', 'Microsoft', 'WinGet', 'Packages');
  if (!existsSync(packages)) return null;
  for (const pkg of readdirSync(packages).filter(d => d.startsWith('Gyan.FFmpeg')))
    for (const build of readdirSync(join(packages, pkg))) {
      const exe = join(packages, pkg, build, 'bin', 'ffmpeg.exe');
      if (existsSync(exe)) return exe;
    }
  return null;
}
const FFMPEG = process.env.FFMPEG ?? wingetFfmpeg() ?? 'ffmpeg';

// la voz de Windows deja pausas largas: se recortan a 0,4 s y se acelera un 10 % para que quepa en su subtítulo
const voz = 'silenceremove=stop_periods=-1:stop_duration=0.4:stop_threshold=-45dB,atempo=1.1,aresample=48000';
const filtro = [
  `[2:a]${voz},adelay=14300:all=1[v1]`,                       // "Buenos días. Todos los sistemas en línea."
  `[3:a]${voz},adelay=17250:all=1[v2]`,                       // "¿En qué trabajamos hoy?"
  '[v1][v2]amix=inputs=2:normalize=0:duration=longest,highpass=f=110,aecho=0.8:0.9:38:0.2,volume=1.6,aformat=channel_layouts=stereo,apad=whole_dur=24,asplit[voz][key]',
  '[1:a][key]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=450[fondo]',   // el fondo baja mientras habla
  '[fondo][voz]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]',
].join(';');

const r = spawnSync(FFMPEG, ['-y', '-hide_banner', '-loglevel', 'error',
  '-i', 'videos/jarvis.mp4', '-i', 'audio/jarvis-sfx.wav', '-i', 'audio/voz-1.wav', '-i', 'audio/voz-2.wav',
  '-filter_complex', filtro, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', '24',
  'videos/jarvis-audio.mp4'], { stdio: 'inherit' });
if (r.error) throw r.error;
console.log(r.status ? 'ffmpeg falló' : 'listo: videos/jarvis-audio.mp4');
process.exitCode = r.status ?? 1;
