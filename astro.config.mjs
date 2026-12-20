// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const SITE = 'https://aiforresearch.eu';

/**
 * Last-modified dates for the sitemap, read from the content front matter
 * (news: pubDate, tools and glossary: updated). Section index pages take the newest date of their entries.
 */
function contentDates() {
  const dates = new Map();
  const sections = [
    { dir: 'src/content/news', base: '/news/', field: 'pubDate' },
    { dir: 'src/content/tools', base: '/tools/', field: 'updated' },
    { dir: 'src/content/glossary', base: '/glossary/', field: 'updated' },
  ];
  for (const { dir, base, field } of sections) {
    let newest;
    let files = [];
    try { files = readdirSync(dir).filter((f) => /\.mdx?$/.test(f)); } catch { continue; }
    for (const file of files) {
      const text = readFileSync(join(dir, file), 'utf8');
      const m = text.match(new RegExp(`^${field}:\\s*["']?([0-9T:.Z+-]+)`, 'm'));
      const date = m ? new Date(m[1]) : statSync(join(dir, file)).mtime;
      if (Number.isNaN(date.getTime())) continue;
      dates.set(`${SITE}${base}${file.replace(/\.mdx?$/, '')}/`, date);
      if (!newest || date > newest) newest = date;
    }
    if (newest) dates.set(`${SITE}${base}`, newest);
  }
  const newestAll = [...dates.values()].sort((a, b) => b - a)[0];
  if (newestAll) dates.set(`${SITE}/`, newestAll);
  return dates;
}
const LASTMOD = contentDates();

export default defineConfig({
  site: SITE,
  trailingSlash: 'always',
  build: {
    // Keep all CSS in external files so the Content-Security-Policy needs no 'unsafe-inline' for styles.
    inlineStylesheets: 'never',
    format: 'directory',
  },
  // No syntax highlighting: Shiki writes inline style attributes, which the Content-Security-Policy blocks.
  markdown: { syntaxHighlight: false },
  vite: {
    build: { assetsInlineLimit: 0 },
  },
  integrations: [
    mdx({ syntaxHighlight: false }),
    sitemap({
      // Pages marked noindex stay out of the sitemap.
      filter: (page) => !page.includes('/contact/thanks/'),
      serialize(item) {
        const lastmod = LASTMOD.get(item.url);
        if (lastmod) item.lastmod = lastmod.toISOString();
        return item;
      },
    }),
  ],
});
