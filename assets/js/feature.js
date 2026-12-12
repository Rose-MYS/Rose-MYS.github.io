// 首页精选：一次展示一个项目
// 鼠标放在展示区直接滚动，向下播放，向上倒放。到整个列表的首尾后继续滚动网页。
// 没人操作时自动慢慢播放；也可以点列表、手机左右滑、方向键切换。手机上切换时轻微震动（仅安卓浏览器支持）。
function initFeature() {
  var box = document.getElementById('feature');
  if (!box) return;
  var stage = box.querySelector('.fstage');
  var slides = box.querySelectorAll('.fslide');
  var tabs = box.querySelectorAll('.ftab');
  var cur = box.querySelector('.fcur');
  var n = slides.length, active = 0, phase = 0, target = 0, lastUser = 0, lockUntil = 0, hovering = false;
  const fills = Array.from(tabs, tab => tab.querySelector('.fill'));
  let rendered = -1, progress = -1;
  var AUTO_MS = 7000, IDLE_MS = 4000, PER_PROJECT = 650; // 滚多少像素走完一个项目

  const toggle = box.querySelector('.auto-toggle');
  let paused = false;
  toggle.addEventListener('click', () => {
    paused = !paused;
    toggle.setAttribute('aria-pressed', String(paused));
    if (!paused) lastUser = -IDLE_MS;
  });

  function now() { return performance.now(); }
  function buzz() { try { if (navigator.vibrate) navigator.vibrate(12); } catch (e) {} }

  function switchTo(i, dir, start) {
    i = (i + n) % n;
    if (i === active) return;
    if (slides[active].contains(document.activeElement)) stage.focus({ preventScroll: true });
    slides[i].classList.remove('leaving');
    var prev = slides[active];
    stage.classList.remove('dir-up', 'dir-down');
    stage.classList.add(dir > 0 ? 'dir-down' : 'dir-up');
    prev.classList.add('leaving');
    setTimeout(function () { prev.classList.remove('leaving'); }, 460);
    active = i; phase = target = start;
    for (var k = 0; k < n; k++) {
      var on = k === active;
      slides[k].classList.toggle('is-active', on);
      slides[k].inert = !on;
      tabs[k].tabIndex = on ? 0 : -1;
      slides[k].setAttribute('aria-hidden', on ? 'false' : 'true');
      tabs[k].classList.toggle('is-active', on);
      tabs[k].setAttribute('aria-selected', on ? 'true' : 'false');
    }
    if (cur) cur.textContent = (active + 1 < 10 ? '0' : '') + (active + 1);
    redraw();
    lockUntil = now() + 450;
    var row = box.querySelector('.ftabs');
    if (row && row.scrollWidth > row.clientWidth + 4) {
      try { row.scrollTo({ left: Math.max(0, tabs[active].offsetLeft - 16), behavior: motion.matches ? 'instant' : 'smooth' }); } catch (e) { row.scrollLeft = tabs[active].offsetLeft - 16; }
    }
  }

  function userTouched() { redraw(); lastUser = now(); box.classList.add('used'); }

  function nudge(delta) {          // delta：以"一个项目"为单位的进度变化；返回是否消费了这次滚动
    if (delta > 0 && active === n - 1 && target >= 1) return false;
    if (delta < 0 && active === 0 && target <= 0) return false;
    userTouched();
    if (now() < lockUntil) return true;                 // 刚切换完，吞掉惯性滚动
    target += delta;
    if (target > 1) {
      if (active < n - 1) switchTo(active + 1, 1, 0); else target = 1;
    } else if (target < 0) {
      if (active > 0) switchTo(active - 1, -1, 1); else target = 0;
    }
    return true;
  }

  stage.addEventListener('wheel', function (e) {
    // 让浏览器处理缩放手势。普通滚轮和横向触控板都可以控制进度。
    if (e.ctrlKey || e.metaKey) return;
    var d = Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX;
    if (e.deltaMode === 1) d *= 33; else if (e.deltaMode === 2) d *= 400;
    if (nudge(d / PER_PROJECT)) e.preventDefault();
  }, { passive: false });

  function jump(dir) {
    var next = active + dir;
    userTouched();
    switchTo(next, dir, 0);
  }
  tabs.forEach(function (t, k) {
    t.addEventListener('click', function () { userTouched(); switchTo(k, k > active ? 1 : -1, 0); });
  });

  // 手机/触控笔：左右拖动插画来播放动画，拖过一个项目的长度就切换；上下滑照常滚动页面
  var drag = null, justDragged = false;
  stage.addEventListener('pointerdown', function (e) {
    if (e.pointerType === 'mouse' || toggle.contains(e.target)) return;
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, base: target, on: false };
  });
  stage.addEventListener('pointermove', function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.on) {
      if (Math.abs(dx) < 8 || Math.abs(dx) < Math.abs(dy)) return;
      drag.on = true; userTouched();
      try { stage.setPointerCapture(e.pointerId); } catch (err) {}
    }
    var w = stage.clientWidth || 300;
    var t = drag.base - dx / (w * 0.9);
    lastUser = now();
    if (t > 1) {
      if (active < n - 1) { switchTo(active + 1, 1, 0); buzz(); drag.x = e.clientX; drag.base = 0; t = 0; } else t = 1;
    } else if (t < 0) {
      if (active > 0) { switchTo(active - 1, -1, 1); buzz(); drag.x = e.clientX; drag.base = 1; t = 1; } else t = 0;
    }
    target = t;
    redraw();
  });
  function endDrag(e) {
    if (!drag || (e && e.pointerId !== drag.id)) return;
    if (drag.on) { justDragged = true; setTimeout(function () { justDragged = false; }, 50); }
    drag = null;
  }
  stage.addEventListener('pointerup', endDrag);
  stage.addEventListener('pointercancel', endDrag);
  stage.addEventListener('click', function (e) { if (justDragged) { e.preventDefault(); e.stopPropagation(); } }, true);

  function onKey(e) {
    const onTab = e.currentTarget.classList.contains('ftabs');
    if (e.key === 'ArrowDown' || e.key === 'ArrowRight') jump(1);
    else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') jump(-1);
    else if (e.key === 'Home' && onTab) { userTouched(); switchTo(0, -1, 0); }
    else if (e.key === 'End' && onTab) { userTouched(); switchTo(n - 1, 1, 0); }
    else return;
    if (onTab) tabs[active].focus({ preventScroll: true });
    e.preventDefault();
  }
  stage.addEventListener('keydown', onKey);
  box.querySelector('.ftabs').addEventListener('keydown', onKey);

  box.addEventListener('mouseenter', function () { hovering = true; });
  box.addEventListener('mouseleave', function () { hovering = false; });

  var last = now();
  function frame(t, reduce) {
    var dt = Math.max(0, Math.min(64, t - last)); last = t;
    const focused = box.contains(document.activeElement) && document.activeElement !== toggle;
    if (!reduce && !paused && !hovering && !drag && !focused && t - lastUser > IDLE_MS) {
      target += dt / AUTO_MS;
      if (target >= 1) {
        if (n > 1) switchTo(active + 1, 1, 0);
        else phase = target = 0;
      }
    }
    if (reduce) phase = target;
    else phase += (target - phase) * Math.min(1, dt / (drag && drag.on ? 40 : 110));
    if (Math.abs(target - phase) < 0.0005) phase = target;
    if (active === rendered && phase === progress) return;
    if (rendered >= 0 && rendered !== active) fills[rendered].style.width = '0%';
    rendered = active;
    progress = phase;
    slides[active].style.setProperty('--phase', phase.toFixed(4));
    updateShapeSound(slides[active].querySelector('.art'), phase);
    updateCounts(slides[active], phase);
    fills[active].style.width = (phase * 100).toFixed(1) + '%';
  }
  const redraw = animateWhenVisible(box, frame);
}
