// GitHub Pages resolves directory URLs. Local file previews need the actual file.
function previewURL(href) {
  if (location.protocol !== 'file:') return href;
  const url = new URL(href, location.href);
  if (url.protocol !== 'file:' || !url.pathname.endsWith('/')) return href;
  url.pathname += 'index.html';
  return url.href;
}

document.addEventListener('DOMContentLoaded', function () {
  if (location.protocol === 'file:') {
    document.querySelectorAll('a[href], iframe[src]').forEach(el => {
      const key = el.tagName === 'IFRAME' ? 'src' : 'href';
      const href = el.getAttribute(key);
      const target = previewURL(href);
      if (href !== target) el.setAttribute(key, target);
    });
  }
  initPreferences();
  initStarfield();
  initConstellation();
  initActivity();
  initFeature();
  initScrollArt();
  initTraining();
  initToc();
  // 返回按钮：从本站页面进来就退回上一页，否则去链接指定的页面
  document.querySelectorAll('[data-back]').forEach(function (b) {
    b.addEventListener('click', function (e) {
      var ref = document.referrer;
      if (ref && new URL(ref).origin === location.origin && ref !== location.href && history.length > 1) {
        e.preventDefault();
        history.back();
      }
    });
  });
});
