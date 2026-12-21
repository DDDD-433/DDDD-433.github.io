'use strict';
const field = document.querySelector('#filter');
const groups = [...document.querySelectorAll('.directory-section')];
const empty = document.querySelector('#no-projects');
const status = document.querySelector('#directory-status');
const normalize = (text) => text.toLowerCase().normalize('NFKC').trim();
const rows = groups.flatMap((group) =>
  [...group.querySelectorAll('article')].map((item) => ({item, group, text: normalize(item.textContent)}))
);
function filterProjects() {
  const words = normalize(field.value).split(/\s+/).filter(Boolean);
  const shown = new Set();
  let count = 0;
  for (const row of rows) {
    const match = words.every((word) => row.text.includes(word));
    row.item.hidden = !match;
    if (match) { shown.add(row.group); count += 1; }
  }
  for (const group of groups) group.hidden = !shown.has(group);
  status.textContent = `${count} of ${rows.length} projects`;
  empty.hidden = count !== 0;
}
field.closest('.directory-search').hidden = false;
field.addEventListener('input', filterProjects);
filterProjects();
