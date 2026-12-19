// The chart and log are static HTML, including when opened from disk.
function initActivity() {
  document.querySelectorAll('.activity').forEach(figure => {
    const scroller = figure.querySelector('.chart-scroll');
    const output = figure.querySelector('output');
    const days = [...figure.querySelectorAll('.day')];
    let selected = days[days.length - 1];
    const label = day => {
      const { date, count } = day.dataset;
      return document.documentElement.dataset.lang === 'zh'
        ? date + ' · ' + count + ' 次贡献'
        : date + ' · ' + count + (count === '1' ? ' contribution' : ' contributions');
    };
    const display = day => { output.textContent = label(day); };
    function select(day) {
      selected.tabIndex = -1;
      selected = day;
      day.tabIndex = 0;
      display(day);
    }
    scroller.scrollLeft = scroller.scrollWidth;
    if ('ResizeObserver' in window) {
      new ResizeObserver(() => {
        if (selected === days[days.length - 1]) scroller.scrollLeft = scroller.scrollWidth;
      }).observe(scroller);
    }
    days.forEach((day, i) => {
      day.addEventListener('focus', () => select(day));
      day.addEventListener('click', () => select(day));
      day.addEventListener('pointerenter', () => display(day));
      day.addEventListener('keydown', event => {
        const steps = { ArrowLeft: -7, ArrowRight: 7, ArrowUp: -1, ArrowDown: 1,
          Home: -i, End: days.length - i - 1 };
        if (!Object.hasOwn(steps, event.key)) return;
        event.preventDefault();
        const destination = days[i + steps[event.key]];
        if (destination) destination.focus();
      });
    });
    scroller.addEventListener('pointerleave', () => display(selected));
    document.addEventListener('sitechange', () => display(selected));
    display(selected);
  });

  const timeline = document.querySelector('#timeline');
  if (!timeline) return;
  const filters = timeline.querySelector('.filters');
  const scope = filters.querySelector('#scope');
  const repository = filters.querySelector('#repository');
  const buttons = [...filters.querySelectorAll('[data-filter]')];
  const rows = timeline.querySelectorAll('li[data-state]');
  const empty = timeline.querySelector('.no-results');
  const count = timeline.querySelector('.record-count');
  let filter = 'all';
  filters.hidden = false;

  function apply(save = true) {
    let total = 0;
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.filter === filter)));
    rows.forEach(row => {
      const { repo, kind, group, state } = row.dataset;
      const category = kind === 'issue' ? 'issue' : state;
      row.hidden = (scope.value !== 'all' && group !== scope.value) ||
        (repository.value && repository.value !== repo) ||
        (filter !== 'all' && filter !== category);
      if (!row.hidden) total++;
    });
    timeline.querySelectorAll('.record-month').forEach(section => {
      section.hidden = !section.querySelector('li:not([hidden])');
    });
    count.textContent = total + ' / ' + rows.length;
    empty.hidden = total !== 0;
    if (save && location.protocol !== 'file:') {
      const url = new URL(location.href);
      for (const [key, value] of [['repo', repository.value], ['scope', scope.value], ['status', filter]]) {
        if (!value || value === 'all') url.searchParams.delete(key);
        else url.searchParams.set(key, value);
      }
      url.hash = 'timeline';
      history.replaceState(null, '', url);
    }
  }

  function restore() {
    const params = new URLSearchParams(location.search);
    repository.value = params.get('repo') || '';
    if (!repository.value) repository.value = '';
    scope.value = params.get('scope') || 'all';
    if (!scope.value) scope.value = 'all';
    filter = buttons.some(b => b.dataset.filter === params.get('status')) ? params.get('status') : 'all';
    apply(false);
  }
  function language() {
    filters.querySelectorAll('[data-zh]').forEach(option => {
      option.textContent = option.dataset[document.documentElement.dataset.lang];
    });
  }
  document.addEventListener('sitechange', language);
  window.addEventListener('popstate', restore);
  buttons.forEach(b => b.addEventListener('click', () => { filter = b.dataset.filter; apply(); }));
  filters.addEventListener('change', () => apply());
  empty.querySelector('button').addEventListener('click', () => {
    filter = scope.value = 'all';
    repository.value = '';
    apply();
    buttons[0].focus();
  });
  language();
  restore();

  function showStory() {
    const target = document.getElementById(location.hash.slice(1));
    if (target && target.matches('.case')) target.querySelector('details').open = true;
  }
  showStory();
  window.addEventListener('hashchange', showStory);
}
