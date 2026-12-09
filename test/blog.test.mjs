import { test } from 'node:test';
import assert from 'node:assert/strict';
import { parsePost, renderBlogIndex, renderPost } from '../src/blog.mjs';

const sample = `---
title: 첫 글
date: 2026-11-28
summary: 블로그를 열었어요
---
# 안녕

본문이에요.
`;

test('parsePost reads front matter, slug, and converts markdown', () => {
  const p = parsePost('2026-11-28-hello-world.md', sample);
  assert.equal(p.slug, 'hello-world');
  assert.equal(p.title, '첫 글');
  assert.equal(p.date, '2026-11-28');
  assert.equal(p.summary, '블로그를 열었어요');
  assert.ok(p.html.includes('<h1>안녕</h1>'));
});

test('parsePost throws when title is missing', () => {
  assert.throws(() => parsePost('2026-11-28-x.md', '---\ndate: 2026-11-28\n---\nbody'), /title/);
});

test('renderBlogIndex with no posts shows the empty message', () => {
  assert.ok(renderBlogIndex([]).includes('아직 글이 없어요'));
});

test('renderBlogIndex lists newest first with slug links and escapes titles', () => {
  const posts = [
    { slug: 'old', title: '옛날 글', date: '2026-01-01', summary: 's', html: '' },
    { slug: 'new', title: '<b>새 글</b>', date: '2026-02-01', summary: 's', html: '' },
  ];
  const html = renderBlogIndex(posts);
  assert.ok(html.indexOf('/blog/new/') < html.indexOf('/blog/old/'));
  assert.ok(!html.includes('<b>새 글</b>'));
  assert.ok(html.includes('&lt;b&gt;새 글&lt;/b&gt;'));
});

test('renderPost contains the body and a link back to /blog/', () => {
  const html = renderPost(parsePost('2026-11-28-hello-world.md', sample));
  assert.ok(html.includes('<h1>안녕</h1>'));
  assert.ok(html.includes('href="/blog/"'));
});

import { CATEGORIES, renderCategoryNav } from '../src/blog.mjs';

test('parsePost reads a known category and defaults to the first one', () => {
  const p = parsePost('2026-12-05-a.md', '---\ntitle: T\ncategory: 비문학 풀기\n---\nx');
  assert.equal(p.category, '비문학 풀기');
  const d = parsePost('2026-12-05-b.md', '---\ntitle: T\n---\nx');
  assert.equal(d.category, CATEGORIES[0].name);
});

test('parsePost throws on an unknown category', () => {
  assert.throws(() => parsePost('2026-12-05-c.md', '---\ntitle: T\ncategory: 없는 분류\n---\nx'), /category/);
});

test('renderBlogIndex filters by category and marks the current tab', () => {
  const posts = [
    { slug: 'a', title: 'A', date: '2026-01-01', summary: '', html: '', category: 'IT 공부' },
    { slug: 'b', title: 'B', date: '2026-01-02', summary: '', html: '', category: '비문학 풀기' },
  ];
  const html = renderBlogIndex(posts, '비문학 풀기');
  assert.ok(html.includes('/blog/b/'));
  assert.ok(!html.includes('/blog/a/'));
  assert.ok(html.includes('aria-current="page">비문학 풀기</a>'));
  const all = renderBlogIndex(posts);
  assert.ok(all.includes('/blog/a/') && all.includes('/blog/b/'));
  assert.ok(all.includes('aria-current="page">전체</a>'));
});

test('category nav links every category page', () => {
  const nav = renderCategoryNav();
  for (const c of CATEGORIES) assert.ok(nav.includes(`href="/blog/category/${c.slug}/"`));
});

test('renderPost shows a link to its category', () => {
  const html = renderPost({ slug: 'b', title: 'B', date: '2026-01-02', summary: '', html: '', category: '비문학 풀기' });
  assert.ok(html.includes('href="/blog/category/bimunhak/"'));
});

test('논문 category exists with slug paper', () => {
  assert.ok(CATEGORIES.some((c) => c.name === '논문' && c.slug === 'paper'));
});

test('비즈니스 모델 category exists with slug bm', () => {
  assert.ok(CATEGORIES.some((c) => c.name === '비즈니스 모델' && c.slug === 'bm'));
});
