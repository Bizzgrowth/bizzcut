# Builds the soundtrack for one language: looped music bed + narration, voice first.
#   tools/.venv/Scripts/python.exe tools/mix.py en|es
# Done sample by sample (numpy) rather than in an ffmpeg graph, so the loop and the ducking are exact:
#  - music: take 1 from MUSIC_IN, LOOP seconds long; everything after LOOP (the final chord's tail) is wrapped onto
#    the start, so the file played on repeat is one continuous waveform (no click, no level jump at the seam);
#  - voice: each line cleaned and compressed (ffmpeg), trimmed of the model's leading silence, placed on its cue;
#  - ducking: a drawn volume automation (like an editor's keyframes), not a compressor — the bed dips under each
#    line with smooth ramps, stays down across short gaps, and dips deeper over the climax;
#  - loudness: one constant gain to -14 LUFS, then a gentle true-peak limiter at -1 dBTP.
import glob, json, os, re, subprocess, sys
import numpy as np, soundfile as sf

lang = sys.argv[1]
FF = glob.glob(os.path.expandvars(r'%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe'))[0]
SR, MUSIC_IN, LOOP = 48000, 3.0, 85.4
CUES = [1.0, 7.9, 16.2, 25.4, 34.4, 41.6, 48.4, 54.2, 65.8, 75.0]
CLIMAX = (65.0, 80.5)
BED_DB, CLIMAX_DB = -5.0, -7.5          # music level when nobody speaks (it is mastered very loud, -12.5 LUFS)
DUCK_DB, CLIMAX_DUCK_DB = -15.0, -20.0  # extra dip under the voice (deeper over the climax)
PRE, POST, JOIN = .22, .45, 1.1          # dip starts before the line, holds after it; gaps shorter than JOIN stay down
DOWN, UP = .28, .7                       # ramp lengths (s)
VOICE_DB = 0.0

def decode(path, chain=None, mono=False):
    tmp = f'audio/.tmp-{os.getpid()}.wav'
    af = (chain + ',' if chain else '') + f'aresample={SR}'
    subprocess.run([FF, '-y', '-hide_banner', '-loglevel', 'error', '-i', path, '-af', af, '-ac', '1' if mono else '2', '-c:a', 'pcm_f32le', tmp], check=True)
    y, _ = sf.read(tmp, dtype='float32'); os.remove(tmp)
    return y

n = int(round(LOOP * SR))
music = decode('audio/music-take1.mp3')
a = int(round(MUSIC_IN * SR))
body, tail = music[a:a + n].copy(), music[a + n:]
HEAD_FADE = int(.45 * SR)                               # the take's pre-roll before the first piano note fades in
body[:HEAD_FADE] *= (.5 - .5 * np.cos(np.pi * np.arange(HEAD_FADE) / HEAD_FADE))[:, None]
body[:len(tail)] += tail                                  # wrap the tail onto the head → seamless repeat

# voice
VOICE_CHAIN = 'highpass=f=90,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=180:makeup=4dB'
voice = np.zeros(n, dtype='float32'); spans = []
for cue, f in zip(CUES, sorted(glob.glob(f'audio/vo/{lang}/*.wav'))):
    v = decode(f, VOICE_CHAIN, mono=True)
    on = np.flatnonzero(np.abs(v) > 10 ** (-50 / 20)); v = v[on[0]:on[-1] + 1]
    s = int(cue * SR); voice[s:s + len(v)] += v[:n - s]
    spans.append([cue, cue + len(v) / SR])

# music automation (dB), drawn on a 1 ms grid
t = np.arange(n) / SR
gdb = np.where((t >= CLIMAX[0]) & (t < CLIMAX[1]), CLIMAX_DB, BED_DB).astype('float64')
merged = []
for s, e in spans:
    s, e = s - PRE, e + POST
    if merged and s - merged[-1][1] < JOIN: merged[-1][1] = e
    else: merged.append([s, e])
duck = np.zeros(n)
for s, e in merged:
    depth = CLIMAX_DUCK_DB if CLIMAX[0] <= s < CLIMAX[1] else DUCK_DB
    down = np.clip((t - (s - DOWN)) / DOWN, 0, 1); up = np.clip(((e + UP) - t) / UP, 0, 1)
    shape = np.minimum(down, up); shape = .5 - .5 * np.cos(np.pi * shape)       # smooth S-curves
    duck = np.minimum(duck, depth * shape)
env = 10 ** ((gdb + duck) / 20)
mix = body * env[:, None] + (voice * 10 ** (VOICE_DB / 20))[:, None]

pre = f'audio/mix-{lang}-pre.wav'; sf.write(pre, mix.astype('float32'), SR, subtype='FLOAT')
m = subprocess.run([FF, '-hide_banner', '-i', pre, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1])
out = f'audio/mix-{lang}.wav'
# the limiter has memory and look-ahead; run it over three laps of the loop and keep the middle lap, so it sees the
# seam as continuous audio (the result is the steady-state loop, wrapping cleanly into itself)
laps = f'audio/.laps-{lang}.wav'; sf.write(laps, np.tile(mix, (3, 1)).astype('float32'), SR, subtype='FLOAT')
lim = f'audio/.laps-{lang}-lim.wav'
subprocess.run([FF, '-y', '-hide_banner', '-loglevel', 'error', '-i', laps, '-af', f'volume={-14 - I:.2f}dB,alimiter=limit=0.89:attack=5:release=60:level=false:latency=1', '-c:a', 'pcm_f32le', lim], check=True)
y3, _ = sf.read(lim, dtype='float32'); sf.write(out, y3[n:2 * n], SR, subtype='PCM_24')
os.remove(laps); os.remove(lim)
# stems for checking the balance
sf.write(f'audio/.stem-{lang}-bed.wav', (body * env[:, None]).astype('float32'), SR, subtype='FLOAT')
sf.write(f'audio/.stem-{lang}-voice.wav', voice.astype('float32'), SR, subtype='FLOAT')
print(lang, f'pre {I} LUFS, gain {-14 - I:+.2f} dB ->', out, '| voice spans', [[round(s, 2), round(e, 2)] for s, e in spans])
