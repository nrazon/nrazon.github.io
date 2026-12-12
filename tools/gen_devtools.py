# -*- coding: utf-8 -*-
"""Dev Tools bölümü (nesimapps.com/devtools): tarayıcıda çalışan geliştirici araçları, 4 dil.
Çıktı: devtools/index.html (EN), devtools/{tr,es,pt}/index.html ve her araç için <dil>/<arac>/index.html.
`devtools/assets/` ELLE yazılır (json-engine.js, json-page.js, devtools.css, vendor/cm.js); bu betik ona dokunmaz.

GİZLİ GELİŞTİRME (13.12.2026): HIDDEN = True iken her sayfa noindex,nofollow, sitemap/llms/menü/ana sayfa dışı.
Yayın günü adımları Trello 'Dev Tools bölümü' kartının son checklist'inde. Gizlilik vaadi: sayfalarda analytics.js ve Cloudflare beacon YOK
(inject_cf_beacon.py, i18n_split, seo_fix ve indexnow.yml bu klasörü atlar). Kullanım: py -3 -X utf8 tools/gen_devtools.py (build_site.py çağırır)."""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_chrome as SC  # noqa: E402

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nesimapps.com"
HIDDEN = True
LANGS = ["en", "tr", "es", "pt"]
LABEL = {"en": "EN", "tr": "TR", "es": "ES", "pt": "PT"}
OGLOC = {"en": "en_US", "tr": "tr_TR", "es": "es_ES", "pt": "pt_BR"}
V = "1"  # assets önbellek sürümü: dosyalar değişince artır

# id, simge, {dil: (ad, açıklama)}, yapıldı mı
TOOLS = [
    ("json", "{ }", {"en": ("JSON tools", "Validate, prettify, compress and sort keys. Handles megabyte-sized files."),
                     "tr": ("JSON araçları", "Doğrula, biçimlendir, sıkıştır, anahtarları sırala. Megabaytlık dosyalarda da hızlı."),
                     "es": ("Herramientas JSON", "Valida, formatea, comprime y ordena claves. Rápido incluso con archivos de varios MB."),
                     "pt": ("Ferramentas JSON", "Valide, formate, comprima e ordene chaves. Rápido mesmo com arquivos de vários MB.")}, True),
    ("base64", "64", {"en": ("Base64", "Encode and decode text and files, UTF-8 safe."), "tr": ("Base64", "Metin ve dosyayı kodla/çöz, UTF-8 güvenli."),
                      "es": ("Base64", "Codifica y decodifica texto y archivos, seguro con UTF-8."), "pt": ("Base64", "Codifique e decodifique texto e arquivos, seguro com UTF-8.")}, False),
    ("jwt", "JWT", {"en": ("JWT decoder", "Read header and payload, see expiry in your local time."), "tr": ("JWT çözücü", "Header ve payload'ı oku, süreyi yerel saatinle gör."),
                    "es": ("Decodificador JWT", "Lee header y payload y ve la caducidad en tu hora local."), "pt": ("Decodificador JWT", "Leia header e payload e veja a expiração no seu horário local.")}, False),
    ("url", "%", {"en": ("URL encode/decode", "Percent-encode and decode, split a query string into a table."), "tr": ("URL kodla/çöz", "Yüzde kodlama ve çözme, sorgu dizesini tabloya ayırma."),
                  "es": ("URL codificar/decodificar", "Codifica y decodifica, y separa la query string en una tabla."), "pt": ("URL codificar/decodificar", "Codifique e decodifique e separe a query string em uma tabela.")}, False),
    ("guid", "ID", {"en": ("GUID / UUID generator", "v4 and v7, .NET formats D, N, B, P, bulk generation."), "tr": ("GUID / UUID üretici", "v4 ve v7, .NET biçimleri D, N, B, P, toplu üretim."),
                    "es": ("Generador GUID / UUID", "v4 y v7, formatos .NET D, N, B, P, generación masiva."), "pt": ("Gerador GUID / UUID", "v4 e v7, formatos .NET D, N, B, P, geração em massa.")}, False),
    ("timestamp", "⏱", {"en": ("Unix timestamp", "Seconds or milliseconds to local time, UTC and ISO 8601, both ways."), "tr": ("Unix zaman damgası", "Saniye/milisaniye ile yerel saat, UTC ve ISO 8601, iki yönlü."),
                        "es": ("Marca de tiempo Unix", "Segundos o milisegundos a hora local, UTC e ISO 8601, en ambos sentidos."), "pt": ("Timestamp Unix", "Segundos ou milissegundos para hora local, UTC e ISO 8601, nos dois sentidos.")}, False),
    ("cron", "*/5", {"en": ("Cron", "Read an expression in plain words and see the next runs."), "tr": ("Cron", "İfadeyi cümleyle oku, sonraki çalışma saatlerini gör."),
                     "es": ("Cron", "Lee una expresión en lenguaje claro y ve las próximas ejecuciones."), "pt": ("Cron", "Leia uma expressão em linguagem simples e veja as próximas execuções.")}, False),
    ("color", "#", {"en": ("Color converter", "HEX, RGB, HSL and a WCAG contrast check."), "tr": ("Renk çevirici", "HEX, RGB, HSL ve WCAG kontrast denetimi."),
                    "es": ("Conversor de color", "HEX, RGB, HSL y comprobación de contraste WCAG."), "pt": ("Conversor de cor", "HEX, RGB, HSL e verificação de contraste WCAG.")}, False),
    ("qr", "QR", {"en": ("QR code generator", "From text or a link, download SVG or PNG."), "tr": ("QR kod üretici", "Metinden veya linkten, SVG ve PNG indir."),
                  "es": ("Generador de QR", "A partir de texto o un enlace, descarga SVG o PNG."), "pt": ("Gerador de QR", "A partir de texto ou link, baixe SVG ou PNG.")}, False),
    ("diff", "±", {"en": ("Text & JSON diff", "Line-by-line comparison with ignore options."), "tr": ("Metin ve JSON karşılaştırma", "Satır satır karşılaştırma, yok sayma seçenekleriyle."),
                   "es": ("Diferencias de texto y JSON", "Comparación línea a línea con opciones para ignorar."), "pt": ("Diferenças de texto e JSON", "Comparação linha a linha com opções para ignorar.")}, False),
]

L = {
    "en": {"home": "Dev Tools", "home_title": "Free online developer tools, private by design | Nesim Apps", "home_desc": "Free developer tools that run entirely in your browser: JSON validator and formatter, Base64, JWT, URL, UUID, timestamps and more. Nothing is uploaded.",
           "lead": "Small, fast tools that run entirely in your browser. Your data never leaves your device.", "privacy": "Your data stays in your browser. Nothing is sent to a server.",
           "soon": "Soon", "site": "nesimapps.com", "hidden": "Preview: this section is not public yet. It is hidden from the menu and search engines.", "crumb_tools": "Dev Tools",
           "json_title": "JSON validator, formatter and sorter, online and private | Nesim Apps", "json_desc": "Validate JSON with exact line and column errors, prettify, compress or sort keys. Handles megabyte-sized files in your browser; nothing is uploaded.",
           "json_lead": "Paste or open a JSON file, then validate, prettify, compress or sort its keys. Errors point to the exact line and column. Large files run in a background thread, so the page stays responsive."},
    "tr": {"home": "Dev Tools", "home_title": "Ücretsiz online geliştirici araçları, verin cihazından çıkmaz | Nesim Apps", "home_desc": "Tamamen tarayıcında çalışan ücretsiz geliştirici araçları: JSON doğrulayıcı ve biçimlendirici, Base64, JWT, URL, UUID, zaman damgası ve daha fazlası. Hiçbir şey yüklenmez.",
           "lead": "Tamamen tarayıcında çalışan küçük ve hızlı araçlar. Verin cihazından çıkmaz.", "privacy": "Verin tarayıcında kalır. Hiçbir şey sunucuya gönderilmez.",
           "soon": "Yakında", "site": "nesimapps.com", "hidden": "Önizleme: bu bölüm henüz herkese açık değil. Menüde ve arama motorlarında görünmez.", "crumb_tools": "Dev Tools",
           "json_title": "Online JSON doğrulayıcı, biçimlendirici ve sıralayıcı, verin cihazında kalır | Nesim Apps", "json_desc": "JSON'u satır ve sütun hatasıyla doğrula, biçimlendir, sıkıştır, anahtarları sırala. Megabaytlık dosyalar tarayıcında işlenir; hiçbir şey yüklenmez.",
           "json_lead": "JSON'u yapıştır ya da dosyadan aç; doğrula, biçimlendir, sıkıştır veya anahtarlarını sırala. Hatalar tam satır ve sütunu gösterir. Büyük dosyalar arka planda işlenir, sayfa donmaz."},
    "es": {"home": "Dev Tools", "home_title": "Herramientas online gratuitas para desarrolladores, privadas por diseño | Nesim Apps", "home_desc": "Herramientas gratuitas que se ejecutan por completo en tu navegador: validador y formateador JSON, Base64, JWT, URL, UUID, marcas de tiempo y más. No se sube nada.",
           "lead": "Herramientas pequeñas y rápidas que se ejecutan por completo en tu navegador. Tus datos no salen de tu dispositivo.", "privacy": "Tus datos se quedan en tu navegador. No se envía nada a ningún servidor.",
           "soon": "Pronto", "site": "nesimapps.com", "hidden": "Vista previa: esta sección aún no es pública. Está oculta del menú y de los buscadores.", "crumb_tools": "Dev Tools",
           "json_title": "Validador, formateador y ordenador JSON online y privado | Nesim Apps", "json_desc": "Valida JSON con el error exacto de línea y columna, formatea, comprime u ordena claves. Procesa archivos de varios MB en tu navegador; no se sube nada.",
           "json_lead": "Pega un JSON o abre un archivo y valídalo, formatéalo, comprímelo u ordena sus claves. Los errores señalan la línea y la columna exactas. Los archivos grandes se procesan en segundo plano y la página no se bloquea."},
    "pt": {"home": "Dev Tools", "home_title": "Ferramentas online gratuitas para desenvolvedores, privadas por design | Nesim Apps", "home_desc": "Ferramentas gratuitas que rodam inteiramente no seu navegador: validador e formatador JSON, Base64, JWT, URL, UUID, timestamps e mais. Nada é enviado.",
           "lead": "Ferramentas pequenas e rápidas que rodam inteiramente no seu navegador. Seus dados não saem do seu dispositivo.", "privacy": "Seus dados ficam no seu navegador. Nada é enviado a um servidor.",
           "soon": "Em breve", "site": "nesimapps.com", "hidden": "Prévia: esta seção ainda não é pública. Ela está oculta do menu e dos buscadores.", "crumb_tools": "Dev Tools",
           "json_title": "Validador, formatador e ordenador de JSON online e privado | Nesim Apps", "json_desc": "Valide JSON com o erro exato de linha e coluna, formate, comprima ou ordene chaves. Processa arquivos de vários MB no navegador; nada é enviado.",
           "json_lead": "Cole um JSON ou abra um arquivo e valide, formate, comprima ou ordene as chaves. Os erros apontam a linha e a coluna exatas. Arquivos grandes são processados em segundo plano e a página não trava."},
}

# JSON sayfası arayüz metinleri (betiğe <script type=application/json> olarak gömülür)
UI = {
    "en": {"in": "Input", "out": "Output", "validate": "Validate", "prettify": "Prettify", "compress": "Compress", "sort": "Sort keys", "indent": "Indent", "sp2": "2 spaces", "sp4": "4 spaces", "tab": "Tab",
           "ic": "Ignore case", "copy": "Copy", "copied": "Copied", "download": "Download", "clear": "Clear", "open": "Open file", "swap": "Use output as input", "sample": "Sample",
           "placeholder": "Paste JSON here, or drop a file", "out_placeholder": "The result appears here", "ready": "Ready. Paste JSON and pick an action.", "empty": "Paste some JSON first.",
           "running": "Working…", "fail": "Something went wrong.", "copy_fail": "Copy failed. Select the text and copy it manually.", "jump": "click to jump to it",
           "valid": "Valid JSON", "done": {"prettify": "Prettified", "compress": "Compressed", "sort": "Keys sorted"}, "at": "Line {line}, column {col}:",
           "stats": "depth {depth} · {nodes} values · {ms} ms", "kbd": "Ctrl+Enter repeats the last action",
           "big_in": "Large single-line file ({n} characters) is kept in memory. The editor shows only a preview. Run an action, or edit to discard it.",
           "big_out": "The result is very long ({n} characters). The editor shows only a preview; Copy and Download use the full result.",
           "err": {"eof": "Unexpected end of JSON: something is not closed or is missing.", "char": "Unexpected character {ch}.", "key": "Expected a property name in double quotes, found {ch}.",
                   "colon": "Expected ':' after the property name, found {ch}.", "sep": "Expected ',' or '{close}', found {ch}.", "trailing_comma": "A trailing comma is not allowed in JSON.",
                   "single_quote": "Use double quotes instead of single quotes.", "comment": "Comments are not allowed in JSON.",
                   "number": "Invalid number: no leading zeros, and digits are required after '.', '-' and 'e'.", "ctrl": "A line break or control character inside a string must be escaped (use \\n).",
                   "escape": "Invalid escape sequence in the string.", "extra": "Unexpected data after the end of the JSON, found {ch}.", "depth": "The JSON is nested too deeply."}},
    "tr": {"in": "Girdi", "out": "Çıktı", "validate": "Doğrula", "prettify": "Biçimlendir", "compress": "Sıkıştır", "sort": "Anahtarları sırala", "indent": "Girinti", "sp2": "2 boşluk", "sp4": "4 boşluk", "tab": "Tab",
           "ic": "Büyük/küçük harf yok say", "copy": "Kopyala", "copied": "Kopyalandı", "download": "İndir", "clear": "Temizle", "open": "Dosya aç", "swap": "Çıktıyı girdi yap", "sample": "Örnek",
           "placeholder": "JSON'u buraya yapıştır ya da dosya bırak", "out_placeholder": "Sonuç burada görünür", "ready": "Hazır. JSON yapıştır ve bir işlem seç.", "empty": "Önce bir JSON yapıştır.",
           "running": "İşleniyor…", "fail": "Bir şeyler ters gitti.", "copy_fail": "Kopyalanamadı. Metni seçip elle kopyala.", "jump": "yere gitmek için tıkla",
           "valid": "Geçerli JSON", "done": {"prettify": "Biçimlendirildi", "compress": "Sıkıştırıldı", "sort": "Anahtarlar sıralandı"}, "at": "Satır {line}, sütun {col}:",
           "stats": "derinlik {depth} · {nodes} değer · {ms} ms", "kbd": "Ctrl+Enter son işlemi tekrarlar",
           "big_in": "Büyük tek satırlık dosya ({n} karakter) bellekte tutuluyor. Editörde yalnız önizleme görünür. Bir işlem çalıştır ya da düzenleyerek vazgeç.",
           "big_out": "Sonuç çok uzun ({n} karakter). Editörde yalnız önizleme görünür; Kopyala ve İndir sonucun tamamını kullanır.",
           "err": {"eof": "JSON beklenmedik şekilde bitti: bir şey kapatılmamış ya da eksik.", "char": "Beklenmeyen karakter {ch}.", "key": "Çift tırnaklı bir özellik adı bekleniyordu, {ch} bulundu.",
                   "colon": "Özellik adından sonra ':' bekleniyordu, {ch} bulundu.", "sep": "',' ya da '{close}' bekleniyordu, {ch} bulundu.", "trailing_comma": "JSON'da sondaki virgüle izin yoktur.",
                   "single_quote": "Tek tırnak yerine çift tırnak kullan.", "comment": "JSON'da yorum satırına izin yoktur.",
                   "number": "Geçersiz sayı: başta sıfır olamaz; '.', '-' ve 'e' sonrasında rakam gerekir.", "ctrl": "Dizgenin içindeki satır sonu veya denetim karakteri kaçışlanmalı (\\n kullan).",
                   "escape": "Dizgede geçersiz kaçış dizisi var.", "extra": "JSON bittikten sonra beklenmeyen veri var, {ch} bulundu.", "depth": "JSON çok derin iç içe."}},
    "es": {"in": "Entrada", "out": "Salida", "validate": "Validar", "prettify": "Formatear", "compress": "Comprimir", "sort": "Ordenar claves", "indent": "Sangría", "sp2": "2 espacios", "sp4": "4 espacios", "tab": "Tab",
           "ic": "Ignorar mayúsculas", "copy": "Copiar", "copied": "Copiado", "download": "Descargar", "clear": "Borrar", "open": "Abrir archivo", "swap": "Usar salida como entrada", "sample": "Ejemplo",
           "placeholder": "Pega el JSON aquí o suelta un archivo", "out_placeholder": "El resultado aparece aquí", "ready": "Listo. Pega un JSON y elige una acción.", "empty": "Pega primero un JSON.",
           "running": "Procesando…", "fail": "Algo salió mal.", "copy_fail": "No se pudo copiar. Selecciona el texto y cópialo a mano.", "jump": "haz clic para ir al error",
           "valid": "JSON válido", "done": {"prettify": "Formateado", "compress": "Comprimido", "sort": "Claves ordenadas"}, "at": "Línea {line}, columna {col}:",
           "stats": "profundidad {depth} · {nodes} valores · {ms} ms", "kbd": "Ctrl+Enter repite la última acción",
           "big_in": "Archivo grande de una sola línea ({n} caracteres) guardado en memoria. El editor solo muestra una vista previa. Ejecuta una acción o edita para descartarlo.",
           "big_out": "El resultado es muy largo ({n} caracteres). El editor solo muestra una vista previa; Copiar y Descargar usan el resultado completo.",
           "err": {"eof": "El JSON termina de forma inesperada: falta algo o hay algo sin cerrar.", "char": "Carácter inesperado {ch}.", "key": "Se esperaba un nombre de propiedad entre comillas dobles, se encontró {ch}.",
                   "colon": "Se esperaba ':' tras el nombre de la propiedad, se encontró {ch}.", "sep": "Se esperaba ',' o '{close}', se encontró {ch}.", "trailing_comma": "JSON no permite una coma al final.",
                   "single_quote": "Usa comillas dobles en lugar de comillas simples.", "comment": "JSON no permite comentarios.",
                   "number": "Número no válido: sin ceros a la izquierda, y se necesitan dígitos tras '.', '-' y 'e'.", "ctrl": "Un salto de línea o carácter de control dentro de una cadena debe escaparse (usa \\n).",
                   "escape": "Secuencia de escape no válida en la cadena.", "extra": "Hay datos inesperados después del final del JSON, se encontró {ch}.", "depth": "El JSON está anidado a demasiada profundidad."}},
    "pt": {"in": "Entrada", "out": "Saída", "validate": "Validar", "prettify": "Formatar", "compress": "Comprimir", "sort": "Ordenar chaves", "indent": "Recuo", "sp2": "2 espaços", "sp4": "4 espaços", "tab": "Tab",
           "ic": "Ignorar maiúsculas", "copy": "Copiar", "copied": "Copiado", "download": "Baixar", "clear": "Limpar", "open": "Abrir arquivo", "swap": "Usar saída como entrada", "sample": "Exemplo",
           "placeholder": "Cole o JSON aqui ou solte um arquivo", "out_placeholder": "O resultado aparece aqui", "ready": "Pronto. Cole um JSON e escolha uma ação.", "empty": "Cole um JSON primeiro.",
           "running": "Processando…", "fail": "Algo deu errado.", "copy_fail": "Não foi possível copiar. Selecione o texto e copie manualmente.", "jump": "clique para ir ao erro",
           "valid": "JSON válido", "done": {"prettify": "Formatado", "compress": "Comprimido", "sort": "Chaves ordenadas"}, "at": "Linha {line}, coluna {col}:",
           "stats": "profundidade {depth} · {nodes} valores · {ms} ms", "kbd": "Ctrl+Enter repete a última ação",
           "big_in": "Arquivo grande de uma única linha ({n} caracteres) mantido na memória. O editor mostra apenas uma prévia. Execute uma ação ou edite para descartá-lo.",
           "big_out": "O resultado é muito longo ({n} caracteres). O editor mostra apenas uma prévia; Copiar e Baixar usam o resultado completo.",
           "err": {"eof": "O JSON termina de forma inesperada: algo não foi fechado ou está faltando.", "char": "Caractere inesperado {ch}.", "key": "Era esperado um nome de propriedade entre aspas duplas, encontrado {ch}.",
                   "colon": "Era esperado ':' depois do nome da propriedade, encontrado {ch}.", "sep": "Era esperado ',' ou '{close}', encontrado {ch}.", "trailing_comma": "JSON não permite vírgula no final.",
                   "single_quote": "Use aspas duplas em vez de aspas simples.", "comment": "JSON não permite comentários.",
                   "number": "Número inválido: sem zeros à esquerda, e são necessários dígitos depois de '.', '-' e 'e'.", "ctrl": "Uma quebra de linha ou caractere de controle dentro de uma string deve ser escapado (use \\n).",
                   "escape": "Sequência de escape inválida na string.", "extra": "Há dados inesperados depois do fim do JSON, encontrado {ch}.", "depth": "O JSON está aninhado profundamente demais."}},
}
SAMPLE = '{"name":"Nesim Apps","tags":["tools","json"],"nested":{"z":1,"a":[1,2.50,{"ok":true,"none":null}]},"id":12345678901234567890}'


def esc(s):
    return html.escape(s, quote=True)


def url(lang, tool=None):
    p = "/devtools/" + ("" if lang == "en" else lang + "/") + (tool + "/" if tool else "")
    return p


def head(lang, title, desc, tool=None, extra_css=""):
    canon = BASE + url(lang, tool)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{url(l, tool)}">\n' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}{url("en", tool)}">\n'
    robots = '<meta name="robots" content="noindex,nofollow">\n' if HIDDEN else ""
    return f"""<!doctype html>
<html lang="{lang}" data-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}<link rel="canonical" href="{canon}">
{alts}<link rel="icon" href="/logo.svg" type="image/svg+xml">
{SC.THEME_COLOR_META}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nesim Apps">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{OGLOC[lang]}">
<meta property="og:image" content="{BASE}/og-v3.png">
{SC.THEME_HEAD}
{SC.CHROME_CSS_LINK}
<link rel="stylesheet" href="/devtools/assets/devtools.css?v={V}">
{SC.THEME_JS}
</head>
"""


def bar(lang, tool=None):
    t = L[lang]
    nav = f'<a href="{url(lang)}"' + (' aria-current="page"' if tool is None else "") + f'>{t["home"]}</a><a href="{"/" if lang == "en" else "/" + lang + "/"}">{t["site"]}</a>'
    langs = "".join(f'<a href="{url(l, tool)}" hreflang="{l}"' + (' aria-current="page"' if l == lang else "") + f">{LABEL[l]}</a>" for l in LANGS)
    return SC.bar(nav, f'<div class="lang" role="navigation" aria-label="Language">{langs}</div>', SC.toggle("single", lang), nav_label=SC.MENU_LABEL[lang])


def hidden_note(lang):
    return f'<p class="hidden-note">{esc(L[lang]["hidden"])}</p>' if HIDDEN else ""


def home_page(lang):
    t = L[lang]
    cards = []
    for tid, ic, names, done in [(a, b, c, d) for a, b, c, d in TOOLS]:
        name, desc = names[lang]
        inner = f'<b><span class="ic">{esc(ic)}</span>{esc(name)}' + ("" if done else f'<span class="badge">{esc(t["soon"])}</span>') + f'</b><span class="d">{esc(desc)}</span>'
        cards.append(f'<a class="tcard" href="{url(lang, tid)}">{inner}</a>' if done else f'<div class="tcard soon">{inner}</div>')
    body = f"""<body>
{bar(lang)}
<main>
{hidden_note(lang)}
<h1>{esc(t["home"])}</h1>
<p class="lead">{esc(t["lead"])}</p>
<p class="privacy">{esc(t["privacy"])}</p>
<div class="grid">
{chr(10).join(cards)}
</div>
<footer><a href="mailto:nesim.razon@gmail.com">nesim.razon@gmail.com</a> · <a href="/site-privacy.html">Privacy</a></footer>
</main>
</body>
</html>
"""
    return head(lang, t["home_title"], t["home_desc"]) + body


def json_page(lang):
    t, u = L[lang], UI[lang]
    name = next(n[lang][0] for i, _, n, _d in TOOLS if i == "json")
    ui_json = json.dumps(dict(u, sample=SAMPLE), ensure_ascii=False).replace("</", "<\\/")
    body = f"""<body>
{bar(lang, "json")}
<main>
{hidden_note(lang)}
<p class="crumbs"><a href="{url(lang)}">{esc(t["crumb_tools"])}</a> › {esc(name)}</p>
<h1>{esc(name)}</h1>
<p class="lead">{esc(t["json_lead"])}</p>
<p class="privacy">{esc(t["privacy"])}</p>
<div class="toolbar" role="toolbar">
  <button class="btn main" data-op="validate" type="button">{esc(u["validate"])}</button>
  <button class="btn" data-op="prettify" type="button">{esc(u["prettify"])}</button>
  <button class="btn" data-op="compress" type="button">{esc(u["compress"])}</button>
  <button class="btn" data-op="sort" type="button">{esc(u["sort"])}</button>
  <span class="sep" aria-hidden="true"></span>
  <label class="opt">{esc(u["indent"])}
    <select id="indent"><option value="2">{esc(u["sp2"])}</option><option value="4">{esc(u["sp4"])}</option><option value="tab">{esc(u["tab"])}</option></select></label>
  <label class="opt"><input type="checkbox" id="ic"> {esc(u["ic"])}</label>
</div>
<div class="panes">
  <section class="pane" aria-label="{esc(u["in"])}">
    <div class="phead"><h2>{esc(u["in"])}</h2><div class="acts">
      <label class="btn sm" for="file" style="cursor:pointer">{esc(u["open"])}</label><input id="file" type="file" accept=".json,.txt,application/json,text/plain" hidden>
      <button class="btn sm" id="sample" type="button">{esc(u["sample"])}</button>
      <button class="btn sm" id="copyIn" type="button">{esc(u["copy"])}</button>
      <button class="btn sm" id="clear" type="button">{esc(u["clear"])}</button></div></div>
    <div class="banner" id="inBanner" hidden></div>
    <div class="ed" id="in"></div>
  </section>
  <section class="pane" aria-label="{esc(u["out"])}">
    <div class="phead"><h2>{esc(u["out"])}</h2><div class="acts">
      <button class="btn sm" id="swap" type="button">{esc(u["swap"])}</button>
      <button class="btn sm" id="copyOut" type="button">{esc(u["copy"])}</button>
      <button class="btn sm" id="dl" type="button">{esc(u["download"])}</button></div></div>
    <div class="banner" id="outBanner" hidden></div>
    <div class="ed" id="out"></div>
  </section>
</div>
<div class="status" id="status" role="status" aria-live="polite"></div>
<p class="lead" style="margin-top:12px;font-size:14px"><span class="kbd">Ctrl</span> + <span class="kbd">Enter</span> · {esc(u["kbd"])}</p>
<footer><a href="mailto:nesim.razon@gmail.com">nesim.razon@gmail.com</a> · <a href="/site-privacy.html">Privacy</a></footer>
</main>
<script type="application/json" id="i18n">{ui_json}</script>
<script type="module" src="/devtools/assets/json-page.js?v={V}"></script>
</body>
</html>
"""
    return head(lang, t["json_title"], t["json_desc"], "json") + body


def write(path, content):
    full = os.path.join(G, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8", newline="\n").write(content)


def main():
    n = 0
    for lang in LANGS:
        base = "devtools" + ("" if lang == "en" else "/" + lang)
        write(base + "/index.html", home_page(lang))
        write(base + "/json/index.html", json_page(lang))
        n += 2
    print("gen_devtools:", n, "sayfa", "(GİZLİ: noindex)" if HIDDEN else "(YAYINDA)")


if __name__ == "__main__":
    main()
