import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({
    title: z.string(),
    description: z.string().max(200),
    pubDate: z.coerce.date(),
    issue: z.number().int().positive(),
    tags: z.array(z.string()).default([]),
    sources: z.number().int().nonnegative().default(0),
    aiGenerated: z.boolean().default(true),
    model: z.string().optional(),
  }),
});

// Tools listed on /tools/. `byUs` separates tools made by AI for Research from tools made by others.
const tools = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/tools' }),
  schema: z.object({
    name: z.string(),
    summary: z.string().max(220),
    description: z.string().max(170),
    seoTitle: z.string().max(65).optional(),
    kind: z.enum(['Claude Code plugin', 'Claude Code skill', 'Claude skill and plugin', 'MCP server', 'App']),
    byUs: z.boolean(),
    author: z.string(),
    authorUrl: z.string().url(),
    repo: z.string().url(),
    license: z.string(),
    install: z.array(z.string()).default([]),
    glossary: z.array(z.string()).default([]),
    order: z.number().int().default(100),
    updated: z.coerce.date(),
  }),
});

// Beginner glossary on /glossary/. One file per term; the file name is the URL slug.
const glossary = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/glossary' }),
  schema: z.object({
    term: z.string(),
    short: z.string().max(170),
    category: z.enum(['AI basics', 'Claude and Claude Code', 'Extending Claude', 'Code and sharing']),
    related: z.array(z.string()).default([]),
    tools: z.array(z.string()).default([]),
    updated: z.coerce.date(),
  }),
});

export const collections = { news, tools, glossary };
