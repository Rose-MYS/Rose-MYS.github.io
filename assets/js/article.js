// 训练过程：滚到可见时播放图表/时间线动画；对比滑块
function initTraining() {
  var els = document.querySelectorAll('.tl-chart, .tl-item');
  if (els.length) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
      }, { threshold: 0.25 });
      els.forEach(function (el) { io.observe(el); });
    } else els.forEach(function (el) { el.classList.add('in'); });
  }
  document.querySelectorAll('.cmp').forEach(function (c) {
    var r = c.querySelector('.cmp-range');
    if (!r) return;
    var set = function () { c.style.setProperty('--pos', r.value + '%'); };
    r.addEventListener('input', set); set();
  });
}


// 详情页左侧目录：从正文标题生成，滚动时高亮当前小节
function initToc() {
  var toc = document.querySelector('.toc'), prose = document.querySelector('.dlayout .prose');
  if (!toc || !prose) return;
  var hs = prose.querySelectorAll(':scope > h2, :scope > h3.tl-sub');
  if (hs.length < 3) { toc.parentNode.classList.add('notoc'); return; }
  var ol = toc.querySelector('ol'), links = [];
  hs.forEach(function (h, i) {
    if (!h.id) h.id = 'sec-' + (i + 1);
    var li = document.createElement('li'); if (h.tagName === 'H3') li.className = 'sub';
    var a = document.createElement('a'); a.href = '#' + h.id;
    var c = h.cloneNode(true); c.querySelectorAll('small').forEach(function (s) { s.remove(); });
    a.innerHTML = c.innerHTML; li.appendChild(a); ol.appendChild(li); links.push(a);
  });
  var tick = false;
  function spy() {
    tick = false; var cur = 0, y = 120;
    hs.forEach(function (h, i) { if (h.getBoundingClientRect().top < y) cur = i; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) cur = hs.length - 1;
    links.forEach(function (a, i) { a.classList.toggle('on', i === cur); });
  }
  window.addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(spy); } }, { passive: true });
  spy();
}
