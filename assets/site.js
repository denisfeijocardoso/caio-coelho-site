(() => {
  'use strict';
  const menuButton = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#site-nav');
  if (menuButton && nav) {
    menuButton.addEventListener('click', () => {
      const open = menuButton.getAttribute('aria-expanded') !== 'true';
      menuButton.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
        menuButton.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
        menuButton.focus();
      }
    });
  }
  const search = document.querySelector('#publication-search');
  const year = document.querySelector('#publication-year');
  const reset = document.querySelector('#clear-filters');
  const resultCount = document.querySelector('#result-count');
  const noResults = document.querySelector('#no-results');
  if (!search || !year || !reset || !resultCount || !noResults) return;
  const papers = [...document.querySelectorAll('[data-publication]')];
  const groups = [...document.querySelectorAll('[data-year-group]')];
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  function filter() {
    const terms = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
    let count = 0;
    for (const paper of papers) {
      const matches = terms.every(term => normalize(paper.dataset.search).includes(term)) &&
        (year.value === 'all' || paper.dataset.year === year.value);
      paper.hidden = !matches;
      if (matches) count++;
    }
    for (const group of groups) group.hidden = !group.querySelector('[data-publication]:not([hidden])');
    resultCount.textContent = `${count} ${count === 1 ? 'publication' : 'publications'}`;
    noResults.hidden = count !== 0;
  }
  search.addEventListener('input', filter);
  year.addEventListener('change', filter);
  reset.addEventListener('click', () => {
    search.value = '';
    year.value = 'all';
    filter();
    search.focus();
  });
  filter();
})();
