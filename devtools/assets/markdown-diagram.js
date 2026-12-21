// The parent only sends diagram text. Never pass SVG back into the main document.
window.addEventListener('message',async event=>{
  if (event.source!==parent || typeof event.data?.code!=='string') return
  const code=event.data.code
  try {
    if (/%%\s*\{|^\s*---|^\s*click\s|https?:|<|@\{/im.test(code)) throw Error()
    mermaid.initialize({startOnLoad:false,securityLevel:'strict',htmlLabels:false,maxEdges:250})
    const {svg}=await mermaid.render('chart',code)
    document.body.innerHTML=svg
    document.body.style.cssText='margin:0;text-align:center;pointer-events:none'
    const resize=()=>parent.postMessage({mdHeight:document.body.getBoundingClientRect().height},'*')
    new ResizeObserver(resize).observe(document.body)
    resize()
  } catch { parent.postMessage({mdHeight:0},'*') }
},{once:true})
