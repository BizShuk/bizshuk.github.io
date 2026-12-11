// station.js — 太空站與火箭的造型. 原點是核心艙中心, 太陽在左上方.
import { TAU, clamp, ease, mix } from './math.js';
import { COMPLETE, dockTime, pose } from './timeline.js';

const HULL = ['#c3c7dc', '#fffdf6', '#dcdde6', '#8188b2', '#434a7d'];
const FOIL = ['#b9792c', '#ffe2a0', '#dda548', '#96602b', '#533521'];
const DARK = ['#6a7099', '#a9aecb', '#747aa3', '#3f4573', '#272b55'];
const STOPS = [0, 0.22, 0.5, 0.8, 1];
const RUST = '#c8553d', SEAM = 'rgba(38,44,96,.32)', NAVY = '#1d2350', LAMP = '#ffd884';

function shade(c, x0, y0, x1, y1, colors = HULL) {
  const g = c.createLinearGradient(x0, y0, x1, y1);
  STOPS.forEach((s, i) => g.addColorStop(s, colors[i]));
  return g;
}
// 圓筒: axis 是筒身方向, 明暗橫跨筒身.
function tube(c, x, y, w, h, axis, colors) {
  c.fillStyle = axis === 'v' ? shade(c, x, 0, x + w, 0, colors) : shade(c, 0, y, 0, y + h, colors);
  c.beginPath(); c.roundRect(x, y, w, h, 2); c.fill();
}
function trace(c, pts) {
  c.beginPath(); pts.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
}
function line(c, color, width, ...pts) { c.strokeStyle = color; c.lineWidth = width; trace(c, pts); c.stroke(); }
function poly(c, fill, ...pts) { c.fillStyle = fill; trace(c, pts); c.closePath(); c.fill(); }
function disc(c, fill, x, y, r) { c.fillStyle = fill; c.beginPath(); c.arc(x, y, r, 0, TAU); c.fill(); }

// 完工後窗戶一扇一扇亮起來.
const lamp = (t, order) => ease((t - COMPLETE + 3 - order * 0.12) / 0.5);
function pane(c, x, y, w, h, lit) {
  c.fillStyle = '#4a5078'; c.beginPath(); c.roundRect(x - 1.2, y - 1.2, w + 2.4, h + 2.4, 2.6); c.fill();
  c.fillStyle = NAVY; c.beginPath(); c.roundRect(x, y, w, h, 2); c.fill();
  c.globalAlpha = lit; c.fillStyle = LAMP; c.fill(); c.globalAlpha = 1;
  c.fillStyle = 'rgba(255,255,255,.35)'; c.fillRect(x + 1, y + 1, w * 0.3, 1);
}
function porthole(c, x, y, r, rim, lit) {
  disc(c, rim, x, y, r * 1.35); disc(c, NAVY, x, y, r);
  c.globalAlpha = lit; disc(c, LAMP, x, y, r); c.globalAlpha = 1;
  c.strokeStyle = 'rgba(255,255,255,.65)'; c.lineWidth = 1.2; c.beginPath(); c.arc(x, y, r * 0.7, 3.4, 4.6); c.stroke();
}

function hub(c, t) {
  tube(c, -36, -13, 72, 26, 'h', DARK);
  tube(c, -30, -42, 60, 84, 'v');
  tube(c, -31, -42, 62, 9, 'v', FOIL); tube(c, -31, 33, 62, 9, 'v', FOIL);
  line(c, SEAM, 0.7, [-30, -22], [30, -22]); line(c, SEAM, 0.7, [-30, 22], [30, 22]);
  line(c, RUST, 1.2, [-24, 28], [24, 28]);
  c.fillStyle = SEAM; for (const x of [-20, -8, 4, 16]) c.fillRect(x, -30, 6, 4);
  porthole(c, 0, 0, 9.5, '#5a6088', lamp(t, 0));
}

function lab(c, t, side) {
  c.save(); c.scale(side, 1);                       // 以右側為準, 左側鏡像
  tube(c, 36, -13, 8, 26, 'h', DARK);
  poly(c, shade(c, 0, -20, 0, 20), [140, -20], [152, -11], [152, 11], [140, 20]);
  tube(c, 152, -8, 4, 16, 'h', FOIL);
  tube(c, 42, -23, 102, 46, 'h');
  tube(c, 42, -24, 6, 48, 'h', FOIL); tube(c, 137, -24, 5, 48, 'h', FOIL);
  for (const x of [70, 93, 116]) line(c, SEAM, 0.7, [x, -23], [x, 23]);
  line(c, SEAM, 0.5, [48, 13], [137, 13]);
  line(c, RUST, 0.9, [56, -17], [56, -20], [128, -20], [128, -17]);   // 扶手
  for (let i = 0; i < 4; i++) pane(c, 54 + i * 22.5, -10, 8, 8, lamp(t, 2 + i));
  c.restore();
  if (side < 0) {
    c.fillStyle = RUST; c.font = '600 9px "Helvetica Neue", Arial, sans-serif'; c.textAlign = 'center';
    c.fillText('shuks.dev', -93, 10.5);
  } else {
    c.fillStyle = '#3b4488'; for (let i = 0; i < 3; i++) c.fillRect(76 + i * 12, 4, 8, 5);
  }
}

function lower(c, t) {
  tube(c, -17, 42, 34, 8, 'v', DARK);
  poly(c, '#5a6190', [-16, 150], [16, 150], [10, 166], [-10, 166]);
  for (let i = 0; i < 3; i++) pane(c, -9 + i * 6.6, 154, 4.6, 8, lamp(t, 8 + i));
  tube(c, -24, 48, 48, 104, 'v');
  tube(c, -25, 48, 50, 6, 'v', FOIL); tube(c, -25, 146, 50, 7, 'v', FOIL);
  for (const y of [68, 86]) line(c, SEAM, 0.7, [-24, y], [24, y]);
  for (let i = 0; i < 3; i++) pane(c, -15 + i * 12, 58, 6, 6, lamp(t, 6 + i));
  tube(c, -26, 106, 52, 24, 'v', DARK);             // 旋轉環的軸座
  line(c, RUST, 1, [-18, 76], [18, 76]);
}

function truss(c) {
  for (const x of [-110, 110]) {                    // 散熱板
    tube(c, x - 14, -136, 28, 66, 'v', ['#dfe2ee', '#fff', '#eef0f6', '#b4bad4', '#8a91b8']);
    for (let y = -128; y < -74; y += 9) line(c, 'rgba(60,70,130,.25)', 0.8, [x - 14, y], [x + 14, y]);
    line(c, '#6a7099', 3, [x, -70], [x, -64]);
  }
  const web = [];
  for (let i = 0; i <= 32; i++) web.push([-188 + i * 11.75, i % 2 ? -45 : -63]);
  line(c, '#7f86ad', 1.6, ...web);
  for (let x = -188; x <= 188; x += 23.5) line(c, '#5d648f', 1.2, [x, -64], [x, -44]);
  tube(c, -190, -67, 380, 4.5, 'h'); tube(c, -190, -46, 380, 4.5, 'h', DARK);
  tube(c, -28, -67, 56, 26, 'h'); tube(c, -28, -67, 5, 26, 'h', FOIL); tube(c, 23, -67, 5, 26, 'h', FOIL);
  for (const x of [-190, 182]) tube(c, x, -68, 8, 28, 'h', FOIL);
}

function tower(c, t) {
  line(c, '#9aa0c4', 2, [16, -104], [36, -114]);    // 通訊天線
  c.save(); c.translate(40, -117); c.rotate(-0.5);
  for (const [fill, x, rx, ry] of [['#7f86ad', 0, 6, 17], ['#f7f5f0', 3, 5, 17], ['#c3c7dc', 4, 3, 13]]) {
    c.fillStyle = fill; c.beginPath(); c.ellipse(x, 0, rx, ry, 0, 0, TAU); c.fill();
  }
  line(c, '#5d648f', 1, [4, -8], [15, 0], [4, 8]); disc(c, RUST, 15, 0, 2);
  c.restore();
  tube(c, -17, -148, 34, 82, 'v');
  tube(c, -18, -74, 36, 8, 'v', FOIL);
  for (const y of [-92, -112, -130]) line(c, SEAM, 0.7, [-17, y], [17, y]);
  pane(c, -10, -107, 7, 9, lamp(t, 11)); pane(c, 3, -107, 7, 9, lamp(t, 12));
  for (let x = -16; x < 16; x += 8) poly(c, RUST, [x, -134], [x + 4, -134], [x + 7, -140], [x + 3, -140]);
  tube(c, -25, -158, 50, 11, 'v', FOIL);
  for (const x of [-25, 20]) tube(c, x, -166, 5, 12, 'v', DARK);
}

const RING = { y: 118, rx: 176, ry: 34 };
function ringSpin(t) {
  const s = Math.max(0, t - dockTime('ringL'));
  return 0.05 * (s - 2 * (1 - Math.exp(-s / 2)));
}
function ringArc(c, t, side, front) {
  const a = (side < 0 ? (front ? 0.25 : 0.5) : (front ? 0 : 0.75)) * TAU, b = a + TAU / 4, w = front ? 25 : 18;
  const arc = (dy, color, width) => {
    c.strokeStyle = color; c.lineWidth = width;
    c.beginPath(); c.ellipse(0, RING.y + dy, RING.rx, RING.ry, 0, a, b); c.stroke();
  };
  c.lineCap = 'butt';
  arc(0, front ? '#3d4478' : '#2b3060', w);
  arc(-1.5, front ? '#8f95ba' : '#474d80', w - 5);
  arc(-3, front ? '#dfe0e8' : '#6a7099', w - 11);
  arc(-w * 0.3, front ? '#fffdf6' : '#9aa0c4', 2.4);
  arc(w * 0.36, RUST, front ? 1.6 : 1);
  const spin = ringSpin(t), h = front ? 6 : 4;
  for (let i = 0; i < 40; i++) {
    const q = (i / 40 + spin) % 1 * TAU;
    if (q < a + 0.02 || q > b - 0.02) continue;
    const s = Math.sin(q), ww = 2 + Math.abs(s) * 6, x = Math.cos(q) * RING.rx - ww / 2, y = RING.y + s * RING.ry - 4.5;
    c.fillStyle = NAVY; c.fillRect(x, y, ww, h);
    c.globalAlpha = lamp(t, 4 + (i % 9)); c.fillStyle = LAMP; c.fillRect(x, y, ww, h); c.globalAlpha = 1;
  }
}
function spokes(c, t, front) {
  const grow = ease((t - dockTime('ringL')) / 0.9);
  if (!grow) return;
  for (let i = 0; i < 4; i++) {
    const q = (i / 4 + ringSpin(t) + 0.07) * TAU;
    if ((Math.sin(q) > 0) !== front) continue;
    const at = (k) => [Math.cos(q) * mix(24, RING.rx - 4, k), RING.y + Math.sin(q) * mix(5, RING.ry - 4, k)];
    line(c, '#3d4478', 7, at(0), at(grow)); line(c, front ? '#c3c7dc' : '#6a7099', 3.4, at(0), at(grow));
  }
}

function solar(c, t, side) {
  const since = t - dockTime(side < 0 ? 'solarL' : 'solarR');
  const h = 122 * mix(0.05, 1, ease((since - 0.3) / 2.4));
  const shine = clamp((since - 0.6) / 3.2) * 1.8 - 0.4;   // 展開時陽光掃過板面
  c.save(); c.translate(side * 190, -54); c.scale(side, 1);
  for (const x of [32, 96]) for (const v of [-1, 1]) {
    const y = v < 0 ? -9 - h : 9;
    const g = c.createLinearGradient(x, y, x + 54, y + h);
    for (const s of [0, 0.25, 0.5, 0.75, 1]) {
      const k = Math.max(0, 1 - Math.abs(s - shine) * 2.6);
      g.addColorStop(s, `rgb(${[mix(40, 190, k), mix(66, 214, k), mix(146, 246, k)].map(Math.round)})`);
    }
    c.fillStyle = g; c.fillRect(x, y, 54, h);
    c.strokeStyle = 'rgba(226,178,96,.55)'; c.lineWidth = 0.6; c.beginPath();
    for (let i = 1; i < 6; i++) { c.moveTo(x + i * 9, y); c.lineTo(x + i * 9, y + h); }
    for (let i = 1; i < 12; i++) { c.moveTo(x, y + i * h / 12); c.lineTo(x + 54, y + i * h / 12); }
    c.stroke();
    line(c, '#e2dfd8', 1.6, [x + 27, y], [x + 27, y + h]);
    tube(c, x - 2, v < 0 ? y - 3 : y + h, 58, 3.5, 'h', FOIL);
    tube(c, x - 2, v < 0 ? -10 : 7, 58, 3.5, 'h', DARK);
  }
  tube(c, 0, -5, 154, 10, 'h'); tube(c, 4, -9, 14, 18, 'h', FOIL);
  c.fillStyle = RUST; c.fillRect(148, -5, 6, 10);
  c.restore();
}

// 火箭原點在引擎底部, 朝上.
export const ROCKET_BASE = -174;
function tint(c, color, ...bands) {                 // 在剛畫好的外形內上色, 保留明暗
  c.save(); c.clip(); c.globalCompositeOperation = 'multiply'; c.fillStyle = color;
  for (const [y, h] of bands) c.fillRect(-40, y, 80, h);
  c.restore();
}
export function stage(c) {
  for (const x of [-12, 0, 12]) {
    poly(c, '#3a4070', [x - 4, -2], [x + 4, -2], [x + 6.5, 14], [x - 6.5, 14]);
    line(c, '#8188b2', 1.2, [x - 6, 13], [x + 6, 13]);
  }
  poly(c, '#a63f2b', [20, -52], [44, -8], [42, 10], [18, -4]);
  poly(c, '#d8674d', [-20, -52], [-44, -8], [-42, 10], [-18, -4]);
  c.fillStyle = shade(c, -25, 0, 25, 0);
  c.beginPath(); c.moveTo(-18, 0); c.quadraticCurveTo(-28, -60, -22, -118); c.lineTo(22, -118); c.quadraticCurveTo(28, -60, 18, 0); c.closePath(); c.fill();
  tint(c, '#dd8470', [-30, 12], [-114, 6]);
  for (const y of [-44, -80]) line(c, SEAM, 0.7, [-23, y], [23, y]);
  c.fillStyle = SEAM; for (const y of [-94, -70]) c.fillRect(-9, y, 18, 3);
  poly(c, '#b54a34', [-3, -58], [3, -58], [4, 8], [-4, 8]);
}
export function nose(c, t) {
  c.fillStyle = shade(c, -25, 0, 25, 0);
  c.beginPath(); c.moveTo(-22, -118); c.bezierCurveTo(-20, -160, -10, -196, 0, -220); c.bezierCurveTo(10, -196, 20, -160, 22, -118); c.closePath(); c.fill();
  tint(c, '#d9694f', [-230, 48]);
  line(c, SEAM, 0.7, [-21, -124], [21, -124]);
  porthole(c, 0, -150, 7, '#b9792c', lamp(t, 10));
}

function place(c, id, t, draw) {
  const p = pose(id, t);
  c.save();
  c.translate(p.pivot[0] + p.dx, p.pivot[1] + p.dy); c.rotate(p.rot); c.translate(-p.pivot[0], -p.pivot[1]);
  draw();
  c.restore();
}

// 由後往前畫; 火箭升空後 withRocket 為 false, 改由 flight.js 畫.
export function drawStation(c, t, withRocket) {
  place(c, 'ringL', t, () => ringArc(c, t, -1, false));
  place(c, 'ringR', t, () => ringArc(c, t, 1, false));
  spokes(c, t, false);
  place(c, 'truss', t, () => truss(c));
  place(c, 'solarL', t, () => solar(c, t, -1));
  place(c, 'solarR', t, () => solar(c, t, 1));
  place(c, 'lower', t, () => lower(c, t));
  place(c, 'labL', t, () => lab(c, t, -1));
  place(c, 'labR', t, () => lab(c, t, 1));
  hub(c, t);
  if (withRocket) {
    place(c, 'stage', t, () => { c.translate(0, ROCKET_BASE); stage(c); });
    place(c, 'nose', t, () => { c.translate(0, ROCKET_BASE); nose(c, t); });
  }
  place(c, 'tower', t, () => tower(c, t));
  spokes(c, t, true);
  place(c, 'ringL', t, () => ringArc(c, t, -1, true));
  place(c, 'ringR', t, () => ringArc(c, t, 1, true));
}
