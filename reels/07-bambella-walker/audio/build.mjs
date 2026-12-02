// node audio/build.mjs -> out/mix.wav (playful synthesized music + SFX on the picture's events, -14 LUFS)
import { writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const SR = 48000, DUR = 15.5, N = Math.ceil(DUR * SR);
const ff = (a) => execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', ...a], { maxBuffer: 1 << 30 });
let seed = 7; const noise = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 2147483648 - 1);
const mtof = (m) => 440 * 2 ** ((m - 69) / 12);
const add = (b, s, len, fn) => { const s0 = Math.floor(s * SR); for (let i = 0; i < len * SR; i++) { const k = s0 + i; if (k >= 0 && k < b.length) b[k] += fn(i / SR); } };
function wav(path, ch) { const n = ch[0].length, c = ch.length, b = Buffer.alloc(44 + n * 2 * c);
  b.write('RIFF', 0); b.writeUInt32LE(36 + n * 2 * c, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(c, 22);
  b.writeUInt32LE(SR, 24); b.writeUInt32LE(SR * 2 * c, 28); b.writeUInt16LE(2 * c, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(n * 2 * c, 40);
  for (let i = 0; i < n; i++) for (let k = 0; k < c; k++) b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, ch[k][i])) * 32767), 44 + (i * c + k) * 2); writeFileSync(path, b); }

// ---------- music: 120 BPM, C – G – Am – F, marimba melody, ukulele-ish strums, soft kick + clap + shaker ----------
const L = new Float32Array(N), R = new Float32Array(N);
const stereo = (t, len, fn, pan = 0.5) => { add(L, t, len, (x) => fn(x) * (1 - pan) * 1.4); add(R, t, len, (x) => fn(x) * pan * 1.4); };
const beat = 0.5, END = 14.0;
const CH = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]; // C G Am F
const marimba = (f, a) => (x) => (Math.sin(2 * Math.PI * f * x) + 0.25 * Math.sin(2 * Math.PI * f * 3.9 * x) * Math.exp(-x * 30)) * Math.exp(-x * 7) * Math.min(1, x * 400) * a;
const pluck = (f, a) => (x) => (Math.sin(2 * Math.PI * f * x) + 0.4 * Math.sin(4 * Math.PI * f * x) + 0.2 * Math.sin(6 * Math.PI * f * x)) * Math.exp(-x * 6) * Math.min(1, x * 300) * a;
// melody (MIDI note, beat index, length in beats), 2 phrases of 8 bars-of-2-beats... one note per half beat max
const MEL = [[72, 0], [76, 1], [79, 2], [76, 3], [74, 4], [79, 5], [74, 6], [71, 7], [72, 8], [76, 9], [81, 10], [79, 11], [77, 12], [76, 13], [74, 14], [72, 15],
  [72, 16], [76, 17], [79, 18], [84, 19], [83, 20], [79, 21], [74, 22], [79, 23], [81, 24], [79, 25], [76, 26], [72, 27]];
for (let b = 0; b * beat < END; b++) {
  const t = b * beat, ch = CH[Math.floor(b / 4) % 4];
  // bass on 1 and 3
  if (b % 2 === 0) stereo(t, 0.45, (x) => Math.sin(2 * Math.PI * mtof(ch[0] - 24) * x) * Math.exp(-x * 5) * Math.min(1, x * 200) * 0.32);
  // kick on 1 and 3, clap on 2 and 4 (from the intro's end)
  if (b % 2 === 0) stereo(t, 0.3, (x) => Math.sin(2 * Math.PI * (48 + 90 * Math.exp(-x * 30)) * x) * Math.exp(-x * 11) * 0.5);
  if (b % 2 === 1 && t > 1.9) stereo(t, 0.18, (x) => noise() * (Math.exp(-x * 30) + 0.6 * Math.exp(-Math.max(0, x - 0.012) * 40) * (x > 0.012)) * 0.11);
  // shaker on off-beats
  for (const h of [0.5]) stereo(t + h * beat, 0.06, (x) => noise() * Math.exp(-x * 70) * 0.045, b % 2 ? 0.35 : 0.65);
  // strum on beats 2 and 4
  if (b % 2 === 1) ch.forEach((m, i) => stereo(t + i * 0.012, 0.5, pluck(mtof(m), 0.035), 0.3 + i * 0.2));
}
for (const [m, b] of MEL) stereo(b * beat, 0.6, marimba(mtof(m), 0.12), 0.55);
// ending: C major arpeggio + chord that rings to the end
[60, 64, 67, 72, 76, 79, 84].forEach((m, i) => stereo(END + i * 0.06, 1.5, marimba(mtof(m), 0.09), 0.3 + (i % 3) * 0.2));
[48, 60, 64, 67].forEach((m) => stereo(END, 1.5, (x) => Math.sin(2 * Math.PI * mtof(m) * x) * Math.exp(-x * 2.2) * Math.min(1, x * 200) * 0.06));
stereo(END, 0.3, (x) => Math.sin(2 * Math.PI * (48 + 90 * Math.exp(-x * 30)) * x) * Math.exp(-x * 11) * 0.5);
wav('audio/music.wav', [L, R]);

// ---------- SFX (times match index.html) ----------
const SFX = [[0.12, 'pop'], [0.35, 'sparkle'], [1.0, 'pop'], [1.15, 'tick'], [2.2, 'whoosh'], [2.45, 'roll'], [3.25, 'thump'],
  [2.85, 'tap'], [3.1, 'tap'], [3.88, 'swish'], [4.15, 'pop'], [4.43, 'pop2'], [4.71, 'pop3'],
  [5.92, 'whoosh'], [6.2, 'swish'], [6.3, 'pop'], [6.7, 'up'], [7.4, 'down'], [7.75, 'up'], [8.2, 'down'],
  [8.35, 'whoosh'], [8.5, 'swish'], [8.6, 'pop'], ...[0, 1, 2, 3, 4, 5].map((i) => [8.85 + i * 0.17, 'tick' + i]), [9.95, 'roll'],
  [10.65, 'whoosh'], [10.8, 'swish'], [10.9, 'pop'], [11.1, 'zoom'], [11.45, 'sparkle'], [11.5, 'chime'], [12.6, 'whoosh'],
  [13.0, 'pop'], [13.4, 'sparkle'], [13.5, 'tap'], [13.75, 'pop'], [14.0, 'sparkle'], [14.6, 'click'], [14.62, 'chime']];
const B = new Float32Array(N);
const popf = (f0, f1) => [0.12, (x) => Math.sin(2 * Math.PI * (f0 + f1 * x) * x) * Math.exp(-x * 32) * 0.32];
const S = {
  pop: popf(420, 1300), pop2: popf(520, 1500), pop3: popf(640, 1700),
  tap: [0.06, (x) => Math.sin(2 * Math.PI * 1400 * x) * Math.exp(-x * 80) * 0.2],
  click: [0.05, (x) => (Math.sin(2 * Math.PI * 2200 * x) + noise() * 0.5) * Math.exp(-x * 120) * 0.3],
  tick: [0.1, (x) => Math.sin(2 * Math.PI * 1200 * x) * Math.exp(-x * 45) * 0.2],
  swish: [0.3, (x) => noise() * Math.sin(Math.PI * Math.min(1, x / 0.3)) * 0.09],
  whoosh: [0.45, (x) => { const k = x / 0.45; return noise() * Math.sin(Math.PI * k) ** 2 * 0.16; }],
  zoom: [0.6, (x) => (noise() * 0.5 + Math.sin(2 * Math.PI * (200 + 900 * x) * x) * 0.3) * Math.sin(Math.PI * x / 0.6) * 0.12],
  roll: [0.85, (x) => (noise() * 0.6 + Math.sin(2 * Math.PI * 70 * x) * 0.4) * Math.sin(Math.PI * x / 0.85) * (0.7 + 0.3 * Math.sin(2 * Math.PI * 22 * x)) * 0.12],
  thump: [0.35, (x) => Math.sin(2 * Math.PI * (55 + 70 * Math.exp(-x * 25)) * x) * Math.exp(-x * 9) * 0.45],
  up: [0.3, (x) => Math.sin(2 * Math.PI * (500 * x + 450 * x * x / 0.3)) * Math.exp(-x * 7) * 0.12],
  down: [0.3, (x) => Math.sin(2 * Math.PI * (950 * x - 450 * x * x / 0.3)) * Math.exp(-x * 7) * 0.12],
  sparkle: [0.6, (x) => [2093, 2637, 3136, 4186].reduce((s, f, i) => s + (x > i * 0.05 ? Math.sin(2 * Math.PI * f * x) * Math.exp(-(x - i * 0.05) * 8) : 0), 0) * 0.05],
  chime: [1.0, (x) => [72, 76, 79, 84].reduce((s, m, i) => s + (x > i * 0.05 ? Math.sin(2 * Math.PI * mtof(m + 12) * x) * Math.exp(-(x - i * 0.05) * 4) : 0), 0) * 0.06],
};
[0, 1, 2, 3, 4, 5].forEach((i) => { const f = mtof(76 + [0, 2, 4, 5, 7, 9][i]); S['tick' + i] = [0.25, (x) => Math.sin(2 * Math.PI * f * 2 * x) * Math.exp(-x * 18) * 0.16]; });
for (const [t, k] of SFX) { const [len, fn] = S[k]; add(B, t, len, fn); }
wav('audio/sfx.wav', [B]);

// ---------- mix: music under the SFX, fade out, loudness -14 LUFS ----------
ff(['-i', 'audio/music.wav', '-i', 'audio/sfx.wav', '-filter_complex',
  `[0:a]volume=0.8[m];[1:a]pan=stereo|c0=c0|c1=c0,volume=1.0[s];[m][s]amix=inputs=2:normalize=0,afade=t=out:st=${DUR - 0.6}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=${SR}[a]`,
  '-map', '[a]', '-ar', String(SR), 'out/mix.wav']);
console.log('-> out/mix.wav');
