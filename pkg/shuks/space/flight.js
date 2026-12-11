// flight.js — 火箭離站後的路徑, 火焰, 以及抵達銀河的星芒. 座標為翻滾前的螢幕像素.
import { TAU, clamp, ease, mix, logMix, seeded } from './math.js';
import { END, GALAXY, IGNITE, WARP } from './timeline.js';
import { blob, galaxyCore, warpAmount } from './sky.js';
import { nose, stage } from './station.js';

const LENGTH = 220;
export const ROCKET_MID = -100;              // 火箭中段, 鏡頭對準這裡
const ARRIVE = END - 3;
const rnd = seeded(99);
const PUFFS = Array.from({ length: 34 }, () => ({ at: rnd(), side: (rnd() - 0.5) * 2, size: 8 + rnd() * 14 }));

// 起飛時火箭在畫面上的位置, 以及躍遷後開始飛向銀河的位置.
export const focus = (W, H) => ({ x: W / 2, y: H * 0.46 });
const depart = (W, H) => ({ x: W * (W > H ? 0.3 : 0.24), y: H * 0.58 });

// 飛向銀河核心的曲線, k 由 0 到 1.
function curve(W, H, k) {
  const a = depart(W, H), b = { x: W * 0.36, y: H * 0.2 }, e = galaxyCore(W, H), n = 1 - k;
  return {
    x: n * n * a.x + 2 * n * k * b.x + k * k * e.x,
    y: n * n * a.y + 2 * n * k * b.y + k * k * e.y,
    angle: Math.atan2(n * (b.y - a.y) + k * (e.y - b.y), n * (b.x - a.x) + k * (e.x - b.x)) + Math.PI / 2,
  };
}
const journey = (t) => ease((t - GALAXY) / (ARRIVE - GALAXY));

export const heading = (W, H, t) => curve(W, H, 0).angle * ease((t - WARP + 2) / 3.4);

// scale: 鏡頭比例. 起飛初期火箭與太空站同尺寸, 之後維持看得清楚的大小.
export function rocketState(W, H, t, scale) {
  const unit = Math.min(W, H * 0.8) / LENGTH, f = focus(W, H), a = depart(W, H);
  if (t < GALAXY) {
    const k = ease((t - WARP) / (GALAXY - WARP));
    const near = unit * logMix(0.14, 0.5, ease((t - WARP + 0.8) / 2.6));
    return { x: mix(f.x, a.x, k), y: mix(f.y, a.y, k), angle: heading(W, H, t), size: Math.max(scale, near) };
  }
  return { ...curve(W, H, journey(t)), size: logMix(unit * 0.5, 2.5 / LENGTH, ease((t - GALAXY) / (ARRIVE - GALAXY - 1.2))) };
}

const TONGUES = [[19, 150, 'rgba(255,104,50,.65)'], [14, 104, 'rgba(255,180,80,.8)'], [8, 62, 'rgba(255,250,225,.95)']];
function drawFlame(c, t, power) {
  if (power <= 0) return;
  const flick = 1 + Math.sin(t * 61) * 0.06 + Math.sin(t * 37) * 0.05;
  c.globalCompositeOperation = 'lighter';
  const glow = c.createRadialGradient(0, 24, 0, 0, 24, 90 * power);
  glow.addColorStop(0, 'rgba(255,190,110,.6)'); glow.addColorStop(1, 'rgba(255,110,60,0)');
  c.fillStyle = glow; c.fillRect(-160, -140, 320, 330);
  for (const [w, length, color] of TONGUES) {
    const L = length * power * flick, g = c.createLinearGradient(0, 12, 0, 12 + L);
    g.addColorStop(0, color); g.addColorStop(1, 'rgba(255,80,40,0)');
    c.fillStyle = g;
    c.beginPath(); c.moveTo(-w, 12); c.bezierCurveTo(-w * 1.5, 12 + L * 0.4, -w * 0.4, 12 + L * 0.7, 0, 12 + L);
    c.bezierCurveTo(w * 0.4, 12 + L * 0.7, w * 1.5, 12 + L * 0.4, w, 12); c.closePath(); c.fill();
  }
  c.globalCompositeOperation = 'source-over';
}
function drawSmoke(c, since) {
  for (const p of PUFFS) {
    const k = clamp((since - p.at * 0.6) / 1.9);
    if (k <= 0 || k >= 1) continue;
    blob(c, p.side * (14 + 120 * Math.sqrt(k)), 30 + 110 * k * (1.2 - Math.abs(p.side)), p.size * (0.8 + 2.6 * k), '236,226,246', (1 - k) * 0.5);
  }
}
function drawTrail(c, W, H, t) {
  const head = journey(t), N = 48;
  c.lineCap = 'round'; c.strokeStyle = '#ffd6a0';
  for (let i = 0; i < N; i++) {
    const a = curve(W, H, i / N * head), b = curve(W, H, (i + 1) / N * head);
    c.globalAlpha = Math.pow(i / N, 1.6) * 0.75; c.lineWidth = mix(0.6, 2, i / N);
    c.beginPath(); c.moveTo(a.x, a.y); c.lineTo(b.x, b.y); c.stroke();
  }
  c.globalAlpha = 1;
}
function drawTwinkle(c, x, y, size) {
  c.globalCompositeOperation = 'lighter'; c.fillStyle = '#fff6e0';
  for (const [w, h] of [[size, size * 0.035], [size * 0.035, size]]) { c.beginPath(); c.ellipse(x, y, w, h, 0, 0, TAU); c.fill(); }
  c.globalCompositeOperation = 'source-over';
}

export function drawRocket(c, W, H, t, r) {
  if (t > GALAXY) drawTrail(c, W, H, t);
  if (t < ARRIVE) {
    const since = t - IGNITE;
    c.save();
    c.translate(r.x, r.y); c.rotate(r.angle); c.scale(r.size, r.size); c.translate(0, -ROCKET_MID);
    if (since > 0 && since < 2.6) drawSmoke(c, since);
    drawFlame(c, t, ease(since / 0.8) * (1 + 0.7 * warpAmount(t)));
    stage(c); nose(c, t);
    c.restore();
  }
  const near = ease((t - ARRIVE + 1.6) / 1.4) * (1 - 0.55 * ease((t - ARRIVE) / 2.4));
  if (near > 0) drawTwinkle(c, r.x, r.y, Math.min(W, H) * 0.075 * near);
}
