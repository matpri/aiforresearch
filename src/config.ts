export const SITE = {
  name: 'AI for Research',
  url: 'https://aiforresearch.eu',
  tagline: 'AI news, tools and a glossary for researchers',
  description:
    'Free weekly AI news for researchers in plain words, with practical examples, free Claude Code tools for research, and a beginner glossary of AI terms.',
  email: 'admin@aiforresearch.eu',
  linkedin: 'https://www.linkedin.com/company/ai-for-research/',
  locale: 'en_GB',
  owner: {
    name: 'Matteo Prina',
    jobTitle: 'Senior Researcher in Energy Modelling and Artificial Intelligence',
    url: 'https://matteoprina.com',
    city: 'Milan',
    country: 'Italy',
  },
  // Public, non-secret build-time values (configure on Render).
  web3formsKey: import.meta.env.PUBLIC_WEB3FORMS_KEY ?? '',
  cfAnalyticsToken: import.meta.env.PUBLIC_CF_ANALYTICS_TOKEN ?? '',
};

export const NAV = [
  { href: '/news/', label: 'Weekly news' },
  { href: '/tools/', label: 'Tools' },
  { href: '/glossary/', label: 'Glossary' },
  { href: '/services/', label: 'Services' },
  { href: '/about/', label: 'About' },
];
