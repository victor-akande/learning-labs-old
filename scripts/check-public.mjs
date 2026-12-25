// Everything in this repository is public. Fails on slide decks, documents, email addresses, or any private word you pass in.
// Usage: node scripts/check-public.mjs "School Name" "Person Name"
import {execFileSync} from 'node:child_process'; import {readFileSync} from 'node:fs';
const files = execFileSync('git', ['ls-files', '-co', '--exclude-standard'], {encoding: 'utf8'}).split('\n').filter(Boolean), words = process.argv.slice(2).filter(Boolean).map(w => w.toLowerCase()), bad = [];
for (const f of files) {
  if (/\.(pptx?|potx|docx?|xlsx?|pdf|key|odp)$/i.test(f)) { bad.push(`${f}: decks and documents must not be published`); continue; }
  if (/\.(jpg|png|woff2)$/i.test(f) || f.startsWith('vendor/')) continue;
  const text = readFileSync(f, 'utf8'); for (const m of text.match(/[\w.+-]+@[\w-]+\.[a-z]{2,}/gi) || []) bad.push(`${f}: email address ${m}`);
  for (const w of words) if (text.toLowerCase().includes(w)) bad.push(`${f}: contains "${w}"`);
}
console.log(bad.length ? bad.join('\n') : `Safe to publish: ${files.length} files checked.`); process.exit(bad.length ? 1 : 0);
