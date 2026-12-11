// main.js — 首頁動畫的播放與合成. 畫面完全由經過時間 t (秒) 決定, 播放一次後停在銀河.
import { ease, mix, logMix } from './math.js';
import { COMPLETE, END, IGNITE, RELEASE, WARP, camera, lift, roll } from './timeline.js';
import { drawBackdrop, drawEarth, drawGalaxy, drawStars } from './sky.js';
import { ROCKET_BASE, drawStation } from './station.js';
import { drawForce, pulls, recoil } from './force.js';
import { ROCKET_MID, drawRocket, focus, heading, rocketState } from './flight.js';

const canvas = document.getElementById('scene'), c = canvas.getContext('2d'), button = document.getElementById('toggle');
// 減少動態的訪客先看到完工的太空站, 想看再自己按播放.
let still = matchMedia('(prefers-reduced-motion: reduce)').matches;
let W = 0, H = 0, dpr = 1, t = still ? COMPLETE : 0, before = null, playing = false;

function draw() {
  const cam = camera(Math.min(t, IGNITE)), f = focus(W, H);
  const rocketY = ROCKET_BASE + ROCKET_MID - lift(t);
  const chase = ease((t - IGNITE + 0.8) / 1.4);     // 點火前後鏡頭改為緊跟火箭, 同時一路拉遠
  const far = Math.min(W / 420, H / 400) * Math.exp(-0.62 * Math.max(0, t - IGNITE));
  const scale = logMix(Math.min(W / cam.w, H / cam.h), far, chase);
  const rumble = ease((t - IGNITE) / 0.4) * (1 - ease((t - IGNITE - 2.5) / 2)) * H * 0.003;
  const ox = f.x - mix(cam.x, 0, chase) * scale + Math.sin(t * 71) * rumble;
  const oy = f.y - mix(cam.y, rocketY, chase) * scale + Math.cos(t * 83) * rumble;

  c.setTransform(dpr, 0, 0, dpr, 0, 0);
  c.translate(f.x, f.y); c.rotate(roll(t)); c.translate(-f.x, -f.y);   // 整個畫面繞著焦點翻滾
  drawBackdrop(c, W, H, t);
  const lenses = pulls(t).map((p) => ({ x: ox + p.x * scale, y: oy + p.y * scale, e: 85 * p.k }));
  drawStars(c, W, H, t, cam, heading(W, H, t), lenses);
  drawGalaxy(c, W, H, t);
  drawEarth(c, W, H, t, cam);
  if (t < WARP) {
    const jolt = recoil(t);
    c.save();
    c.translate(ox + jolt.x * scale, oy + jolt.y * scale); c.scale(scale, scale);
    drawForce(c, t);
    drawStation(c, t, t < RELEASE);
    c.restore();
  }
  if (t >= RELEASE) {
    const r = rocketState(W, H, t, scale);
    drawRocket(c, W, H, t, chase < 1 ? { ...r, x: ox, y: oy + rocketY * scale, size: scale } : r);
  }
}

function label() { button.textContent = playing ? '暫停動畫' : t >= END ? '重新播放' : '播放動畫'; }
function frame(now) {
  if (!playing) return;
  // 分頁切到背景時 rAF 會停, 回來後從原處繼續.
  if (before !== null) t = Math.min(END, t + Math.min(0.1, (now - before) / 1000));
  before = now;
  draw();
  if (t >= END) { playing = false; label(); return; }
  requestAnimationFrame(frame);
}
function play() { playing = true; before = null; label(); requestAnimationFrame(frame); }

function resize() {
  dpr = Math.min(2, devicePixelRatio || 1);
  W = canvas.clientWidth; H = canvas.clientHeight;
  canvas.width = W * dpr; canvas.height = H * dpr;
  draw();
}

button.addEventListener('click', () => {
  if (playing) { playing = false; label(); return; }
  if (still || t >= END) t = 0;
  still = false;
  play();
});
addEventListener('resize', resize);
resize();
if (still) label(); else play();
