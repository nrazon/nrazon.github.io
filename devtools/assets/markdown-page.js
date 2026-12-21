import {render,imageType} from './markdown-engine.js?v=1'

const u = JSON.parse(document.getElementById('i18n').textContent)
const el = id => document.getElementById('md-'+id)
const app = document.getElementById('md'), doc = el('doc'), source = el('source')
const toc = el('toc'), auto = el('images'), search = el('search')
let images = [], timer, font = 17, hits = [], current = -1
const status = text => { el('status').textContent = text }
const click = (id, fn) => { el(id).onclick = fn }
const button = (label,fn)=>{
  const b = document.createElement('button')
  b.className = 'btn sm'
  b.textContent = label
  b.onclick = fn
  return b
}
function mode(view) {
  app.dataset.mode = view
  for (const b of app.querySelectorAll('[data-view]')) b.setAttribute('aria-pressed',b.dataset.view===view)
  if (view !== 'source' && timer) update()
}
for (const b of app.querySelectorAll('[data-view]')) b.onclick = ()=>mode(b.dataset.view)
function imageSlot(slot, allowed) {
  const {url,alt} = images[slot.dataset.image]
  const type = imageType(url)
  const label = alt || u.blocked
  slot.replaceChildren()
  if (type==='blocked') { slot.textContent = '▧ '+label; return }
  if (type==='inline' || allowed) {
    const img = new Image()
    img.alt = alt
    img.referrerPolicy = 'no-referrer'
    img.onerror = ()=>{ if (img.isConnected) slot.textContent='▧ '+label+' · '+u.blocked }
    slot.append(img)
    img.src = url
    return
  }
  const b = button(u.load, e=>{
    e.preventDefault()
    imageSlot(slot,true)
  })
  const host = new URL(url).host
  b.title = host
  slot.append('▧ '+(alt ? alt+' · ' : '')+host+' ',b)
}
function paintImages() {
  doc.querySelectorAll('[data-image]').forEach(slot=>imageSlot(slot,auto.checked))
}
auto.checked = false
auto.onchange = paintImages

// Diagrams run in an opaque origin. Only our two fixed scripts can load;
// diagram text travels via postMessage, never through markup or a URL.
function diagram(pre,code) {
  if (code.length > 12000 || doc.querySelectorAll('iframe').length >= 10) return
  const frame = document.createElement('iframe')
  frame.setAttribute('sandbox','allow-scripts')
  frame.title='Mermaid'
  frame.referrerPolicy='no-referrer'
  const nonce=crypto.randomUUID().replaceAll('-','')
  frame.srcdoc = '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'nonce-'+nonce+'\'; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">'+
    '<script nonce="'+nonce+'" src="/devtools/assets/vendor/mermaid.min.js?v=1"></script>'+
    '<script nonce="'+nonce+'" src="/devtools/assets/markdown-diagram.js?v=1"></script>'
  frame.addEventListener('load',()=>frame.contentWindow?.postMessage({code},'*'),{once:true})
  pre.after(frame)
}
window.addEventListener('message',e=>{
  const f=[...doc.querySelectorAll('iframe')].find(f=>f.contentWindow===e.source)
  if (!f || !Number.isFinite(e.data?.mdHeight)) return
  if (!e.data.mdHeight) { f.remove(); return }
  f.height=Math.min(1800,Math.ceil(e.data.mdHeight))
  f.previousElementSibling.hidden=true
})
async function copy(data) {
  try {
    if (typeof data==='string') await navigator.clipboard.writeText(data)
    else await navigator.clipboard.write([new ClipboardItem(data)])
    status(u.copied)
  } catch { status(u.error) }
}
function outline() {
  const headings=doc.querySelectorAll('h1,h2,h3,h4,h5,h6')
  toc.replaceChildren(new Option(headings.length?u.toc:u.empty,''))
  toc.disabled=!headings.length
  headings.forEach((h,i)=>{
    h.id='md-heading-'+i
    toc.add(new Option('· '.repeat(Number(h.tagName[1])-1)+h.textContent,h.id))
  })
}
function jump(node) {
  if (!node) return
  if (app.dataset.mode==='source') mode('preview')
  node.scrollIntoView({block:'center'})
}
toc.onchange=()=>{jump(document.getElementById(toc.value));toc.selectedIndex=0}
doc.addEventListener('click',e=>{
  const link=e.target.closest('a')
  if (!link || e.defaultPrevented) return
  const target=link.getAttribute('href')||''
  if (!target.startsWith('#')) return
  e.preventDefault()
  let id
  try { id=decodeURIComponent(target.slice(1)) } catch { return }
  const node=document.getElementById(id)
  if (node && doc.contains(node)) jump(node)
  else jump([...doc.querySelectorAll('h1,h2,h3,h4,h5,h6')].find(h=>h.textContent.toLowerCase().replace(/[^\p{L}\p{N}_ -]/gu,'').replace(/ /g,'-')===id))
})
function update() {
  clearTimeout(timer)
  timer=null
  const y=doc.scrollTop
  status('')
  try {
    const result=render(source.value)
    images=result.images
    doc.innerHTML=result.html
    paintImages()
    outline()
    doc.querySelectorAll('pre > code').forEach(c=>{
      const pre=c.parentElement
      pre.prepend(button(u.copy,()=>copy(c.textContent)))
      if (c.classList.contains('language-mermaid')) diagram(pre,c.textContent)
    })
    doc.scrollTop=y
    find(false)
  } catch { doc.replaceChildren(); images=[]; outline(); status(u.error) }
}
source.oninput=()=>{
  clearTimeout(timer)
  timer=setTimeout(update,180)
}
// Replacing the entire document by pasting starts a new consent scope.
source.addEventListener('paste',()=>{
  if (source.selectionStart===0 && source.selectionEnd===source.value.length) auto.checked=false
})
function reset(text,name='') {
  if (source.value && !confirm(u.replace)) return
  clearTimeout(timer)
  timer=null
  source.value=text
  el('name').textContent=name
  auto.checked=false
  search.value=''
  mode(text?'preview':'split')
  update()
  source.scrollTop=doc.scrollTop=0
  if (!text) source.focus()
}
async function open(file) {
  if (!file) return
  if (file.size>2*1024*1024 || !/\.(md|markdown|mdown|txt)$/i.test(file.name)) return status(u.big)
  try { reset(await file.text(),file.name) } catch { status(u.error) }
}
click('open',()=>el('file').click())
el('file').onchange=e=>{open(e.target.files[0]);e.target.value=''}
for (const type of ['dragover','drop']) document.addEventListener(type,e=>{
  if (!e.dataTransfer.types.includes('Files')) return
  e.preventDefault()
  if (type==='drop') open(e.dataTransfer.files[0])
})
click('clear',()=>reset(''))
click('sample',()=>reset(['# '+u.welcome,'','> [!TIP]','> '+u.tip,'','## '+u.tasks,'',
  '- [x] Android','- [ ] iOS','','| Game | XP |','| --- | ---: |','| **Snowlings** | 120 |','| Gloplings | 95 |',
  '','~~~js','const score = [120, 95].reduce((a, b) => a + b, 0)','~~~',
  '','## Mermaid','','~~~mermaid','graph LR','  A[Markdown] --> B[HTML]','  B --> C[PDF]','~~~'].join('\n')))

function focus(on) {
  if (on) mode('preview')
  document.body.classList.toggle('md-focus',on)
  el('focus').textContent=on?u.exit:u.focus
}
click('focus',()=>focus(!document.body.classList.contains('md-focus')))
document.addEventListener('keydown',e=>{if(e.key==='Escape') focus(false)})
for (const [key,d] of [['plus',1],['minus',-1]]) click(key,()=>{
  font=Math.min(30,Math.max(13,font+d))
  doc.style.fontSize=font+'px'
})
function nextHit(step) {
  if (!hits.length) return
  current=(current+step+hits.length)%hits.length
  const range=hits[current]
  const rect=range.getBoundingClientRect()
  doc.scrollTop+=rect.top-doc.getBoundingClientRect().top-doc.clientHeight/2
  window.getSelection().removeAllRanges()
  window.getSelection().addRange(range)
  el('count').textContent=(current+1)+'/'+hits.length
}
function find(go) {
  if (go && app.dataset.mode==='source') mode('preview')
  hits=[]; current=-1; el('count').textContent=''
  if (!search.value) return
  const re=new RegExp(search.value.replace(/[.*+?^$()|[\]\\]/g,'\\$&'),'giu')
  const walk=document.createTreeWalker(doc,NodeFilter.SHOW_TEXT)
  for (let n=walk.nextNode();n && hits.length<1000;n=walk.nextNode()) {
    if (n.parentElement.closest('button,annotation,[hidden]')) continue
    for (const match of n.data.matchAll(re)) {
      const range=new Range()
      range.setStart(n,match.index);range.setEnd(n,match.index+match[0].length)
      hits.push(range)
      if (hits.length>=1000) break
    }
  }
  el('count').textContent=String(hits.length)
  if (go) nextHit(1)
}
search.oninput=()=>find(true)
search.onkeydown=e=>{if(e.key==='Enter') nextHit(e.shiftKey?-1:1)}
function clean() {
  if (timer) update()
  const out=doc.cloneNode(true)
  out.querySelectorAll('button,iframe').forEach(n=>n.remove())
  out.querySelectorAll('[hidden]').forEach(n=>n.hidden=false)
  out.querySelectorAll('[data-image]').forEach(n=>{
    const {alt,url}=images[n.dataset.image]
    if (imageType(url)!=='inline') n.replaceWith(alt)
  })
  return out.innerHTML
}
click('copy',()=>copy({'text/html':new Blob([clean()],{type:'text/html'}),
  'text/plain':new Blob([doc.innerText],{type:'text/plain'})}))
function download(type,text) {
  const a=document.createElement('a')
  a.download=(el('name').textContent.replace(/\.[^.]+$/,'')||'document')+'.'+type
  a.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}))
  a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),30000)
}
click('save',()=>download('md',source.value))
click('html',()=>download('html','<!doctype html><meta charset="utf-8"><meta name="referrer" content="no-referrer"><title>Markdown</title><style>body{max-width:48rem;margin:2rem auto;font:17px/1.6 system-ui;overflow-wrap:anywhere}img{max-width:100%}pre{overflow:auto}td,th{border:1px solid #aaa;padding:.4em}</style>'+clean()))
click('print',()=>{if(timer)update();window.print()})
mode('split')
update()
