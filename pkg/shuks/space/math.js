// math.js — 各模組共用的插值與亂數.
export const TAU = Math.PI * 2;
export const clamp = (v, lo = 0, hi = 1) => Math.max(lo, Math.min(hi, v));
export const ease = (v) => { v = clamp(v); return v * v * (3 - 2 * v); };
export const mix = (a, b, k) => a + (b - a) * k;
export const logMix = (a, b, k) => a * Math.pow(b / a, k);

// 從 start 起花 dur 秒由 0 升到 1; rampArea 是它累積到 t 的面積 (速度 -> 距離).
export const ramp = (t, start, dur) => ease((t - start) / dur);
export function rampArea(t, start, dur) {
  const u = (t - start) / dur;
  if (u <= 0) return 0;
  return u < 1 ? dur * (u * u * u - u * u * u * u / 2) : dur / 2 + (u - 1) * dur;
}

// 固定種子, 每次播放的星空與地球都一樣.
export function seeded(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
    return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
  };
}

export function mixColor(a, b, k) {
  return 'rgb(' + a.map((v, i) => Math.round(mix(v, b[i], k))) + ')';
}
