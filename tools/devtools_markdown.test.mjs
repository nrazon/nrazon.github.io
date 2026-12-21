// node tools/devtools_markdown.test.mjs
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {render,imageType} from '../devtools/assets/markdown-engine.js'

const sample = render('# Başlık\n\n- [x] Done\n- [ ] Todo\n\n|a|b|\n|-|-|\n|1|2|\n\n~~old~~[^1]\n\n[^1]: Note\n\n> [!TIP]\n> Hi\n\n$x^2$\n\n~~~js\nconst a = 1\n~~~')
for (const token of ['<h1>Başlık','disabled checked','<table>', '<s>old', 'footnote-ref', 'md-alert TIP', '<math ', 'hljs-keyword'])
  assert.ok(sample.html.includes(token),token)
const urls = ['https://example.net/a.png','http://example.org/b','local.png','data:image/png;base64,QUJD']
const {html,images} = render(urls.map(url=>'![x]('+url+')').join(' '))
assert.deepEqual(images.map(i=>i.url),urls)
assert.deepEqual(images.map(i=>imageType(i.url)),['remote','remote','blocked','inline'])
assert.doesNotMatch(html,/src=|<img|https?:|data:image/)
for (const url of ['data:image/svg+xml;base64,QUJD','javascript:alert(1)','//example.org','file:///a','https://a:b@example.org/'])
  assert.equal(imageType(url),'blocked')
for (const s of ['<img src="https://example.org">','<script>alert(1)</script>','<iframe src="/"></iframe>',
  '[x](javascript:alert(1))','![alt](data:image/svg+xml;base64,QUJD)','[file](secret.txt)',
  '$\\includegraphics{https://example.org/a}$','~~~html\n<img src="x">\n~~~'])
  assert.doesNotMatch(render(s).html,/<(?:script|iframe|img)\b|href="(?:javascript:|secret)/i)
assert.match(render('[safe](https://example.org)').html,/rel="noopener noreferrer"/)
for (const dir of ['', 'tr/', 'es/', 'pt/']) {
  const read = path=>readFileSync(new URL('../devtools/'+dir+path+'index.html',import.meta.url),'utf8')
  assert.ok(read('').includes('href="/devtools/'+dir+'markdown/"'))
  const page=read('markdown/')
  assert.doesNotMatch(page,/analytics\.js|cloudflareinsights|<script[^>]+src="https?:/i)
  assert.match(page,/role="switch" id="md-images" autocomplete="off">/)
  assert.equal((page.match(/<h3>/g)||[]).length,3)
}
console.log('Markdown rendering, privacy and four locales OK')
