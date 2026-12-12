// 形声插画：播放头与线条的真实交点（圆点跟着曲线走），扫过和弦竖线时竖线亮起
var ssCache = new WeakMap();
function updateShapeSound(root, phase) {
  if (!root) return;
  var head = root.querySelector('.ss-head');
  if (!head) return;
  var data = ssCache.get(root);
  if (!data) {
    data = { lines: [], chords: root.querySelectorAll('.ss-chord'), hits: root.querySelectorAll('.ss-hit') };
    root.querySelectorAll('.ss-line').forEach(function (p) {
      var len = p.getTotalLength(), pts = [], N = 160;
      for (var i = 0; i <= N; i++) { var q = p.getPointAtLength(len * i / N); pts.push([q.x, q.y]); }
      data.lines.push(pts);
    });
    ssCache.set(root, data);
  }
  var X = phase * 340 - 170, k = 0;
  data.lines.forEach(function (pts) {
    for (var i = 1; i < pts.length && k < data.hits.length; i++) {
      var a = pts[i - 1], b = pts[i];
      if ((a[0] - X) * (b[0] - X) <= 0 && a[0] !== b[0]) {
        var t = (X - a[0]) / (b[0] - a[0]);
        var h = data.hits[k++];
        h.setAttribute('cx', X.toFixed(1));
        h.setAttribute('cy', (a[1] + (b[1] - a[1]) * t).toFixed(1));
        h.style.display = '';
        break;
      }
    }
  });
  for (; k < data.hits.length; k++) data.hits[k].style.display = 'none';
  data.chords.forEach(function (c) {
    var on = Math.abs(X - parseFloat(c.getAttribute('data-x'))) < 7;
    c.style.strokeWidth = on ? '10' : '';
    c.style.stroke = on ? '#a6cf5a' : '';
  });
}

// 插画里的数字跟着 --phase 变化（如用量面板 42.1M → 92.0M）
function updateCounts(root, p) {
  if (!root) return;
  var cs = root.querySelectorAll('.count');
  for (var i = 0; i < cs.length; i++) {
    var c = cs[i], a = parseFloat(c.getAttribute('data-from')), b = parseFloat(c.getAttribute('data-to'));
    var dec = c.hasAttribute('data-dec') ? +c.getAttribute('data-dec') : 1;
    var v = (a + (b - a) * p).toFixed(dec) + (c.getAttribute('data-unit') || '');
    if (c.textContent !== v) c.textContent = v;
  }
}

// 项目页大图、项目目录卡片：插画零件跟着页面滚动位置动
function initScrollArt() {
  var els = document.querySelectorAll('.dh-art, .pcard-art');
  if (!els.length) return;
  var ticking = false;
  function update() {
    ticking = false;
    var vh = window.innerHeight;
    // Read geometry before applying SVG updates. Ignore cards outside the viewport.
    const visible = Array.from(els, el => [el, el.getBoundingClientRect()]);
    visible.forEach(function ([el, r]) {
      if (r.bottom <= 0 || r.top >= vh) return;
      var p = (vh - r.top) / (vh + r.height);
      if (el.classList.contains('dh-art')) p = Math.min(1, window.scrollY / Math.max(1, r.height + 160)); // 顶部大图：从页面顶端开始算
      p = motion.matches ? 0.5 : Math.min(1, Math.max(0, p));
      if (el.style.getPropertyValue('--phase') === p.toFixed(4)) return;
      el.style.setProperty('--phase', p.toFixed(4));
      updateShapeSound(el.querySelector('.art'), p);
      updateCounts(el, p);
    });
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  window.addEventListener('resize', update);
  document.addEventListener('sitechange', update);
  if (motion.addEventListener) motion.addEventListener('change', update);
  update();
}
