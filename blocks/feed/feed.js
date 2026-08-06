import { createOptimizedPicture } from '../../scripts/aem.js';

/*
 * Feed Block — Thought-Leadership Feed
 * The one custom block justified in the decision matrix (Deliverable 7).
 *
 * Renders a dynamic, card-style list of published pages read from the site
 * query index (/query-index.json). Authors configure it with a simple table:
 *
 *   | Feed      |                                   |
 *   | Category  | Newsroom                          |
 *   | Count     | 6                                 |
 *   | Sort      | date-desc                         |
 *   | Featured  | /newsroom/latest-quarterly-update |
 *
 * No external API. No AEM Forms. Reads the internal EDS index only.
 */

/** Read the key/value config rows an author typed into the Feed table. */
function readConfig(block) {
  const config = {
    category: '', count: 6, sort: 'date-desc', featured: '',
  };
  [...block.children].forEach((row) => {
    const cells = [...row.children];
    if (cells.length < 2) return;
    const key = cells[0].textContent.trim().toLowerCase();
    const value = cells[1].textContent.trim();
    if (key === 'category') config.category = value;
    if (key === 'count') config.count = parseInt(value, 10) || 6;
    if (key === 'sort') config.sort = value || 'date-desc';
    if (key === 'featured') config.featured = value;
  });
  return config;
}

function sortItems(items, sort) {
  const byDateDesc = (a, b) => (b.publicationDate || '').localeCompare(a.publicationDate || '');
  const byDateAsc = (a, b) => (a.publicationDate || '').localeCompare(b.publicationDate || '');
  const byTitle = (a, b) => (a.title || '').localeCompare(b.title || '');
  if (sort === 'date-asc') return items.sort(byDateAsc);
  if (sort === 'title') return items.sort(byTitle);
  return items.sort(byDateDesc);
}

function renderCard(item) {
  const li = document.createElement('li');

  if (item.image) {
    const imgWrap = document.createElement('div');
    imgWrap.className = 'feed-card-image';
    imgWrap.append(createOptimizedPicture(item.image, item.title, false, [{ width: '750' }]));
    li.append(imgWrap);
  }

  const body = document.createElement('div');
  body.className = 'feed-card-body';
  const link = document.createElement('a');
  link.href = item.path;
  const h3 = document.createElement('h3');
  h3.textContent = item.title;
  link.append(h3);
  body.append(link);
  if (item.description) {
    const p = document.createElement('p');
    p.textContent = item.description;
    body.append(p);
  }
  li.append(body);
  return li;
}

export default async function decorate(block) {
  const config = readConfig(block);
  const currentPath = window.location.pathname;

  block.textContent = '';

  let items = [];
  try {
    const resp = await fetch('/query-index.json');
    if (resp.ok) {
      const json = await resp.json();
      items = json.data || [];
    }
  } catch (e) {
    // network/index unavailable — fall through to empty state
    items = [];
  }

  // filter: category match (if set) and never show the current page
  if (config.category) {
    items = items.filter((i) => (i.category || '').toLowerCase() === config.category.toLowerCase());
  }
  items = items.filter((i) => i.path !== currentPath);

  // de-duplicate by path
  const seen = new Set();
  items = items.filter((i) => (seen.has(i.path) ? false : seen.add(i.path)));

  items = sortItems(items, config.sort);

  // featured item floats to the top if present
  if (config.featured) {
    const idx = items.findIndex((i) => i.path === config.featured);
    if (idx > 0) {
      const [featured] = items.splice(idx, 1);
      items.unshift(featured);
    }
  }

  items = items.slice(0, config.count);

  // empty state
  if (items.length === 0) {
    const empty = document.createElement('p');
    empty.className = 'feed-empty';
    empty.textContent = 'No articles to show yet. Check back soon.';
    block.append(empty);
    return;
  }

  const ul = document.createElement('ul');
  if (config.featured && items[0] && items[0].path === config.featured) {
    ul.firstChild?.classList?.add('feed-featured');
  }
  items.forEach((item, i) => {
    const card = renderCard(item);
    if (i === 0 && config.featured && item.path === config.featured) {
      card.classList.add('feed-featured');
    }
    ul.append(card);
  });
  block.append(ul);
}
