// build.js — 首頁動畫. 畫面完全由經過時間 t (秒) 決定, 播放一次後停在完工的樣子.
(function () {
  'use strict';
  var FLOORS = 10, FLOOR_H = 30, GROUND = 440;
  var CYCLE = 5;                       // 每層: 吊起, 平移, 放下, 空鉤返回
  var LIGHTS = 6;                      // 完工後逐戶亮燈
  var END = FLOORS * CYCLE + LIGHTS;
  var PICK_X = 322, DROP_X = 200, HIGH_Y = 80, SLING = 14;
  // 清晨, 白天, 黃昏, 夜晚: [天頂, 地平線]
  var SKY = [[[126, 156, 196], [247, 205, 178]], [[108, 172, 222], [214, 234, 244]],
             [[92, 84, 140], [244, 150, 104]], [[16, 24, 52], [48, 58, 98]]];
  var SVG = 'http://www.w3.org/2000/svg';
  var $ = function (id) { return document.getElementById(id); };

  var i, floors = [], panes = [], stars = $('stars');
  for (i = 0; i < FLOORS; i++) {
    var f = $('floor').cloneNode(true);
    f.removeAttribute('id');
    f.setAttribute('transform', 'translate(' + DROP_X + ',' + (GROUND - (i + 1) * FLOOR_H) + ')');
    $('building').appendChild(f);
    floors.push(f);
    panes = panes.concat([].slice.call(f.querySelectorAll('.panes rect')));
  }
  for (i = 0; i < 120; i++) {
    var s = document.createElementNS(SVG, 'circle');
    s.setAttribute('cx', (i * 137.5) % 1620 - 600);
    s.setAttribute('cy', (i * 61.8) % 300 - 60);
    s.setAttribute('r', i % 4 ? 0.7 : 1.2);
    stars.appendChild(s);
  }
  var d = '';
  for (i = 56; i < GROUND; i += 24) d += 'M94 ' + i + 'L106 ' + (i + 12) + 'L94 ' + (i + 24);
  for (i = 112; i < 376; i += 24) d += 'M' + i + ' 56L' + (i + 12) + ' 48L' + (i + 24) + ' 56';
  $('lattice').setAttribute('d', d);

  function clamp(v) { return Math.max(0, Math.min(1, v)); }
  function ease(v) { v = clamp(v); return v * v * (3 - 2 * v); }
  function mix(a, b, k) { return a + (b - a) * k; }

  function draw(t) {
    var n = Math.min(FLOORS, Math.floor(t / CYCLE));
    var p = n < FLOORS ? t / CYCLE - n : 1;
    var pickY = GROUND - FLOOR_H - SLING;
    var dropY = GROUND - (n + 1) * FLOOR_H - SLING;
    var x, y, carrying = n < FLOORS && p < 0.75;

    if (n === FLOORS) { x = PICK_X; y = HIGH_Y; }
    else if (p < 0.3) { x = PICK_X; y = mix(pickY, HIGH_Y, ease(p / 0.3)); }
    else if (p < 0.5) { x = mix(PICK_X, DROP_X, ease((p - 0.3) / 0.2)); y = HIGH_Y; }
    else if (p < 0.75) { x = DROP_X; y = mix(HIGH_Y, dropY, ease((p - 0.5) / 0.25)); }
    else {
      var last = n === FLOORS - 1;     // 最後一趟不再下去取料
      x = mix(DROP_X, PICK_X, ease((p - 0.83) / 0.09));
      y = p < 0.83 ? mix(dropY, HIGH_Y, ease((p - 0.75) / 0.08))
                   : mix(HIGH_Y, last ? HIGH_Y : pickY, ease((p - 0.92) / 0.08));
    }

    floors.forEach(function (el, k) {
      el.style.display = k < n || (k === n && !carrying) ? '' : 'none';
    });
    $('load').setAttribute('transform', 'translate(' + x + ',0)');
    $('cable').setAttribute('y2', y);
    $('hook').setAttribute('transform', 'translate(0,' + y + ')');
    $('cargo').style.display = $('sling').style.display = carrying ? '' : 'none';

    var day = clamp(t / (FLOORS * CYCLE)) * (SKY.length - 1);
    var a = Math.min(SKY.length - 2, Math.floor(day)), k = day - a;
    var rgb = [0, 1].map(function (j) {
      return 'rgb(' + SKY[a][j].map(function (c, m) { return Math.round(mix(c, SKY[a + 1][j][m], k)); }) + ')';
    });
    document.body.style.background = 'linear-gradient(' + rgb[0] + ',' + rgb[1] + ')';
    stars.style.opacity = clamp(day - 2);
    $('load').style.color = day < 1.8 ? '#3a3630' : '#d9d2c5';   // 吊索在夜空要看得見

    var lit = clamp((t - FLOORS * CYCLE) / LIGHTS) * panes.length;
    panes.forEach(function (el, m) {
      // 7 與總窗數 50 互質, 所以亮燈順序看起來是散的; 每 6 戶留 1 戶不開燈.
      var order = (m * 7) % panes.length;
      el.style.fill = order < lit && order % 6 ? '#ffd479' : '#5f7386';
    });
  }

  var button = $('toggle'), t = 0, before = null, playing = false;
  function label() { button.textContent = playing ? '暫停動畫' : t >= END ? '重新播放' : '播放動畫'; }
  function frame(now) {
    if (!playing) return;
    // 分頁切到背景時 rAF 會停, 回來後從原處繼續, 不跳過中間的樓層.
    if (before !== null) t = Math.min(END, t + Math.min(0.1, (now - before) / 1000));
    before = now;
    draw(t);
    if (t >= END) { playing = false; label(); return; }
    requestAnimationFrame(frame);
  }
  function play() { playing = true; before = null; label(); requestAnimationFrame(frame); }

  button.addEventListener('click', function () {
    if (playing) { playing = false; label(); return; }
    if (t >= END) t = 0;
    play();
  });

  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { t = END; draw(t); label(); }
  else { draw(0); play(); }
})();
