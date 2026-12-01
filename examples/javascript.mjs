// Tools Directory API: list the tools, then run one.
// Node 18+ (built-in fetch). No key and no signup.
// Run: node javascript.mjs
// Docs: https://directory.milunir.com/docs/

const API = process.env.API_BASE || 'https://api.tools-directory.workers.dev';

// 1. List the tools.
const list = await (await fetch(`${API}/v1/tools`)).json();
console.log(`${list.tools.length} tools:`);
for (const tool of list.tools) {
  console.log(`- ${tool.slug}: ${tool.name} (${tool.url})`);
}

// 2. Run one tool.
const res = await fetch(`${API}/v1/tools/case-converter`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ inputs: { text: 'the lord of the rings', case_style: 'title' } }),
});
const out = await res.json();
if (!out.ok) throw new Error(`${out.error.code}: ${out.error.message}`);

console.log('\nResult:', out.result.stats.primary.display);
console.log('Requests left this minute:', res.headers.get('x-ratelimit-remaining'));
