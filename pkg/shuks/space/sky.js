// sky.js — 背景: 天色, 星空, 地球, 銀河. 座標為翻滾前的螢幕像素, 所以要畫到畫面外一圈.
import { TAU, clamp, ease, mix, logMix, mixColor, ramp, rampArea, seeded } from './math.js';
import { END, GALAXY, IGNITE, WARP } from './timeline.js';

// 鏡頭翻滾時可能入鏡的範圍: 畫面中央起算的半徑.
const reach = (W, H) => Math.hypot(W, H) * 0.55;
const unseen = (W, H, x, y, r) => Math.hypot(x - W / 2, y - H / 2) > reach(W, H) + r;

// [時間, 天頂, 下緣]
const TINTS = [
  [0, [24, 26, 78], [142, 92, 134]], [16, [16, 30, 84], [52, 108, 170]], [33, [18, 22, 72], [98, 70, 138]],
  [42, [17, 17, 58], [44, 34, 98]], [47, [40, 22, 92], [86, 34, 112]], [54, [19, 16, 52], [36, 20, 64]],
];
export function drawBackdrop(c, W, H, t) {
  let i = 0;
  while (i < TINTS.length - 2 && TINTS[i + 1][0] < t) i++;
  const a = TINTS[i], b = TINTS[i + 1], k = ease((t - a[0]) / (b[0] - a[0]));
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, mixColor(a[1], b[1], k)); g.addColorStop(1, mixColor(a[2], b[2], k));
  const r = reach(W, H);
  c.fillStyle = g; c.fillRect(W / 2 - r, H / 2 - r, r * 2, r * 2);
}

const rnd = seeded(20261211);
const STARS = Array.from({ length: 520 }, () => ({
  x: rnd(), y: rnd(), depth: 0.25 + rnd() * 0.75, size: 0.5 + Math.pow(rnd(), 4) * 1.5,
  color: ['#fff', '#fff', '#cfe0ff', '#ffe3c2'][Math.floor(rnd() * 4)], alpha: 0.35 + rnd() * 0.6,
}));

// 躍遷強度, 以及星星流過的速度與累積距離 (每秒幾個畫面高).
export const warpAmount = (t) => ramp(t, WARP, 1.4) - ramp(t, GALAXY - 0.6, 1.3);
const starSpeed = (t) => 0.6 * (ramp(t, IGNITE + 0.6, 6) - ramp(t, GALAXY, 3)) + 3.2 * warpAmount(t);
const starTravel = (t) => 0.6 * (rampArea(t, IGNITE + 0.6, 6) - rampArea(t, GALAXY, 3))
  + 3.2 * (rampArea(t, WARP, 1.4) - rampArea(t, GALAXY - 0.6, 1.3));

// heading: 火箭朝向 (弧度, 0 為正上方), lenses: 受力點 {x, y, e}.
export function drawStars(c, W, H, t, cam, heading, lenses) {
  const side = reach(W, H) * 2.1, speed = H * starSpeed(t), dist = H * starTravel(t);
  const zoom = Math.pow(900 / cam.w, 0.1), cos = Math.cos(heading), sin = Math.sin(heading);
  const wrap = (v) => ((v % side + side) % side - side / 2) * zoom;
  c.lineCap = 'round';
  for (const s of STARS) {
    const x = wrap(s.x * side - cam.x * 0.25 * s.depth), y = wrap(s.y * side - cam.y * 0.25 * s.depth + dist * s.depth);
    let px = W / 2 + x * cos - y * sin, py = H / 2 + x * sin + y * cos, tx = 0, ty = 0;
    for (const l of lenses) {                       // 星光繞過受力點: 往外推, 並拉成切線方向的弧
      const ox = px - l.x, oy = py - l.y, r = Math.hypot(ox, oy) || 1, bent = (r + Math.sqrt(r * r + 4 * l.e * l.e)) / 2;
      const arc = Math.min(l.e * 0.5, l.e * l.e / r * 0.5);
      px = l.x + ox / r * bent; py = l.y + oy / r * bent;
      tx -= oy / r * arc; ty += ox / r * arc;
    }
    const tail = speed * 0.07 * s.depth;
    if (tail > 1.5) { tx += sin * tail; ty -= cos * tail; }
    c.globalAlpha = s.alpha;
    if (Math.abs(tx) + Math.abs(ty) > 1.5) {
      c.strokeStyle = s.color; c.lineWidth = s.size * 1.4;
      c.beginPath(); c.moveTo(px - tx / 2, py - ty / 2); c.lineTo(px + tx / 2, py + ty / 2); c.stroke();
    } else {
      c.fillStyle = s.color; c.beginPath(); c.arc(px, py, s.size, 0, TAU); c.fill();
    }
  }
  c.globalAlpha = 1;
}

function sprite(size, paint) {
  const el = document.createElement('canvas');
  el.width = el.height = size;
  paint(el.getContext('2d'));
  return el;
}
export function blob(c, x, y, r, rgb, alpha) {
  const g = c.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(${rgb},${alpha})`); g.addColorStop(1, `rgba(${rgb},0)`);
  c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2);
}

// 地表: 散在球面上的雲與陸地. 大多集中在極區, 因為地平線那一帶看到的就是球頂.
const patch = (rgb, n, alpha) => sprite(96, (c) => {
  for (let i = 0; i < n; i++) blob(c, 26 + rnd() * 44, 34 + rnd() * 28, 8 + rnd() * 17, rgb, alpha);
});
const CLOUDS = [0, 1, 2].map(() => patch('255,255,255', 22, 0.4));
const LANDS = [patch('122,152,96', 26, 0.6), patch('190,164,112', 26, 0.55)];
const pick = (list) => list[Math.floor(rnd() * list.length)];
const scatter = (n, imgs, lat, size, vary) => Array.from({ length: n }, () => ({
  lon: rnd() * TAU, lat: lat(), size: size + rnd() * vary, img: pick(imgs),
}));
const polar = () => Math.acos(0.04 + rnd() * 0.5), anywhere = () => (rnd() - 0.6) * 2;
const SPOTS = [
  ...scatter(34, LANDS, polar, 0.1, 0.1), ...scatter(26, LANDS, anywhere, 0.2, 0.22),
  ...scatter(130, CLOUDS, polar, 0.04, 0.07), ...scatter(70, CLOUDS, anywhere, 0.12, 0.2),
];

// 貼著畫面下緣的地平線; 起飛後縮成一顆球, 再消失.
export function drawEarth(c, W, H, t, cam) {
  const q = clamp((t - IGNITE - 1.2) / 5.6), away = ease(q);
  if (q >= 1) return;
  const drop = (1 - ease(q * 4)) * H * clamp(0.14 * Math.log(900 / cam.w) - cam.y * 0.0004, -0.1, 0.26);
  const R = logMix(1.5 * Math.max(W, H), 3, away);
  const x = W / 2 - W * 0.12 * away, y = mix(H * 0.79 + drop, H * 0.72, away) + R;
  if (unseen(W, H, x, y, R * 1.05)) return;
  c.save();
  c.globalAlpha = 1 - ease((q - 0.85) / 0.15);
  const air = c.createRadialGradient(x, y, R * 0.985, x, y, R * 1.045);
  air.addColorStop(0, 'rgba(190,236,255,.95)'); air.addColorStop(0.28, 'rgba(120,196,255,.6)');
  air.addColorStop(0.5, 'rgba(255,176,140,.2)'); air.addColorStop(1, 'rgba(255,150,160,0)');
  c.fillStyle = air; c.beginPath(); c.arc(x, y, R * 1.045, 0, TAU); c.fill();
  c.beginPath(); c.arc(x, y, R, 0, TAU); c.clip();
  const sea = c.createRadialGradient(x - R * 0.2, y - R * 0.3, R * 0.1, x, y, R);
  sea.addColorStop(0, '#2d6cb4'); sea.addColorStop(0.75, '#2360ab'); sea.addColorStop(0.95, '#3c8bce'); sea.addColorStop(1, '#a8e2f6');
  c.fillStyle = sea; c.fillRect(x - R, y - R, R * 2, R * 2);
  for (const s of SPOTS) {
    const lon = s.lon + t * 0.014, cosLat = Math.cos(s.lat), facing = cosLat * Math.cos(lon);
    const ux = cosLat * Math.sin(lon), uy = -Math.sin(s.lat), w = s.size * R, px = x + ux * R, py = y + uy * R;
    if (facing < 0.03 || unseen(W, H, px, py, w)) continue;
    c.save();
    c.translate(px, py); c.rotate(Math.atan2(uy, ux)); c.scale(facing, 1);
    c.drawImage(s.img, -w / 2, -w, w, w * 2);
    c.restore();
  }
  const night = c.createLinearGradient(x - R * 0.2, y - R * 0.3, x + R * 0.9, y + R * 0.5);
  night.addColorStop(0, 'rgba(24,16,70,0)'); night.addColorStop(1, 'rgba(20,14,62,.85)');
  c.fillStyle = night; c.fillRect(x - R, y - R, R * 2, R * 2);
  c.restore();
}

// 銀河: 兩條對數螺旋臂. r 與 a 是盤面上的極座標, r = 1 為外緣.
const halo = (rgb) => sprite(64, (c) => blob(c, 32, 32, 32, rgb, 1));
const HAZE = { core: halo('255,214,150'), warm: halo('255,150,140') };
const gauss = () => (rnd() + rnd() + rnd() - 1.5) / 1.5;
const spiral = (r, arm) => arm * Math.PI + Math.log(r / 0.1) * 2.5;
const BULGE = Array.from({ length: 700 }, () => ({
  r: Math.abs(gauss()) * 0.22, a: rnd() * TAU, size: 0.6 + rnd(), color: pick(['#ffe9c4', '#ffd29a']), alpha: 0.5,
}));
const ARMS = Array.from({ length: 2700 }, (_, i) => {
  const r = 0.1 + Math.pow(rnd(), 0.75) * 0.95;
  return {
    r, a: spiral(r, i % 2) + gauss() * (0.3 + 0.16 / r) * (i % 5 ? 0.75 : 2.2), size: 0.5 + Math.pow(rnd(), 3) * 1.6,
    color: rnd() < 0.1 ? '#ff9ec4' : r < 0.35 ? '#ffe0c0' : pick(['#b9c8ff', '#b9c8ff', '#f4f2ff']), alpha: 0.3 + rnd() * 0.6,
  };
});
// 星雲只畫一次: 正面的盤面存成一張圖, 播放時再壓扁旋轉.
const MIST_R = 300;
const MIST = sprite(MIST_R * 2.8, (c) => {
  c.translate(MIST_R * 1.4, MIST_R * 1.4);
  for (let i = 0; i < 420; i++) {
    const r = 0.06 + i / 420 * 0.95, a = spiral(r, i % 2) + gauss() * 0.34;
    const rgb = r < 0.3 ? '255,170,130' : i % 11 === 0 ? '255,110,170' : '104,128,255';
    blob(c, Math.cos(a) * r * MIST_R, Math.sin(a) * r * MIST_R, MIST_R * (0.1 + rnd() * 0.16), rgb, 0.085);
  }
});
const TILT = -0.42, FLAT = 0.44;

export const galaxyCore = (W, H) => ({ x: W * (W > H ? 0.55 : 0.5), y: H * 0.42 });

// 鏡頭從星海中一路後退, 直到看見整個銀河.
export function drawGalaxy(c, W, H, t) {
  const seen = ease((t - GALAXY + 0.9) / 2.2);
  if (!seen) return;
  const { x, y } = galaxyCore(W, H), full = Math.min(W * 0.62, H * 0.82) * 0.74;
  const R = full * logMix(7, 1, 1 - Math.pow(1 - clamp((t - GALAXY + 0.9) / 8.4), 2.4));
  const spin = -t * 0.035, ct = Math.cos(TILT), st = Math.sin(TILT);
  const at = (s) => {
    const u = Math.cos(s.a + spin) * s.r * R, v = Math.sin(s.a + spin) * s.r * R * FLAT;
    return [x + u * ct - v * st, y + u * st + v * ct];
  };
  c.globalCompositeOperation = 'lighter';
  c.save();
  c.translate(x, y); c.rotate(TILT); c.scale(R / MIST_R, R / MIST_R * FLAT); c.rotate(spin);
  c.globalAlpha = seen; c.drawImage(MIST, -MIST_R * 1.4, -MIST_R * 1.4);
  c.restore();
  const arrive = ease((t - END + 3.4) / 0.8) * (1 - 0.5 * ease((t - END + 2.4) / 2.2));
  c.save(); c.translate(x, y); c.rotate(TILT);
  for (const [img, w, h, a] of [[HAZE.warm, 0.6, 0.34, 0.3], [HAZE.core, 0.32, 0.2, 0.5 + arrive * 0.4], [HAZE.core, 0.13, 0.1, 0.8]]) {
    c.globalAlpha = a * seen; c.drawImage(img, -w * R, -h * R, w * R * 2, h * R * 2);
  }
  c.restore();
  const grow = 1.3 * clamp(Math.sqrt(R / full), 1, 2);
  for (const list of [BULGE, ARMS]) for (const s of list) {
    const [px, py] = at(s), w = s.size * grow;
    if (unseen(W, H, px, py, 0)) continue;
    c.globalAlpha = s.alpha * seen; c.fillStyle = s.color; c.fillRect(px - w / 2, py - w / 2, w, w);
  }
  c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
}
