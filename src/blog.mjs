import { marked } from 'marked';
import { escapeHtml as e } from './render.mjs';

// 새 카테고리는 여기에 추가한다. 글에 category가 없으면 첫 번째 카테고리가 된다.
export const CATEGORIES = [
  { name: 'IT 공부', slug: 'it' },
  { name: '비문학 풀기', slug: 'bimunhak' },
  { name: '논문', slug: 'paper' },
  { name: '비즈니스 모델', slug: 'bm' },
];

const categoryOf = (name) => CATEGORIES.find((c) => c.name === name);

export function renderCategoryNav(current) {
  const tab = (href, label, on) =>
    `<a href="${href}"${on ? ' aria-current="page"' : ''}>${e(label)}</a>`;
  return `<nav class="cat-nav" aria-label="카테고리">${[
    tab('/blog/', '전체', !current),
    ...CATEGORIES.map((c) => tab(`/blog/category/${c.slug}/`, c.name, current === c.name)),
  ].join('')}</nav>`;
}

export function parsePost(filename, text) {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/);
  const meta = {};
  if (m) {
    for (const line of m[1].split(/\r?\n/)) {
      const i = line.indexOf(':');
      if (i > 0) meta[line.slice(0, i).trim()] = line.slice(i + 1).trim();
    }
  }
  if (!meta.title) throw new Error(`title missing in front matter: ${filename}`);
  const base = filename.replace(/\.md$/, '');
  const slug = base.replace(/^\d{4}-\d{2}-\d{2}-/, '');
  if (!slug || /[\/\\]|\.\./.test(slug)) throw new Error(`bad slug in filename: ${filename}`);
  const category = meta.category || CATEGORIES[0].name;
  if (!categoryOf(category)) throw new Error(`unknown category "${category}": ${filename}`);
  const date = meta.date || (base.match(/^\d{4}-\d{2}-\d{2}/) || [''])[0];
  return {
    slug,
    title: meta.title,
    date,
    category,
    summary: meta.summary || '',
    html: marked.parse(m ? m[2] : text),
  };
}

export function renderBlogIndex(posts, category) {
  const sorted = posts
    .filter((p) => !category || p.category === category)
    .sort((a, b) => b.date.localeCompare(a.date));
  const items = sorted.length
    ? sorted
        .map(
          (p) => `<article class="card reveal">
    <h3><a href="/blog/${e(p.slug)}/">${e(p.title)}</a></h3>
    <p class="meta">${e(p.date)}${p.category ? ` · ${e(p.category)}` : ''}</p>
    ${p.summary ? `<p>${e(p.summary)}</p>` : ''}
  </article>`,
        )
        .join('\n  ')
    : '<p class="meta">아직 글이 없어요. 곧 올릴게요.</p>';
  return `<section id="blog">
  <h1 class="page-title">${category ? e(category) : '블로그'}</h1>
  ${renderCategoryNav(category)}
  ${items}
</section>`;
}

export function renderPost(post) {
  return `<section id="post">
  <p><a href="/blog/">← 블로그</a></p>
  <h1 class="page-title">${e(post.title)}</h1>
  <p class="meta">${e(post.date)}${
    categoryOf(post.category)
      ? ` · <a href="/blog/category/${categoryOf(post.category).slug}/">${e(post.category)}</a>`
      : ''
  }</p>
  <div class="post-body">${post.html}</div>
</section>`;
}
