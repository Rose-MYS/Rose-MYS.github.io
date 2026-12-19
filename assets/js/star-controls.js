// Pointer hover is transient. A tapped star stays selected after pointerleave.
function bindStarControls(sky, stars, pluck, redraw) {
  const canvas = sky.querySelector('canvas');
  const status = sky.querySelector('.sky-status');
  const mouse = { x: 0, y: 0, in: false };
  let grab = null;
  let hovered = -1;
  let tapped = -1;
  let keyboard = -1;
  let click = null;

  function active() {
    if (grab) return grab.i;
    if (keyboard >= 0) return keyboard;
    return tapped >= 0 ? tapped : hovered;
  }

  function position(event) {
    const rect = canvas.getBoundingClientRect();
    return { x: event.clientX - rect.left, y: event.clientY - rect.top };
  }

  function pick(point) {
    let best = -1, distance = 30;
    stars.forEach((star, index) => {
      const d = Math.hypot(star.x - point.x, star.y - point.y);
      if (d < distance) { best = index; distance = d; }
    });
    return best;
  }

  function open(index) {
    const href = stars[index].d.href;
    if (href) setTimeout(() => { location.href = previewURL(href); }, 120);
  }

  function play(index) {
    stars[index].pulse = motion.matches ? 0 : 1;
    pluck(index);
    sky.classList.add('used');
    redraw();
  }

  canvas.addEventListener('pointerdown', event => {
    if (grab || !event.isPrimary || event.button !== 0) return;
    const point = position(event);
    const i = pick(point);
    keyboard = hovered = -1;
    if (i < 0 || event.pointerType === 'mouse') tapped = -1;
    if (i < 0) { click = null; redraw(); return; }
    grab = { id: event.pointerId, i, start: point, last: point, vx: 0, vy: 0, moved: false };
    canvas.classList.add('grabbing');
    canvas.setPointerCapture(event.pointerId);
    if (event.pointerType !== 'mouse') event.preventDefault();
    play(i);
  });

  canvas.addEventListener('pointermove', event => {
    if (!event.isPrimary || (grab && grab.id !== event.pointerId)) return;
    const point = position(event);
    if (event.pointerType === 'mouse') Object.assign(mouse, point, { in: true });
    if (grab) {
      const star = stars[grab.i];
      if (Math.hypot(point.x - grab.start.x, point.y - grab.start.y) > 6) grab.moved = true;
      if (grab.moved) {
        grab.vx = point.x - grab.last.x;
        grab.vy = point.y - grab.last.y;
        star.x = point.x;
        star.y = point.y;
        grab.last = point;
      }
    } else if (event.pointerType === 'mouse') {
      hovered = pick(point);
      tapped = keyboard = -1;
      canvas.classList.toggle('pointing', hovered >= 0);
    }
    redraw();
  });

  canvas.addEventListener('pointerleave', () => {
    mouse.in = false;
    hovered = -1;
    redraw();
  });

  function release(event) {
    if (!grab || grab.id !== event.pointerId) return;
    const drag = grab;
    const i = drag.i;
    grab = null;
    canvas.classList.remove('grabbing');
    if (event.type !== 'pointerup' || drag.moved) {
      tapped = hovered = -1;
      click = null;
      if (event.type === 'pointerup') {
        stars[i].vx = drag.vx * 0.9;
        stars[i].vy = drag.vy * 0.9;
      }
    } else if (event.pointerType === 'mouse') {
      hovered = i;
      const now = performance.now();
      if (click && click.i === i && now - click.time < 420) {
        click = null;
        open(i);
      } else {
        click = { i, time: now };
      }
    } else {
      click = null;
      if (tapped === i) open(i);
      tapped = i;
    }
    redraw();
  }
  for (const type of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    canvas.addEventListener(type, release);
  }

  document.addEventListener('pointerdown', event => {
    if (event.target !== canvas && tapped >= 0) { tapped = -1; redraw(); }
  });

  function select(index) {
    keyboard = (index + stars.length) % stars.length;
    const star = stars[keyboard].d;
    const lang = document.documentElement.dataset.lang;
    status.textContent = star['star_' + lang] + ' · ' + star[lang];
    redraw();
  }
  canvas.addEventListener('focus', () => {
    if (canvas.matches(':focus-visible') && !grab) select(0);
  });
  canvas.addEventListener('blur', () => { keyboard = -1; redraw(); });
  canvas.addEventListener('keydown', event => {
    const index = Math.max(0, active());
    switch (event.key) {
      case 'ArrowUp': case 'ArrowLeft': select(index - 1); break;
      case 'ArrowDown': case 'ArrowRight': select(index + 1); break;
      case ' ': select(index); play(index); break;
      case 'Enter': if (!event.repeat) open(index); break;
      case 'Escape': tapped = hovered = keyboard = -1; redraw(); break;
      default: return;
    }
    event.preventDefault();
  });

  return {
    mouse, active,
    reset() {
      tapped = hovered = keyboard = -1;
      click = null;
      mouse.in = false;
      status.textContent = '';
      canvas.classList.remove('pointing');
    },
    get grab() { return grab; },
    get touch() { return tapped >= 0 || (grab && !mouse.in); },
    get keyboard() { return keyboard >= 0; },
  };
}
