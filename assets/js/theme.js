var BASE = ((document.currentScript && document.currentScript.src) || '').replace(/site\.js.*$/, '');
function getLang() {
  try { return localStorage.getItem('lang') === 'zh' ? 'zh' : 'en'; } catch (e) { return 'en'; }
}
function setLang(lang) {
  document.documentElement.setAttribute('data-lang', lang);
  document.documentElement.lang = lang === 'en' ? 'en' : 'zh-CN';
  try { localStorage.setItem('lang', lang); } catch (e) {}
  var code = document.querySelector('.lang-code');
  if (code) code.textContent = lang === 'en' ? 'EN' : 'ZH';
  var t = document.querySelector('meta[name="title-' + lang + '"]');
  if (t) document.title = t.content;
  document.querySelectorAll('[data-label-zh]').forEach(function (el) {
    if (!el.dataset.labelEn) el.dataset.labelEn = el.getAttribute('aria-label');
    el.setAttribute('aria-label', el.getAttribute('data-label-' + lang));
  });
  document.dispatchEvent(new Event('sitechange'));
}
setLang(getLang());

// 主题：默认深色，可切换浅色；选择记在浏览器里
function getTheme() {
  try { return localStorage.getItem('theme') === 'light' ? 'light' : 'dark'; } catch (e) { return 'dark'; }
}
function setTheme(th) {
  document.documentElement.setAttribute('data-theme', th);
  try { localStorage.setItem('theme', th); } catch (e) {}
  var m = document.querySelector('meta[name="theme-color"]');
  if (m) m.setAttribute('content', th === 'dark' ? '#10131c' : '#faf9f5');
  document.dispatchEvent(new Event('sitechange'));
}
setTheme(getTheme());

function initPreferences() {
  setLang(getLang());
  var btn = document.querySelector('.lang-btn');
  if (btn) btn.addEventListener('click', function () {
    setLang(document.documentElement.getAttribute('data-lang') === 'en' ? 'zh' : 'en');
  });
  setTheme(getTheme());
  var tb = document.querySelector('.theme-btn');
  if (tb) tb.addEventListener('click', function () {
    setTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
  });
}
