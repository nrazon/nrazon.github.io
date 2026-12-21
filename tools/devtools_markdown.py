"""Markdown viewer copy, controls and FAQ for the Dev Tools generator."""
from html import escape

LANGS = ("en", "tr", "es", "pt")
UI = {lang: {} for lang in LANGS}


def labels(key, *values):
    for lang, value in zip(LANGS, values, strict=True):
        UI[lang][key] = value


labels("name", "Markdown viewer & editor", "Markdown görüntüleyici ve editör", "Visor y editor de Markdown", "Leitor e editor de Markdown")
labels("lead", "Drop a .md file here or paste Markdown. Read, edit and print with a live preview.",
       "Bir .md dosyası sürükle veya Markdown metni yapıştır. Canlı önizlemeyle oku, düzenle ve yazdır.",
       "Arrastra un archivo .md o pega Markdown. Lee, edita e imprime con vista previa en vivo.",
       "Arraste um arquivo .md ou cole Markdown. Leia, edite e imprima com prévia em tempo real.")
labels("privacy", "Your document stays in this tab. External images are off by default.",
       "Belgen bu sekmede işlenir. Harici görseller başlangıçta kapalıdır.",
       "El documento se procesa en esta pestaña. Las imágenes externas están desactivadas por defecto.",
       "O documento é processado nesta aba. Imagens externas começam desativadas.")
labels("open", "Open file", "Dosya aç", "Abrir archivo", "Abrir arquivo")
labels("sample", "Example", "Örnek", "Ejemplo", "Exemplo")
labels("clear", "Clear", "Temizle", "Borrar", "Limpar")
labels("preview", "Preview", "Önizleme", "Vista previa", "Prévia")
labels("split", "Split", "Yan yana", "Dividir", "Dividir")
labels("source", "Source", "Kaynak", "Código", "Fonte")
labels("toc", "Contents", "İçindekiler", "Índice", "Sumário")
labels("images", "Load external images", "Harici görselleri yükle", "Cargar imágenes externas", "Carregar imagens externas")
labels("info", "Loading an image contacts its server, which can see your IP and the image URL. Only load images from sources you trust.",
       "Görsel yüklendiğinde görselin sunucusu IP adresini ve görsel adresini görebilir. Yalnızca güvendiğin kaynaklardan görsel yükle.",
       "Al cargar una imagen, su servidor puede ver tu IP y la URL de la imagen. Usa solo fuentes de confianza.",
       "Ao carregar uma imagem, o servidor dela pode ver seu IP e a URL da imagem. Use apenas fontes de confiança.")
labels("load", "Load image", "Görseli yükle", "Cargar imagen", "Carregar imagem")
labels("blocked", "Image unavailable", "Görsel kullanılamıyor", "Imagen no disponible", "Imagem indisponível")
labels("copy", "Copy", "Kopyala", "Copiar", "Copiar")
labels("copyRich", "Copy formatted text", "Biçimli metni kopyala", "Copiar texto con formato", "Copiar texto formatado")
labels("copied", "Copied", "Kopyalandı", "Copiado", "Copiado")
labels("download", "Download", "İndir", "Descargar", "Baixar")
labels("print", "Print / PDF", "Yazdır / PDF", "Imprimir / PDF", "Imprimir / PDF")
labels("focus", "Reading mode", "Okuma modu", "Modo lectura", "Modo leitura")
labels("exit", "Exit", "Çık", "Salir", "Sair")
labels("font", "Text size", "Yazı boyutu", "Tamaño del texto", "Tamanho do texto")
labels("search", "Find in preview", "Önizlemede ara", "Buscar en la vista previa", "Buscar na prévia")
labels("paste", "Paste Markdown or drop a file…", "Markdown yapıştır veya dosya sürükle…", "Pega Markdown o arrastra un archivo…", "Cole Markdown ou arraste um arquivo…")
labels("error", "Could not complete this action.", "İşlem tamamlanamadı.", "No se pudo completar la acción.", "Não foi possível concluir a ação.")
labels("replace", "Replace the current text?", "Mevcut metin değiştirilsin mi?", "¿Reemplazar el texto actual?", "Substituir o texto atual?")
labels("empty", "No headings", "Başlık yok", "Sin títulos", "Sem títulos")
labels("big", "Open a text file up to 2 MB.", "En fazla 2 MB boyutunda metin dosyası aç.", "Abre un archivo de texto de hasta 2 MB.", "Abra um arquivo de texto de até 2 MB.")
labels("welcome", "My game notes", "Oyun notlarım", "Notas de mi juego", "Notas do meu jogo")
labels("tasks", "Release checklist", "Yayın listesi", "Lista de publicación", "Lista de lançamento")
labels("tip", "Try the reading mode.", "Okuma modunu dene.", "Prueba el modo lectura.", "Experimente o modo leitura.")
labels("q1", "Do you save my files?", "Dosyalarımı kaydediyor musunuz?", "¿Guardan mis archivos?", "Vocês salvam meus arquivos?")
labels("a1", "No. The editor works in memory. Download your changes before closing the tab.",
       "Hayır. Editör bellekte çalışır. Sekmeyi kapatmadan önce değişikliklerini indir.",
       "No. El editor trabaja en memoria. Descarga los cambios antes de cerrar la pestaña.",
       "Não. O editor usa a memória. Baixe as alterações antes de fechar a aba.")
labels("q2", "Why are some images hidden?", "Bazı görseller neden gizli?", "¿Por qué se ocultan algunas imágenes?", "Por que algumas imagens ficam ocultas?")
labels("q3", "How do I save a PDF?", "Nasıl PDF kaydederim?", "¿Cómo guardo un PDF?", "Como salvo em PDF?")
labels("a3", "Choose Print / PDF, then Save as PDF in your browser.", "Yazdır / PDF düğmesine basıp tarayıcıda PDF olarak kaydet seçeneğini seç.",
       "Pulsa Imprimir / PDF y elige Guardar como PDF en el navegador.", "Clique em Imprimir / PDF e escolha Salvar como PDF no navegador.")
labels("about", "Open a README with tables, checklists, code, footnotes, formulas and Mermaid diagrams. Raw HTML is displayed as text.",
       "README dosyalarındaki tabloları, görev listelerini, kodları, dipnotları, formülleri ve Mermaid diyagramlarını oku. Ham HTML metin olarak gösterilir.",
       "Lee archivos README con tablas, tareas, código, notas al pie, fórmulas y diagramas Mermaid. El HTML se muestra como texto.",
       "Leia arquivos README com tabelas, tarefas, código, notas de rodapé, fórmulas e diagramas Mermaid. O HTML aparece como texto.")

SEO = {lang: dict(about=u["about"], faq=[(u["q1"], u["a1"]), (u["q2"], u["info"]), (u["q3"], u["a3"])])
       for lang, u in UI.items()}


def controls(lang):
    u = {k: escape(v) for k, v in UI[lang].items()}
    return f"""
<section id="md" data-mode="split">
  <div class="toolbar md-files">
    <input hidden id="md-file" type="file" accept=".md,.markdown,.mdown,.txt,text/markdown,text/plain">
    <button class="btn main" id="md-open">{u['open']}</button>
    <button class="btn" id="md-sample">{u['sample']}</button>
    <button class="btn" id="md-clear">{u['clear']}</button>
    <span id="md-name"></span>
    <label class="md-switch"><input type="checkbox" role="switch" id="md-images" autocomplete="off">{u['images']}</label>
    <details id="md-info"><summary aria-label="{u['info']}">ⓘ</summary><p>{u['info']}</p></details>
  </div>
  <div class="toolbar md-view">
    <div class="md-modes">{''.join(f'<button class="btn" data-view="{k}">{u[k]}</button>' for k in ('source','split','preview'))}</div>
    <select id="md-toc" aria-label="{u['toc']}"></select>
    <input id="md-search" type="search" placeholder="{u['search']}" aria-label="{u['search']}">
    <span id="md-count"></span>
    <button class="btn" aria-label="{u['font']} −" id="md-minus">A−</button>
    <button class="btn" aria-label="{u['font']} +" id="md-plus">A+</button>
    <button class="btn" id="md-focus">{u['focus']}</button>
  </div>
  <div class="md-panes">
    <textarea spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" id="md-source" aria-label="{u['source']}" placeholder="{u['paste']}"></textarea>
    <article id="md-doc" tabindex="0" aria-label="{u['preview']}" data-empty="{u['paste']}"></article>
  </div>
  <div class="toolbar md-export">
    <button class="btn" id="md-copy">{u['copyRich']}</button>
    <button class="btn" id="md-save">{u['download']} .md</button>
    <button class="btn" id="md-html">{u['download']} HTML</button>
    <button class="btn" id="md-print">{u['print']}</button>
    <span role="status" id="md-status"></span>
  </div>
</section>"""

