// force.js — 無形的力. 它本身不畫出來, 只看得到被它帶動的塵埃, 彎曲的星光與接合的火花.
import { TAU, ease, mix, seeded } from './math.js';
import { IGNITE, PIECE_LIST, RELEASE, pose } from './timeline.js';

const rnd = seeded(7);
const MOTES = Array.from({ length: 46 }, () => ({ at: rnd(), bow: (rnd() - 0.5) * 2, width: 0.7 + rnd() * 1.1, speed: 0.35 + rnd() * 0.3 }));

// 正在受力的位置與強度, 星空用它來彎曲星光.
export function pulls(t) {
  const list = [];
  for (const p of PIECE_LIST) {
    const s = pose(p.id, t);
    if (s.pull > 0) list.push({ x: p.pivot[0] + s.dx, y: p.pivot[1] + s.dy, k: s.pull });
  }
  const up = ease((t - RELEASE) / 0.8) * (1 - ease((t - IGNITE) / 0.6));
  if (up > 0) list.push({ x: 0, y: -280, k: up });
  return list;
}

function drawMotes(c, t, p, s) {
  const x = p.pivot[0] + s.dx, y = p.pivot[1] + s.dy;
  const vx = p.seal[0] - x, vy = p.seal[1] - y, len = Math.hypot(vx, vy) || 1;
  const at = (q, m) => {                            // 沿著磁力線般的弧, 從艙段流向接合點
    const side = Math.sin(q * Math.PI) * m.bow * (40 + len * 0.16), along = mix(-0.15, 1, q);
    return [x + vx * along - vy / len * side, y + vy * along + vx / len * side];
  };
  const dash = Math.min(0.035, 7 / len);
  c.strokeStyle = '#cfeaff';
  for (const m of MOTES) {
    const q = (m.at + t * m.speed) % 1;
    c.globalAlpha = Math.sin(q * Math.PI) * s.pull * 0.8; c.lineWidth = m.width;
    c.beginPath(); c.moveTo(...at(q, m)); c.lineTo(...at(Math.max(0, q - dash), m)); c.stroke();
  }
}
function drawSpark(c, p, k) {
  c.globalAlpha = (1 - k) * 0.95; c.strokeStyle = '#ffe2a0'; c.lineWidth = 1.3 * (1 - k) + 0.3;
  for (let i = 0; i < 14; i++) {
    const a = i / 14 * TAU + p.dock, r = 8 + (22 + (i % 3) * 9) * ease(Math.sqrt(k)), e = r + 9 * (1 - k);
    c.beginPath(); c.moveTo(p.seal[0] + Math.cos(a) * r, p.seal[1] + Math.sin(a) * r);
    c.lineTo(p.seal[0] + Math.cos(a) * e, p.seal[1] + Math.sin(a) * e); c.stroke();
  }
}
export function drawForce(c, t) {
  c.lineCap = 'round';
  for (const p of PIECE_LIST) {
    const s = pose(p.id, t), since = (t - p.dock) / 0.7;
    if (s.pull > 0) drawMotes(c, t, p, s);
    if (since > 0 && since < 1) drawSpark(c, p, since);
  }
  c.globalAlpha = 1;
}

// 接合瞬間整座太空站輕輕一震.
export function recoil(t) {
  let x = 0, y = 0;
  for (const p of PIECE_LIST) {
    const s = t - p.dock;
    if (s <= 0 || s > 1.2) continue;
    const a = -Math.exp(-s * 5) * Math.cos(s * 26) * 0.05;
    x += p.gap[0] * a; y += p.gap[1] * a;
  }
  return { x, y };
}
