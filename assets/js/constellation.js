// 星图的指针、弹簧运动与绘制。声音由 createPiano 管理。
function initConstellation() {
  var sky = document.getElementById('sky');
  if (!sky) return;
  var cv = sky.querySelector('canvas'), ctx = cv.getContext('2d');
  const projectMap = JSON.parse(document.getElementById('stars-data').textContent);
  if (!ctx) return;
  // 北斗七星（按真实星图的相对位置）：天枢 天璇 天玑 天权 玉衡 开阳 瑶光；再沿天璇→天枢的指极线找到北极星
  let homes, edges, pointer, groups, mizar;
  let W = 0, H = 0, dpr = 1, compact = false;
  var pluck = createPiano(sky);
  const stars = [];
  function showMap(map) {
    homes = map.stars.map(d => [d.x, d.y]);
    edges = map.edges;
    pointer = map.pointer || [];
    groups = map.groups;
    mizar = map.stars.findIndex(d => d.star_en === 'Mizar');
    stars.length = 0;
    map.stars.forEach((d, i) => {
      const age = Date.now() - Date.parse(d.recent);
      const pulse = !motion.matches && age >= 0 && age < 7 * 86400000 ? 1 : 0;
      const r = d.unlit ? 3 + (3.8 - d.mag) * 1.8 : 4 + (3.6 - d.mag) * 4.2;
      stars.push({ d, i, x: 0, y: 0, vx: 0, vy: 0, r, ph: Math.random() * 6.28, pulse });
    });
    W = 0;
    resize();
  }
  var dust = [];
  for (var k = 0; k < 90; k++) dust.push({ x: Math.random(), y: Math.random(), r: Math.random() * 1.3 + .3, z: Math.random() * .8 + .2, ph: Math.random() * 6.28 });
  var shoot = null, nextShoot = performance.now() + 4000;

  function home(s, t) {
    var h = homes[s.i];
    const drift = compact ? 3 : 8;
    return [h[0] * W + Math.sin(t / 2300 + s.ph) * drift,
            h[1] * H + Math.cos(t / 2900 + s.ph) * drift];
  }
  function resize() {
    var r = cv.getBoundingClientRect();
    dpr = Math.min(2, window.devicePixelRatio || 1);
    if (W === r.width && H === r.height && cv.width === Math.round(W * dpr)) return;
    W = r.width; H = r.height;
    compact = W < 515;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    stars.forEach(function (s) {
      [s.x, s.y] = home(s, motion.matches ? 0 : performance.now());
      s.vx = s.vy = 0;
    });
  }

  function css(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
  let col;
  function colors() {
    const light = document.documentElement.dataset.theme === 'light';
    if (col && col.light === light) return col;
    col = { paper: css('--paper') || '#efebe1', line: css('--line') || '#2b3146', dim: css('--dim') || '#767c93', panel: css('--panel') || '#181c2a', light };
    return col;
  }
  function rgba(hex, a) {
    var m = hex.replace('#', ''); if (m.length === 3) m = m.split('').map(function (c) { return c + c; }).join('');
    var n = parseInt(m, 16); return 'rgba(' + (n >> 16 & 255) + ',' + (n >> 8 & 255) + ',' + (n & 255) + ',' + a + ')';
  }

  function step(t, reduce) {
    const { mouse, grab } = controls;
    const selected = controls.active();
    if (reduce) { t = 0; shoot = null; }
    var c = colors(), lang = document.documentElement.getAttribute('data-lang') === 'zh' ? 'zh' : 'en';
    // 物理
    stars.forEach(function (s, i) {
      if (grab && grab.i === i) return;
      var h = home(s, t);
      if (reduce) {
        s.x = h[0]; s.y = h[1];
        s.vx = s.vy = s.pulse = 0;
        return;
      }
      var ax = (h[0] - s.x) * 0.012, ay = (h[1] - s.y) * 0.012;
      if (mouse.in && !grab) {
        var dx = mouse.x - s.x, dy = mouse.y - s.y, d = Math.sqrt(dx * dx + dy * dy);
        if (d < 160 && d > 1) { var f = (1 - d / 160) * 0.9; ax += dx / d * f; ay += dy / d * f; }
      }
      s.vx = (s.vx + ax) * 0.92; s.vy = (s.vy + ay) * 0.92;
      s.x += s.vx; s.y += s.vy;
      s.x = Math.max(12, Math.min(W - 12, s.x)); s.y = Math.max(12, Math.min(H - 12, s.y));
      s.pulse *= 0.94;
    });
    // 绘制
    ctx.clearRect(0, 0, W, H);
    var px = mouse.in ? (mouse.x / W - .5) : 0, py = mouse.in ? (mouse.y / H - .5) : 0;
    // 星图坐标线：几条淡淡的赤纬弧线和赤经线
    ctx.strokeStyle = c.light ? 'rgba(80,64,40,.10)' : 'rgba(214,220,240,.07)'; ctx.lineWidth = 1;
    for (var q = 1; q <= 3; q++) { ctx.beginPath(); ctx.arc(W * 0.5 - px * 6, H * 2.4 - py * 6, H * (1.6 + q * 0.42), Math.PI * 1.15, Math.PI * 1.85); ctx.stroke(); }
    for (var m = -2; m <= 2; m++) { ctx.beginPath(); ctx.moveTo(W * 0.5 - px * 6, H * 2.4); ctx.lineTo(W * (0.5 + m * 0.22) - px * 6, -10); ctx.stroke(); }
    dust.forEach(function (p) {
      var a = (0.25 + 0.5 * (0.5 + 0.5 * Math.sin(t / 900 * p.z + p.ph))) * (c.light ? .55 : 1);
      ctx.fillStyle = c.light ? 'rgba(80,64,40,' + (a * .6) + ')' : 'rgba(239,235,225,' + a * .7 + ')';
      ctx.beginPath(); ctx.arc(p.x * W - px * 18 * p.z, p.y * H - py * 14 * p.z, p.r, 0, 6.283); ctx.fill();
    });
    // 流星
    if (!reduce && t > nextShoot && !shoot) { shoot = { x: W * (0.3 + Math.random() * .6), y: -10, t: t }; nextShoot = t + 7000 + Math.random() * 7000; }
    if (shoot) {
      var k = (t - shoot.t) / 900;
      if (k > 1) shoot = null; else {
        var sx = shoot.x - k * 240, sy = shoot.y + k * 160, g = ctx.createLinearGradient(sx, sy, sx + 70, sy - 46);
        g.addColorStop(0, rgba('#ffffff', c.light ? .5 : .9 * (1 - k))); g.addColorStop(1, rgba('#ffffff', 0));
        ctx.strokeStyle = g; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(sx + 70, sy - 46); ctx.stroke();
      }
    }
    // 指极线：天璇→天枢延长到北极星（淡淡的点线）
    pointer.forEach(function (e) {
      var a = stars[e[0]], b = stars[e[1]];
      ctx.strokeStyle = c.light ? 'rgba(80,64,40,.22)' : 'rgba(239,235,225,.18)'; ctx.lineWidth = 1; ctx.setLineDash([1.5, 5]);
      ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
    });
    ctx.setLineDash([]);
    // 星座名
    ctx.font = '500 9px "Cascadia Mono", Consolas, monospace';
    ctx.fillStyle = c.light ? 'rgba(80,64,40,.66)' : 'rgba(214,220,240,.58)';
    groups.forEach(function (g) {
      const [gx, gy] = compact && g.compact ? g.compact : [g.x, g.y];
      const x = Math.max(5, Math.min(gx * W - px * 4, W - ctx.measureText(g[lang]).width - 5));
      ctx.fillText(g[lang], x, Math.max(11, gy * H - py * 4), W - 10);
    });
    // 连线：拉得越长越亮
    edges.forEach(function (e) {
      var a = stars[e[0]], b = stars[e[1]], ha = homes[e[0]], hb = homes[e[1]];
      var d = Math.hypot(a.x - b.x, a.y - b.y), d0 = Math.hypot((ha[0] - hb[0]) * W, (ha[1] - hb[1]) * H);
      var stretch = Math.max(0, Math.min(1, (d - d0) / 120));
      var g = ctx.createLinearGradient(a.x, a.y, b.x, b.y);
      var la = (a.d.unlit ? .24 : .35) + stretch * .5, lb = (b.d.unlit ? .24 : .35) + stretch * .5;
      g.addColorStop(0, rgba(a.d.color, la)); g.addColorStop(1, rgba(b.d.color, lb));
      ctx.strokeStyle = g; ctx.lineWidth = 1.2 + stretch * 1.6;
      ctx.setLineDash(stretch > .05 ? [] : [4, 5]);
      ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
    });
    ctx.setLineDash([]);
    // 星星：星图式四角星芒，大小按星等
    function spark(x, y, R, rot) {
      ctx.beginPath();
      for (var q = 0; q < 8; q++) {
        var ang = rot + q * Math.PI / 4, rr = q % 2 === 0 ? R : R * 0.26;
        ctx.lineTo(x + Math.cos(ang) * rr, y + Math.sin(ang) * rr);
      }
      ctx.closePath();
    }
    stars.forEach(function (s, i) {
      var on = i === selected;
      ctx.globalAlpha = s.d.unlit && !on ? .72 : 1;
      var tw = 0.5 + 0.5 * Math.sin(t / 700 + s.ph);
      var R = (s.r * (on ? 1.35 : 1) + s.pulse * 6) * (compact ? 0.72 : 1);
      var gl = ctx.createRadialGradient(s.x, s.y, 0, s.x, s.y, R * 3.2);
      gl.addColorStop(0, rgba(s.d.color, on ? .45 : .22 + tw * .1)); gl.addColorStop(1, rgba(s.d.color, 0));
      ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(s.x, s.y, R * 3.2, 0, 6.283); ctx.fill();
      var len = R * (2.1 + tw * .35);
      ctx.fillStyle = s.d.color; spark(s.x, s.y, len, -Math.PI / 2); ctx.fill();               // 长星芒（上下左右）
      var ga = ctx.globalAlpha; ctx.globalAlpha = ga * .55; spark(s.x, s.y, len * .55, -Math.PI / 4); ctx.fill(); ctx.globalAlpha = ga; // 短星芒（斜向）
      ctx.fillStyle = rgba('#ffffff', .95); ctx.beginPath(); ctx.arc(s.x, s.y, Math.max(1.6, R * .34), 0, 6.283); ctx.fill();
      if (s.pulse > .05) { ctx.strokeStyle = rgba(s.d.color, s.pulse); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(s.x, s.y, R + (1 - s.pulse) * 26, 0, 6.283); ctx.stroke(); }
      // 小字星名（像星图上的标注）
      ctx.font = '500 9.5px "Cascadia Mono", Consolas, monospace';
      ctx.fillStyle = on ? s.d.color : c.dim;
      // 在窄屏上保留两颗指向星的标注，其余星名仍可通过点击或键盘查看。
      const landmark = ['Polaris', 'Dubhe', 'DolphinScheduler', 'MSIME', 'Paddle', 'SEU'].includes(s.d.star_en);
      if (on || (!s.d.unlit && (!compact || landmark))) {
        const label = compact && s.d.star_en === 'DolphinScheduler' && !on
          ? 'DS' : s.d['star_' + lang].toUpperCase();
        const width = ctx.measureText(label).width;
        let x = s.x + len * .6 + 4;
        if (x + width > W - 4) x = s.x - len * .6 - width - 4;
        ctx.fillText(label, Math.max(4, x), Math.min(H - 5, s.y + len * .6 + 10));
      }
      ctx.globalAlpha = 1;
    });
    // 开阳旁边的辅星 Alcor
    if (mizar >= 0) {
      const mz = stars[mizar];
      ctx.fillStyle = c.light ? 'rgba(80,64,40,.55)' : 'rgba(239,235,225,.75)';
      spark(mz.x + 13, mz.y - 9, 4.2, -Math.PI / 2); ctx.fill();
    }
    // 标签
    var li = selected;
    if (li >= 0) {
      var s = stars[li], name = s.d[lang], cat = (lang === 'zh' ? s.d.star_zh + ' · ' + s.d.czh : s.d.star_en + ' · ' + s.d.cen), sub = !s.d.href ? (lang === 'zh' ? '这里会是下一个项目' : 'A future project goes here') : (controls.touch ? (lang === 'zh' ? '再点一下进入 →' : 'Tap again to open →') : (lang === 'zh' ? '双击进入 →' : 'Double-click to open →'));
      if (controls.keyboard && s.d.href) sub = lang === 'zh' ? '回车进入 →' : 'Enter to open →';
      ctx.font = '400 17px Georgia, "Noto Serif SC", serif'; var w1 = ctx.measureText(name).width;
      ctx.font = '500 10px "Cascadia Mono", Consolas, monospace'; var w2 = ctx.measureText(cat.toUpperCase()).width, w3 = ctx.measureText(sub).width;
      var bw = Math.min(W - 12, Math.max(w1, w2, w3) + 24), bh = 64, bx = s.x + 18, by = s.y - bh - 10;
      if (bx + bw > W - 6) bx = s.x - bw - 18; if (by < 6) by = s.y + 18;
      bx = Math.max(6, Math.min(W - bw - 6, bx));
      by = Math.max(6, Math.min(H - bh - 6, by));
      ctx.fillStyle = c.light ? 'rgba(255,255,255,.94)' : 'rgba(24,28,42,.92)';
      ctx.strokeStyle = rgba(s.d.color, .7); ctx.lineWidth = 1;
      if (ctx.roundRect) { ctx.beginPath(); ctx.roundRect(bx, by, bw, bh, 9); ctx.fill(); ctx.stroke(); } else { ctx.fillRect(bx, by, bw, bh); ctx.strokeRect(bx, by, bw, bh); }
      ctx.fillStyle = c.paper; ctx.font = '400 17px Georgia, "Noto Serif SC", serif'; ctx.fillText(name, bx + 12, by + 24, bw - 24);
      ctx.fillStyle = s.d.color; ctx.font = '500 10px "Cascadia Mono", Consolas, monospace'; ctx.fillText(cat.toUpperCase(), bx + 12, by + 40, bw - 24);
      ctx.fillStyle = c.dim; ctx.fillText(sub, bx + 12, by + 55, bw - 24);
    }
  }
  showMap(projectMap);
  window.addEventListener('resize', resize);
  const redraw = animateWhenVisible(sky, step);
  const controls = bindStarControls(sky, stars, pluck, redraw);
  const picker = sky.querySelector('.map-switch');
  if (!projectMap.community.stars.length) return;
  picker.hidden = false;
  const labels = { zh: cv.dataset.labelZh, en: cv.dataset.labelEn };
  picker.addEventListener('click', event => {
    const button = event.target.closest('[data-map]');
    if (!button || controls.grab || button.getAttribute('aria-pressed') === 'true') return;
    const community = button.dataset.map === 'community';
    picker.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    cv.dataset.labelZh = community ? labels.zh.replace('项目星图', '开源星图') : labels.zh;
    cv.dataset.labelEn = community ? labels.en.replace('Project stars', 'Open source stars') : labels.en;
    cv.setAttribute('aria-label', document.documentElement.dataset.lang === 'zh' ? cv.dataset.labelZh : cv.dataset.labelEn);
    controls.reset();
    showMap(community ? projectMap.community : projectMap);
    redraw();
  });
}
