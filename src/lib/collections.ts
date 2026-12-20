import { getCollection, type CollectionEntry } from 'astro:content';

export async function getTools() {
  const tools = await getCollection('tools');
  return tools.sort((a, b) => a.data.order - b.data.order || a.data.name.localeCompare(b.data.name));
}

export async function getTerms() {
  const terms = await getCollection('glossary');
  return terms.sort((a, b) => a.data.term.localeCompare(b.data.term, 'en', { sensitivity: 'base' }));
}

export const TERM_CATEGORIES: { name: CollectionEntry<'glossary'>['data']['category']; intro: string }[] = [
  { name: 'AI basics', intro: 'The words you meet in any article about AI.' },
  { name: 'Claude and Claude Code', intro: 'The assistant, the places you can use it, and how it remembers your project.' },
  { name: 'Extending Claude', intro: 'Skills, plugins, MCP servers and the other pieces that add abilities to Claude.' },
  { name: 'Code and sharing', intro: 'How tools are published, licensed and ranked on GitHub.' },
];
