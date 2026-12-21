import {MarkdownIt,footnote,katex,hljs} from './vendor/markdown.js?v=1'

// Never emit an image src during parsing. Even an unattached HTML document
// can trigger downloads before a later sanitizing pass runs.
export function imageType(url) {
  if (/^data:image\/(?:png|gif|webp|jpeg|avif);base64,[A-Za-z0-9+/]+=*$/i.test(url)) return 'inline'
  if (!/^https?:\/\//i.test(url)) return 'blocked'
  try {
    const u = new URL(url)
    return u.username || u.password ? 'blocked' : 'remote'
  } catch { return 'blocked' }
}

const md = new MarkdownIt({html:false, linkify:false, maxNesting:48,
  highlight(code,lang) {
    if (lang && code.length < 40000 && hljs.getLanguage(lang))
      return hljs.highlight(code,{language:lang,ignoreIllegals:true}).value
    return ''
  }
}).use(footnote).use(katex,{trust:false,output:'mathml',throwOnError:false,maxSize:20,maxExpand:500,logger:()=>{}})

md.renderer.rules.image = (tokens,i,options,env,self) => {
  const t = tokens[i]
  const id = env.images.push({url:t.attrGet('src'),alt:self.renderInlineAsText(t.children,options,env)}) - 1
  return '<span data-image="'+id+'"></span>'
}
md.renderer.rules.link_open = (tokens,i,options,env,renderer) => {
  const t = tokens[i], url = t.attrGet('href')
  if (!url.startsWith('#')) {
    if (!/^https?:\/\//i.test(url)) t.attrs = []
    else {
      t.attrSet('rel','noopener noreferrer')
      t.attrSet('target','_blank')
    }
  }
  return renderer.renderToken(tokens,i,options)
}
md.core.ruler.after('inline','tasks-and-alerts',state=>{
  const ts = state.tokens
  ts.forEach((t,i)=>{
    if (t.type !== 'inline') return
    const text = t.children[0]
    if (text?.type !== 'text') return
    if (ts[i-2]?.type === 'list_item_open') {
      const m = text.content.match(/^\[([ xX])\]\s+/)
      if (!m) return
      text.content = text.content.slice(m[0].length)
      const box = new state.Token('task','',0)
      box.content = m[1] === ' ' ? '' : ' checked'
      t.children.unshift(box)
      ts[i-2].attrSet('class','md-task')
    } else if (ts[i-2]?.type === 'blockquote_open') {
      const m = text.content.match(/^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]$/)
      if (!m) return
      ts[i-2].attrSet('class','md-alert '+m[1])
      text.type = 'alert_title'
      text.content = m[1]
    }
  })
})
md.renderer.rules.task = (ts,i)=>'<input type="checkbox" disabled'+ts[i].content+'> '
md.renderer.rules.alert_title = (ts,i)=>'<strong>'+ts[i].content+'</strong><br>'
export function render(source) {
  const env = {images:[]}
  return {html:md.render(source,env),images:env.images}
}
