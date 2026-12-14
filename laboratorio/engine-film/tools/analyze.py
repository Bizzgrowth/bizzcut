# Objective look at a music take: tempo, beat grid, onset of sound, energy per bar, structural boundaries.
import sys, numpy as np, librosa
y, sr = librosa.load(sys.argv[1], sr=22050, mono=True)
dur = len(y) / sr
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units='time')
tempo = float(np.atleast_1d(tempo)[0])
rms = librosa.feature.rms(y=y)[0]; t_rms = librosa.times_like(rms, sr=sr)
first = t_rms[np.argmax(rms > rms.max() * .05)]
print(f'duration {dur:.2f}s  tempo {tempo:.1f} BPM  beats {len(beats)}  first sound {first:.2f}s')
ib = np.diff(beats); print(f'beat interval median {np.median(ib):.3f}s  std {ib.std():.3f}')
print('first beats', np.round(beats[:8], 2))
# energy per 2 s in dB
for s in range(0, int(dur), 4):
    m = (t_rms >= s) & (t_rms < s + 4); print(f'{s:3d}s {20*np.log10(rms[m].mean()+1e-9):6.1f} dB', end='  |  ' if (s//4) % 4 != 3 else '\n')
print()
# structural boundaries from chroma + mfcc self-similarity
feat = np.vstack([librosa.feature.chroma_cqt(y=y, sr=sr), librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)])
bounds = librosa.segment.agglomerative(feat, 9); bt = librosa.frames_to_time(bounds, sr=sr)
print('section boundaries', np.round(bt, 1))
