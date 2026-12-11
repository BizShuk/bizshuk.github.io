// timeline.js — 什麼時候發生什麼事: 每個艙段的旅程與鏡頭路徑. 時間為秒, 距離為世界單位.
import { clamp, ease, mix, logMix } from './math.js';

export const COMPLETE = 34;   // 太空站完工
export const RELEASE = 35.4;  // 無形的力把火箭托離對接環
export const IGNITE = 37.6;
export const WARP = 44;
export const GALAXY = 47.6;
export const END = 59;

// at: 開始被拉動, dur: 旅程長度, pivot: 完工位置的中心 (也是翻滾的軸),
// from: 漂流時的中心與角度, gap: 對接前停頓的位移, seal: 接合點.
const PIECES = {
  lower:  { at: 2.6,  dur: 3.4, pivot: [0, 98],     from: [-330, 210, -1.9],  gap: [0, 36],  seal: [0, 43] },
  labL:   { at: 5.6,  dur: 3.4, pivot: [-91, 0],    from: [-520, -160, 1.2],  gap: [-36, 0], seal: [-36, 0] },
  labR:   { at: 5.9,  dur: 3.4, pivot: [91, 0],     from: [470, 120, -1.4],   gap: [36, 0],  seal: [36, 0] },
  truss:  { at: 9,    dur: 3.2, pivot: [0, -54],    from: [260, -400, 0.9],   gap: [0, -36], seal: [0, -42] },
  tower:  { at: 12,   dur: 3,   pivot: [0, -108],   from: [-240, -400, -1.1], gap: [0, -32], seal: [0, -66] },
  ringL:  { at: 14.8, dur: 3.8, pivot: [-110, 118], from: [-560, 110, 0.8],   gap: [-44, 0], seal: [0, 152] },
  ringR:  { at: 14.8, dur: 3.8, pivot: [110, 118],  from: [600, -90, -0.9],   gap: [44, 0],  seal: [0, 152] },
  solarL: { at: 18.4, dur: 3.4, pivot: [-265, -54], from: [-640, -330, -0.7], gap: [-34, 0], seal: [-190, -54] },
  solarR: { at: 18.8, dur: 3.4, pivot: [265, -54],  from: [640, -320, 0.8],   gap: [34, 0],  seal: [190, -54] },
  stage:  { at: 24.4, dur: 3.6, pivot: [0, -234],   from: [330, -590, 2.2],   gap: [0, -38], seal: [0, -158] },
  nose:   { at: 27.6, dur: 3.6, pivot: [0, -339],   from: [-60, -640, -2],    gap: [0, -38], seal: [0, -292] },
};
export const PIECE_LIST = Object.keys(PIECES).map((id) => ({ id, ...PIECES[id], dock: PIECES[id].at + PIECES[id].dur }));
const BY_ID = Object.fromEntries(PIECE_LIST.map((p) => [p.id, p]));
export const dockTime = (id) => BY_ID[id].dock;

// 艙段在 t 時的位移 (相對完工位置), 角度與受力強度.
export function pose(id, t) {
  const p = BY_ID[id];
  const u = clamp((t - p.at) / p.dur);
  const seed = p.pivot[0] + p.from[1];
  const carry = ease(u / 0.74), snap = Math.pow(clamp((u - 0.82) / 0.18), 2);
  // 被抓住的瞬間抖一下, 沿弧線靠近, 停在接口外, 再吸上去.
  const grip = u > 0 && u < 0.14 ? Math.sin(u * 180) * 3 * (1 - u / 0.14) : 0;
  const arc = Math.sin(carry * Math.PI) * 46;
  const fx = p.from[0] - p.pivot[0] + Math.sin(t * 0.3 + seed) * 12;
  const fy = p.from[1] - p.pivot[1] + Math.cos(t * 0.24 + seed) * 10;
  const len = Math.hypot(fx, fy);
  return {
    pivot: p.pivot,
    dx: mix(fx, p.gap[0], carry) * (1 - snap) - fy / len * arc + grip,
    dy: mix(fy, p.gap[1], carry) * (1 - snap) + fx / len * arc,
    rot: (p.from[2] + Math.sin(t * 0.17 + seed) * 0.35) * (1 - ease(u / 0.7)),
    pull: u > 0 && u < 1 ? ease(u / 0.12) * ease((1 - u) / 0.1) : 0,
  };
}

// 鏡頭: [時間, 中心 x, 中心 y, 可見寬, 可見高, 跟拍的艙段 (畫面中心移向它一半)]
const SHOTS = [
  [0, 0, -60, 1500, 1120], [2.4, 0, -40, 1150, 880],
  [4, 0, 30, 560, 430, 'lower'], [5.9, 0, 56, 270, 210],
  [7.3, 0, 0, 900, 560], [9, -10, 0, 330, 250],
  [10.6, 0, -70, 640, 500, 'truss'], [12.2, 0, -56, 300, 220],
  [13.5, 0, -100, 480, 380, 'tower'], [15, 0, -100, 250, 210],
  [16.6, 0, 60, 980, 640], [18.6, 0, 112, 440, 310],
  [20.2, 0, -50, 1150, 640], [21.8, -235, -50, 400, 300], [23, -225, -50, 430, 330], [24.6, 0, -40, 840, 640],
  [26.3, 0, -230, 520, 460, 'stage'], [28, 0, -200, 260, 220],
  [29.6, 0, -330, 460, 420, 'nose'], [31.2, 0, -296, 240, 210],
  [33, 0, -84, 960, 800], [35, 0, -90, 900, 760],
  [36.4, 0, -200, 240, 210], [37.6, 0, -240, 330, 290],
];

function center([, x, y, , , id], t) {
  if (!id) return [x, y];
  const s = pose(id, t);
  return [mix(x, s.pivot[0] + s.dx, 0.5), mix(y, s.pivot[1] + s.dy, 0.5)];
}
function shot(t) {
  let i = 0;
  while (i < SHOTS.length - 2 && SHOTS[i + 1][0] < t) i++;
  const a = SHOTS[i], b = SHOTS[i + 1], k = ease((t - a[0]) / (b[0] - a[0]));
  const p = center(a, t), q = center(b, t);
  return [mix(p[0], q[0], k), mix(p[1], q[1], k), logMix(a[3], b[3], k), logMix(a[4], b[4], k)];
}

// 前後取樣平均, 讓鏡頭經過關鍵點時不會停頓.
export function camera(t) {
  const sum = [0, 0, 0, 0], N = 9;
  for (let i = 0; i < N; i++) shot(t + (i / (N - 1) - 0.5) * 1.3).forEach((v, j) => { sum[j] += v / N; });
  return { x: sum[0], y: sum[1], w: sum[2], h: sum[3] };
}

// 鏡頭翻滾: [時間, 弧度]. 組裝時每次對接左右傾轉, 起飛後繞著火箭轉滿一圈, 停在銀河時回正.
const ROLLS = [
  [0, -0.3], [2.4, -0.1], [5.9, 0.28], [7.3, 0.06], [9, -0.26], [12.2, 0.2], [15, -0.24], [16.6, -0.04],
  [18.6, 0.22], [20.2, 0.02], [21.8, -0.26], [24.6, 0.04], [28, 0.42], [31.2, -0.36], [33, -0.08], [COMPLETE, 0],
  [36.4, -0.22], [38.4, 0.15], [40.2, 1.1], [42.2, 2.5], [44.4, 4.1], [46.4, 5.35], [48.5, 5.95], [52, 6.18], [END, Math.PI * 2],
];
// 三次曲線穿過每個點, 轉動途中不停頓.
export function roll(t) {
  let i = 0;
  while (i < ROLLS.length - 2 && ROLLS[i + 1][0] < t) i++;
  const slope = (j) => {
    const p = ROLLS[j - 1], n = ROLLS[j + 1];
    return p && n ? (n[1] - p[1]) / (n[0] - p[0]) : 0;
  };
  const [t0, a] = ROLLS[i], [t1, b] = ROLLS[i + 1], d = t1 - t0, k = clamp((t - t0) / d), n = 1 - k;
  return n * n * ((1 + 2 * k) * a + k * d * slope(i)) + k * k * ((1 + 2 * n) * b - n * d * slope(i + 1));
}

// 火箭離開對接環的高度.
export function lift(t) {
  const f = Math.max(0, t - IGNITE);
  return 64 * ease((t - RELEASE) / 2.1) + 40 * (Math.exp(1.1 * f) - 1 - 1.1 * f) + 20 * f * f;
}
