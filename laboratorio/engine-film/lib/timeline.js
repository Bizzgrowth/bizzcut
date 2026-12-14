// The film's clock. Video time v = music time − MUSIC_IN (music: audio/music-take1.mp3).
// Every cut lands on a musical event measured with librosa (tools/analyze.py); keep it that way.
export const MUSIC_IN = 3.0;
export const LOOP = 85.4;                 // the film's length; frame LOOP is frame 0 again
export const BEAT = 0.5805, BEAT0 = 2.461 - MUSIC_IN;   // beat k sits at BEAT0 + k·BEAT
export const beatAt = k => BEAT0 + k * BEAT;
// musical events (video time)
export const MUS = {
  firstNote: 0.62,       // the felt-piano motif starts
  build: 15.62,          // sub-bass hit: the build begins
  groove: 24.8,          // main groove
  accent1: 33.8,
  accent2: 41.0,
  impact: 53.12,         // big hit — the Verified % lands here
  breakStart: 62.0,      // music thins out, near-silence 63–64.6
  climax: 65.0,          // full climax
  finalChord: 84.6,      // last chord; its tail rings over the loop point
};
// scene windows [start, end) — one file per scene in scenes/
export const SCENES = {
  read:     [0, 15.62],
  links:    [15.62, 24.8],
  geometry: [24.8, 33.8],
  agents:   [33.8, 41.0],
  matrix:   [41.0, 53.12],
  second:   [53.12, 62.0],
  human:    [62.0, 80.5],
  loop:     [80.5, LOOP],
};
// narration start times (video time) and spoken lengths in seconds [en, es]
export const VO = [
  [1.0, 3.35, 3.32], [7.9, 6.13, 7.53], [16.2, 6.15, 6.53], [25.4, 4.67, 5.69], [34.4, 5.23, 5.79],
  [41.6, 5.45, 5.86], [48.4, 3.69, 4.63], [54.2, 4.27, 5.97], [65.8, 3.29, 4.20], [75.0, 3.96, 4.37],
];
