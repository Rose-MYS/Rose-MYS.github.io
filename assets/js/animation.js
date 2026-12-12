// A component owns at most one frame. Reduced motion redraws only on invalidation.
const motion = window.matchMedia('(prefers-reduced-motion: reduce)');

function animateWhenVisible(element, draw) {
  let visible = !element || !('IntersectionObserver' in window);
  let pending = null;

  function tick(time) {
    pending = null;
    if (!visible || document.hidden) return;
    draw(time, motion.matches);
    if (!motion.matches) requestDraw();
  }

  function requestDraw() {
    if (!visible || document.hidden) {
      if (pending !== null) cancelAnimationFrame(pending);
      pending = null;
    } else if (pending === null) {
      pending = requestAnimationFrame(tick);
    }
  }

  if (!visible) {
    new IntersectionObserver(entries => {
      visible = entries[entries.length - 1].isIntersecting;
      element.classList.toggle('is-offscreen', !visible);
      requestDraw();
    }).observe(element);
  }
  document.addEventListener('visibilitychange', requestDraw);
  document.addEventListener('sitechange', requestDraw);
  window.addEventListener('resize', requestDraw);
  if (motion.addEventListener) motion.addEventListener('change', requestDraw);
  else motion.addListener(requestDraw);
  requestDraw();
  return requestDraw;
}
