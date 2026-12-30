/* What search engines, AI assistants and link previews read. The facts come from source/website.json and data.js */
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const HIDDEN = / fn$|solution|course evaluation|^search course web|^register as|license$|^copyright|^ding!$|^about the rss|^screencasts$|^(oodp ?[-:] ?)?lecture notes(,.*)?$|^assignments(,.*)?$|^(oodp: |.* - )?(assignments|lecture notes)$/i;
export const heads = (html, w) => {
  if (w.findable && !/^https:\/\/.+\/$/.test(w.address)) throw new Error('source/website.json: "address" must start with https:// and end with / before "findable" is true');
  const person = { '@context': 'https://schema.org', '@type': 'Person', name: w.name, jobTitle: w.job, affiliation: { '@type': 'CollegeOrUniversity', name: w.university, url: 'https://www.sdsu.edu/' }, alumniOf: w.studied.map((name) => ({ '@type': 'CollegeOrUniversity', name })), email: 'mailto:' + w.email, knowsAbout: w.subjects, sameAs: w.links, ...(w.address ? { url: w.address, image: w.address + 'share.jpg' } : {}) };
  const out = [
    w.findable ? '' : '<meta name="robots" content="noindex, nofollow">',
    `<meta name="description" content="${esc(w.description)}">`, `<meta name="author" content="${esc(w.name)}">`,
    '<link rel="icon" href="icon-32.png" sizes="32x32" type="image/png">', '<link rel="apple-touch-icon" href="icon-180.png">', '<meta name="theme-color" content="#8FB0BC">',
    '<meta property="og:type" content="profile">', `<meta property="og:site_name" content="${esc(w.name)}">`, `<meta property="og:title" content="${esc(w.title)}">`, `<meta property="og:description" content="${esc(w.description)}">`,
    ...(w.address ? [`<link rel="canonical" href="${esc(w.address)}">`, `<meta property="og:url" content="${esc(w.address)}">`] : []),
    `<meta property="og:image" content="${esc(w.address)}share.jpg">`, '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">', `<meta property="og:image:alt" content="${esc(w.name)}, ${esc(w.university)}">`, '<meta name="twitter:card" content="summary_large_image">',
    `<script type="application/ld+json">${JSON.stringify(person).replace(/</g, '\\u003c')}</script>`
  ].filter(Boolean).join('\n');
  return html.replace(/<meta name="robots"[^>]*>\n?/, '').replace(/<meta name="description"[^>]*>\n?/, '').replace(/<title>[^<]*<\/title>/, () => `<title>${esc(w.title)}</title>\n${out}`);
};
export const files = (w, data, map) => {
  const courses = JSON.parse(/window\.COURSES=(\[[\s\S]*?\]);/.exec(data)[1]), docs = JSON.parse(data.slice(data.indexOf('window.DOCS=') + 12, data.lastIndexOf(']') + 1));
  const at = w.address, term = (c) => (c[1] === 's' ? 'Spring ' : 'Fall ') + c[0], order = courses.map((_, i) => i).sort((a, b) => courses[b][0] - courses[a][0] || (courses[a][1] === 'f' ? -1 : 1) - (courses[b][1] === 'f' ? -1 : 1));
  const top = `# ${w.name}\n\n> ${w.description}\n\n${w.name} is ${w.job} at ${w.university}. Email: ${w.email}.\n`;
  const short = `${top}\n## Pages\n\n- [Home](${at}#home): who he is, his current class and how to reach him\n- [Courses](${at}#courses): every course with its lectures, assignments and syllabus\n- [Library](${at}#library): lessons on writing better code, code he shares, and his papers\n- [Schedule](${at}#schedule): a planner for San Diego State University classes\n\n## Courses\n\n${order.map((i) => `- ${term(courses[i])}: ${courses[i][2]} ${courses[i][3]}`).join('\n')}\n\n## More\n\n- [Every lecture and assignment](${at}llms-full.txt): titles with links to the files\n`;
  const full = `${top}\nEvery course with its lectures and assignments, newest first.\n${order.map((i) => {
    const mine = docs.filter((d) => d[2] === i && d[3] < 3 && !HIDDEN.test(d[1])); if (!mine.length) return '';
    return `\n## ${courses[i][2]} ${courses[i][3]}, ${term(courses[i])}\n\n${mine.map((d) => { const p = map[d[0]], kind = ['Lecture', 'Syllabus', 'Assignment'][d[3]], name = d[1].replace(/_/g, ' '); return d[4] === 'p' && p ? `- ${kind}: [${name}](${at}files/c/${i}-${p[0]}.pdf#page=${p[1] + 1})` : `- ${kind}: ${name}`; }).join('\n')}\n`;
  }).join('')}`;
  const today = new Date().toISOString().slice(0, 10);
  return {
    'robots.txt': `User-agent: *\nAllow: /\n${at ? `\nSitemap: ${at}sitemap.xml\n` : ''}`,
    'sitemap.xml': at ? `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>${esc(at)}</loc><lastmod>${today}</lastmod></url>\n</urlset>\n` : null,
    'llms.txt': short, 'llms-full.txt': full,
    '404.html': `<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<title>Page not found, ${esc(w.name)}</title>\n<style>body{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:start;gap:18px;padding:24px;box-sizing:border-box;background:#E3EAEA;color:#0E2027;font:19px/1.5 system-ui,sans-serif}h1{font:400 44px/1.1 Georgia,serif;margin:0}p{margin:0}a{background:#0E2027;color:#fff;padding:14px 22px;border-radius:4px;text-decoration:none}</style>\n</head>\n<body>\n<h1>This page is not here</h1>\n<p>The address may have changed.</p>\n<a href="${esc(at || '/')}">Go to the home page</a>\n</body>\n</html>\n`
  };
};
