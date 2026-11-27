const theme = document.querySelector('.theme-toggle');
const themeIcon = theme.querySelector('.theme-toggle-icon');
const themeLabel = theme.querySelector('.theme-toggle-label');
const moon = themeIcon.innerHTML;
const sun = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M2 12h2m16 0h2M4.93 19.07l1.42-1.42M17.65 6.35l1.42-1.42"/></svg>';
const themeKey = 'sprojects-theme';

function setTheme(dark) {
  document.documentElement.classList.toggle('dark', dark);
  theme.setAttribute('aria-pressed', String(dark));
  theme.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
  themeIcon.innerHTML = dark ? sun : moon;
  themeLabel.textContent = dark ? 'Light mode' : 'Dark mode';
}

try {
  setTheme(localStorage.getItem(themeKey) === 'dark');
} catch {
  setTheme(false);
}
theme.addEventListener('click', () => {
  const dark = !document.documentElement.classList.contains('dark');
  setTheme(dark);
  try {
    localStorage.setItem(themeKey, dark ? 'dark' : 'light');
  } catch {
    // Theme still works when local storage is unavailable.
  }
});

const filters = document.querySelector('.filters');
if (filters) {
  const options = [...filters.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.home-grid [data-category]')];
  for (const option of options) {
    option.addEventListener('click', () => {
      for (const button of options) {
        button.setAttribute('aria-pressed', String(button === option));
      }
      for (const card of cards) {
        card.hidden = option.dataset.filter !== 'all' && card.dataset.category !== option.dataset.filter;
      }
    });
  }
  filters.hidden = false;
}
