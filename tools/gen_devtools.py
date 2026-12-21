# -*- coding: utf-8 -*-
"""Dev Tools bölümü (nesimapps.com/devtools): tarayıcıda çalışan geliştirici araçları, 4 dil.
Çıktı: devtools/index.html (EN), devtools/{tr,es,pt}/index.html ve her araç için <dil>/<arac>/index.html.
`devtools/assets/` ELLE yazılır (json-engine.js, json-page.js, devtools.css, vendor/cm.js); bu betik ona dokunmaz.

YAYINDA (13.12.2026; önceki gizli geliştirme dönemi bitti). HIDDEN = True olursa her sayfa noindex,nofollow, sitemap/llms/menü/ana sayfa dışı.
Yayın günü adımları Trello 'Dev Tools bölümü' kartının son checklist'inde. Gizlilik vaadi: sayfalarda analytics.js ve Cloudflare beacon YOK
(inject_cf_beacon.py, i18n_split ve seo_fix bu klasörü atlar; indexnow.yml artık atlamaz). Kullanım: py -3 -X utf8 tools/gen_devtools.py (build_site.py çağırır)."""
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_chrome as SC  # noqa: E402
import devtools_texts as TX
import devtools_markdown as MD
import devtools_seo as SEOX  # noqa: E402

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nesimapps.com"
HIDDEN = False
LANGS = ["en", "tr", "es", "pt"]
LABEL = {"en": "EN", "tr": "TR", "es": "ES", "pt": "PT"}
OGLOC = {"en": "en_US", "tr": "tr_TR", "es": "es_ES", "pt": "pt_BR"}
V = "24"  # assets önbellek sürümü: dosyalar değişince artır

# id, simge, {dil: (ad, açıklama)}, yapıldı mı
TOOLS = [
    ("json", "{ }", {"en": ("JSON tools", "Validate, prettify, compress and sort keys. Handles megabyte-sized files."),
                     "tr": ("JSON araçları", "Doğrula, biçimlendir, sıkıştır, anahtarları sırala. Megabaytlık dosyalarda da hızlı."),
                     "es": ("Herramientas JSON", "Valida, formatea, comprime y ordena claves. Rápido incluso con archivos de varios MB."),
                     "pt": ("Ferramentas JSON", "Valide, formate, comprima e ordene chaves. Rápido mesmo com arquivos de vários MB.")}, True),
    ("base64", "64", {"en": ("Base64", "Encode and decode text and files, UTF-8 safe."), "tr": ("Base64", "Metin ve dosyayı kodla/çöz, UTF-8 güvenli."),
                      "es": ("Base64", "Codifica y decodifica texto y archivos, seguro con UTF-8."), "pt": ("Base64", "Codifique e decodifique texto e arquivos, seguro com UTF-8.")}, True),
    ("jwt", "JWT", {"en": ("JWT decoder", "Read header and payload, see expiry in your local time."), "tr": ("JWT çözücü", "Header ve payload'ı oku, süreyi yerel saatinle gör."),
                    "es": ("Decodificador JWT", "Lee header y payload y ve la caducidad en tu hora local."), "pt": ("Decodificador JWT", "Leia header e payload e veja a expiração no seu horário local.")}, True),
    ("url", "%", {"en": ("URL encode/decode", "Percent-encode and decode, split a query string into a table."), "tr": ("URL kodla/çöz", "Yüzde kodlama ve çözme, sorgu dizesini tabloya ayırma."),
                  "es": ("URL codificar/decodificar", "Codifica y decodifica, y separa la query string en una tabla."), "pt": ("URL codificar/decodificar", "Codifique e decodifique e separe a query string em uma tabela.")}, True),
    ("guid", "ID", {"en": ("GUID / UUID generator", "v4 and v7, .NET formats D, N, B, P, bulk generation."), "tr": ("GUID / UUID üretici", "v4 ve v7, .NET biçimleri D, N, B, P, toplu üretim."),
                    "es": ("Generador GUID / UUID", "v4 y v7, formatos .NET D, N, B, P, generación masiva."), "pt": ("Gerador GUID / UUID", "v4 e v7, formatos .NET D, N, B, P, geração em massa.")}, True),
    ("timestamp", "⏱", {"en": ("Unix timestamp", "Seconds or milliseconds to local time, UTC and ISO 8601, both ways."), "tr": ("Unix zaman damgası", "Saniye/milisaniye ile yerel saat, UTC ve ISO 8601, iki yönlü."),
                        "es": ("Marca de tiempo Unix", "Segundos o milisegundos a hora local, UTC e ISO 8601, en ambos sentidos."), "pt": ("Timestamp Unix", "Segundos ou milissegundos para hora local, UTC e ISO 8601, nos dois sentidos.")}, True),
    ("cron", "*/5", {"en": ("Cron", "Read an expression in plain words and see the next runs."), "tr": ("Cron", "İfadeyi cümleyle oku, sonraki çalışma saatlerini gör."),
                     "es": ("Cron", "Lee una expresión en lenguaje claro y ve las próximas ejecuciones."), "pt": ("Cron", "Leia uma expressão em linguagem simples e veja as próximas execuções.")}, True),
    ("color", "#", {"en": ("Color converter", "HEX, RGB, HSL and a WCAG contrast check."), "tr": ("Renk çevirici", "HEX, RGB, HSL ve WCAG kontrast denetimi."),
                    "es": ("Conversor de color", "HEX, RGB, HSL y comprobación de contraste WCAG."), "pt": ("Conversor de cor", "HEX, RGB, HSL e verificação de contraste WCAG.")}, True),
    ("qr", "QR", {"en": ("QR code generator", "From text or a link, download SVG or PNG."), "tr": ("QR kod üretici", "Metinden veya linkten, SVG ve PNG indir."),
                  "es": ("Generador de QR", "A partir de texto o un enlace, descarga SVG o PNG."), "pt": ("Gerador de QR", "A partir de texto ou link, baixe SVG ou PNG.")}, True),
    ("diff", "±", {"en": ("Text & JSON diff", "Line-by-line comparison with ignore options."), "tr": ("Metin ve JSON karşılaştırma", "Satır satır karşılaştırma, yok sayma seçenekleriyle."),
                   "es": ("Diferencias de texto y JSON", "Comparación línea a línea con opciones para ignorar."), "pt": ("Diferenças de texto e JSON", "Comparação linha a linha com opções para ignorar.")}, True),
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
           "big_doc_in": "Large file ({n} characters) is kept in memory. The editor shows only the first {lines} lines. Run an action, or edit to discard the rest.", "big_doc_out": "The result is large ({n} characters). The editor shows only the first {lines} lines; Copy and Download use the full result.", "big_in": "Large single-line file ({n} characters) is kept in memory. The editor shows only a preview. Run an action, or edit to discard it.",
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
           "big_doc_in": "Büyük dosya ({n} karakter) bellekte tutuluyor. Editörde yalnız ilk {lines} satır görünür. Bir işlem çalıştır ya da düzenleyerek geri kalanından vazgeç.", "big_doc_out": "Sonuç büyük ({n} karakter). Editörde yalnız ilk {lines} satır görünür; Kopyala ve İndir sonucun tamamını kullanır.", "big_in": "Büyük tek satırlık dosya ({n} karakter) bellekte tutuluyor. Editörde yalnız önizleme görünür. Bir işlem çalıştır ya da düzenleyerek vazgeç.",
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
           "big_doc_in": "Archivo grande ({n} caracteres) guardado en memoria. El editor solo muestra las primeras {lines} líneas. Ejecuta una acción o edita para descartar el resto.", "big_doc_out": "El resultado es grande ({n} caracteres). El editor solo muestra las primeras {lines} líneas; Copiar y Descargar usan el resultado completo.", "big_in": "Archivo grande de una sola línea ({n} caracteres) guardado en memoria. El editor solo muestra una vista previa. Ejecuta una acción o edita para descartarlo.",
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
           "big_doc_in": "Arquivo grande ({n} caracteres) mantido na memória. O editor mostra apenas as primeiras {lines} linhas. Execute uma ação ou edite para descartar o restante.", "big_doc_out": "O resultado é grande ({n} caracteres). O editor mostra apenas as primeiras {lines} linhas; Copiar e Baixar usam o resultado completo.", "big_in": "Arquivo grande de uma única linha ({n} caracteres) mantido na memória. O editor mostra apenas uma prévia. Execute uma ação ou edite para descartá-lo.",
           "big_out": "O resultado é muito longo ({n} caracteres). O editor mostra apenas uma prévia; Copiar e Baixar usam o resultado completo.",
           "err": {"eof": "O JSON termina de forma inesperada: algo não foi fechado ou está faltando.", "char": "Caractere inesperado {ch}.", "key": "Era esperado um nome de propriedade entre aspas duplas, encontrado {ch}.",
                   "colon": "Era esperado ':' depois do nome da propriedade, encontrado {ch}.", "sep": "Era esperado ',' ou '{close}', encontrado {ch}.", "trailing_comma": "JSON não permite vírgula no final.",
                   "single_quote": "Use aspas duplas em vez de aspas simples.", "comment": "JSON não permite comentários.",
                   "number": "Número inválido: sem zeros à esquerda, e são necessários dígitos depois de '.', '-' e 'e'.", "ctrl": "Uma quebra de linha ou caractere de controle dentro de uma string deve ser escapado (use \\n).",
                   "escape": "Sequência de escape inválida na string.", "extra": "Há dados inesperados depois do fim do JSON, encontrado {ch}.", "depth": "O JSON está aninhado profundamente demais."}},
}
TOOLS.append(("markdown", "M↓", {lang: (u["name"], u["lead"]) for lang, u in MD.UI.items()}, True))
SEOX.SEO["markdown"] = MD.SEO
for _l in L:
    _md = MD.UI[_l]
    L[_l].update(md_title=_md["name"] + " | Nesim Apps", md_desc=_md["lead"] + " " + _md["privacy"], md_lead=_md["lead"])
    L[_l].update(TX.EXTRA[_l])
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
{about_html(lang, "json")}<footer><a href="mailto:nesim.razon@gmail.com">nesim.razon@gmail.com</a> · <a href="/site-privacy.html">Privacy</a></footer>
</main>
<script type="application/json" id="i18n">{ui_json}</script>
<script type="module" src="/devtools/assets/json-page.js?v={V}"></script>
</body>
</html>
"""
    return head(lang, t["json_title"], t["json_desc"], "json") + body


RELATED = {"json": ["json_big_numbers", "json_regex_freeze"], "qr": ["qr_utf8_encoder"], "guid": ["uuid_v4_v7"], "diff": ["myers_diff"], "cron": ["cron_dst"]}
RELATED_HEAD = {"en": "Read the story behind it", "tr": "Arkasındaki hikâye", "es": "La historia detrás", "pt": "A história por trás"}
BLOG_DIRS = {"en": "blog", "tr": "tr/yazilar", "es": "es/blog", "pt": "pt/blog"}


def related_html(lang, tool):
    """Aracın arkasındaki blog yazılarına geri bağlantı (yazı dosyasındaki dil başlığı + adres)."""
    mods = RELATED.get(tool)
    if not mods:
        return ""
    import importlib
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog"))
    items = []
    for m in mods:
        c = importlib.import_module(m).POST[lang]
        items.append(f'<li><a href="/{BLOG_DIRS[lang]}/{c["slug"]}/">{esc(c["title"])}</a></li>')
    return f'<h2>{esc(RELATED_HEAD[lang])}</h2>\n<ul>{"".join(items)}</ul>\n'


def about_html(lang, tool):
    """Görünür açıklama + SSS bölümü ve aynı içeriğin JSON-LD'si (WebApplication + FAQPage)."""
    d = SEOX.SEO[tool][lang]
    ah, fh = SEOX.HEAD[lang]
    faq = "".join(f"<h3>{esc(q)}</h3>\n<p>{esc(a)}</p>\n" for q, a in d["faq"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": tool_name(lang, tool), "url": BASE + url(lang, tool), "description": d["about"], "applicationCategory": "DeveloperApplication",
         "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "inLanguage": lang, "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": "Nesim Apps", "url": BASE + "/"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}]}
    ldj = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    return (f'<section class="about"><h2>{esc(ah)}</h2>\n<p>{esc(d["about"])}</p>\n{related_html(lang, tool)}<h2>{esc(fh)}</h2>\n{faq}</section>\n'
            f'<script type="application/ld+json">{ldj}</script>\n')


def tool_shell(lang, tool, title_key, desc_key, lead_key, name, main_html, ui, scripts):
    t = L[lang]
    if tool == "markdown":
        t = dict(t, privacy=ui["privacy"])
    ui_json = json.dumps(ui, ensure_ascii=False).replace("</", "<\\/")
    body = f"""<body>
{bar(lang, tool)}
<main>
{hidden_note(lang)}
<p class="crumbs"><a href="{url(lang)}">{esc(t["crumb_tools"])}</a> › {esc(name)}</p>
<h1>{esc(name)}</h1>
<p class="lead">{esc(t[lead_key])}</p>
<p class="privacy">{esc(t["privacy"])}</p>
{main_html}
{about_html(lang, tool)}<footer><a href="mailto:nesim.razon@gmail.com">nesim.razon@gmail.com</a> · <a href="/site-privacy.html">Privacy</a></footer>
</main>
<script type="application/json" id="i18n">{ui_json}</script>
{scripts}
</body>
</html>
"""
    return head(lang, t[title_key], t[desc_key], tool) + body


def tool_name(lang, tid):
    return next(n[lang][0] for i, _, n, _d in TOOLS if i == tid)


def b64_page(lang):
    c, u = TX.COMMON[lang], TX.UI_B64[lang]
    ui = dict(c, **u)
    main = f"""<div class="toolbar" role="toolbar">
  <button class="btn main" data-op="encode" type="button">{esc(u["encode"])}</button>
  <button class="btn" data-op="decode" type="button">{esc(u["decode"])}</button>
  <span class="sep" aria-hidden="true"></span>
  <label class="opt"><input type="checkbox" id="urlsafe"> {esc(u["urlsafe"])}</label>
  <label class="opt"><input type="checkbox" id="nopad"> {esc(u["nopad"])}</label>
</div>
<div class="panes">
  <section class="pane" aria-label="{esc(c["in"])}">
    <div class="phead"><h2>{esc(c["in"])}</h2><div class="acts">
      <label class="btn sm" for="file" style="cursor:pointer">{esc(c["open"])}</label><input id="file" type="file" hidden>
      <button class="btn sm" id="sample" type="button">{esc(c["sample"])}</button>
      <button class="btn sm" id="copyIn" type="button">{esc(c["copy"])}</button>
      <button class="btn sm" id="clear" type="button">{esc(c["clear"])}</button></div></div>
    <div class="banner" id="inBanner" hidden></div>
    <div class="ed" id="in"></div>
  </section>
  <section class="pane" aria-label="{esc(c["out"])}">
    <div class="phead"><h2>{esc(c["out"])}</h2><div class="acts">
      <button class="btn sm" id="swap" type="button">{esc(u["swap"])}</button>
      <button class="btn sm" id="copyOut" type="button">{esc(c["copy"])}</button>
      <button class="btn sm" id="dl" type="button">{esc(c["download"])}</button></div></div>
    <div class="banner" id="outBanner" hidden></div>
    <div class="ed" id="out"></div>
  </section>
</div>
<div class="status" id="status" role="status" aria-live="polite"></div>"""
    scripts = (f'<script src="/devtools/assets/base64-engine.js?v={V}"></script>\n'
               f'<script type="module" src="/devtools/assets/base64-page.js?v={V}"></script>')
    return tool_shell(lang, "base64", "b64_title", "b64_desc", "b64_lead", tool_name(lang, "base64"), main, ui, scripts)


def jwt_page(lang):
    c, u = TX.COMMON[lang], TX.UI_JWT[lang]
    ui = dict(c, **u)
    main = f"""<section aria-label="{esc(u["token"])}">
  <div class="phead"><h2>{esc(u["token"])}</h2><div class="acts">
    <button class="btn sm" id="sample" type="button">{esc(c["sample"])}</button>
    <button class="btn sm" id="copyTok" type="button">{esc(c["copy"])}</button>
    <button class="btn sm" id="clear" type="button">{esc(c["clear"])}</button></div></div>
  <div class="ed tok" id="tok"></div>
</section>
<div class="status" id="status" role="status" aria-live="polite"></div>
<div id="result" hidden>
  <p class="notice">{esc(u["notverified"])}</p>
  <div class="card2"><h2>{esc(u["claims"])} <span class="pill" id="badge"></span></h2><div id="claims"></div></div>
  <div class="panes">
    <section class="pane" aria-label="{esc(u["header"])}">
      <div class="phead"><h2>{esc(u["header"])}</h2><div class="acts"><button class="btn sm" id="copyHdr" type="button">{esc(u["copy_hdr"])}</button></div></div>
      <div class="ed short" id="hdr"></div>
    </section>
    <section class="pane" aria-label="{esc(u["payload"])}">
      <div class="phead"><h2>{esc(u["payload"])}</h2><div class="acts"><button class="btn sm" id="copyPay" type="button">{esc(u["copy_pay"])}</button></div></div>
      <div class="ed short" id="pay"></div>
    </section>
  </div>
  <div class="card2"><h2>{esc(u["signature"])} <span class="dim" id="sigmeta" style="text-transform:none;letter-spacing:0;font-weight:600"></span></h2><div class="sig" id="sig"></div></div>
</div>"""
    scripts = (f'<script src="/devtools/assets/json-engine.js?v={V}"></script>\n<script src="/devtools/assets/base64-engine.js?v={V}"></script>\n'
               f'<script src="/devtools/assets/jwt-engine.js?v={V}"></script>\n<script type="module" src="/devtools/assets/jwt-page.js?v={V}"></script>')
    return tool_shell(lang, "jwt", "jwt_title", "jwt_desc", "jwt_lead", tool_name(lang, "jwt"), main, ui, scripts)


def url_page(lang):
    c, u = TX.COMMON[lang], TX.UI_URL[lang]
    ui = dict(c, **u, big_out=TX.UI_B64[lang]["big_out"])
    main = f"""<div class="toolbar" role="toolbar">
  <button class="btn main" data-op="encode" type="button">{esc(u["encode"])}</button>
  <button class="btn" data-op="decode" type="button">{esc(u["decode"])}</button>
  <span class="sep" aria-hidden="true"></span>
  <label class="opt">{esc(u["mode"])}
    <select id="mode"><option value="component">{esc(u["m_component"])}</option><option value="uri">{esc(u["m_uri"])}</option></select></label>
  <label class="opt"><input type="checkbox" id="plus"> {esc(u["plus"])}</label>
</div>
<div class="panes">
  <section class="pane" aria-label="{esc(c["in"])}">
    <div class="phead"><h2>{esc(c["in"])}</h2><div class="acts">
      <button class="btn sm" id="sample" type="button">{esc(c["sample"])}</button>
      <button class="btn sm" id="copyIn" type="button">{esc(c["copy"])}</button>
      <button class="btn sm" id="clear" type="button">{esc(c["clear"])}</button></div></div>
    <div class="ed" id="in"></div>
  </section>
  <section class="pane" aria-label="{esc(c["out"])}">
    <div class="phead"><h2>{esc(c["out"])}</h2><div class="acts">
      <button class="btn sm" id="swap" type="button">{esc(u["swap"])}</button>
      <button class="btn sm" id="copyOut" type="button">{esc(c["copy"])}</button>
      <button class="btn sm" id="dl" type="button">{esc(c["download"])}</button></div></div>
    <div class="banner" id="outBanner" hidden></div>
    <div class="ed" id="out"></div>
  </section>
</div>
<div class="status" id="status" role="status" aria-live="polite"></div>
<div class="card2" id="analysis" hidden></div>"""
    scripts = (f'<script src="/devtools/assets/url-engine.js?v={V}"></script>\n'
               f'<script type="module" src="/devtools/assets/url-page.js?v={V}"></script>')
    return tool_shell(lang, "url", "url_title", "url_desc", "url_lead", tool_name(lang, "url"), main, ui, scripts)


def guid_page(lang):
    c, u = TX.COMMON[lang], TX.UI_GUID[lang]
    ui = dict(c, **u)
    def sel(i, label, opts):
        return f'<label class="opt">{esc(label)} <select id="{i}">' + "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in opts) + "</select></label>"
    main = f"""<div class="toolbar" role="toolbar">
  <button class="btn main" data-gen type="button">{esc(u["generate"])}</button>
  <span class="sep" aria-hidden="true"></span>
  {sel("ver", u["version"], [("4", u["v4"]), ("7", u["v7"])])}
  {sel("fmt", u["format"], [("D", u["f_D"]), ("N", u["f_N"]), ("B", u["f_B"]), ("P", u["f_P"])])}
  {sel("case", u["case"], [("lower", u["lower"]), ("upper", u["upper"])])}
  <label class="opt">{esc(u["count"])} <input type="number" id="count" min="1" max="1000" value="1" inputmode="numeric"></label>
  {sel("sep", u["sep"], [("nl", u["s_nl"]), ("comma", u["s_comma"]), ("json", u["s_json"])])}
</div>
<section class="pane" aria-label="{esc(c["out"])}">
  <div class="phead"><h2>{esc(c["out"])}</h2><div class="acts">
    <button class="btn sm" data-gen type="button">{esc(u["regen"])}</button>
    <button class="btn sm" id="copyOut" type="button">{esc(c["copy"])}</button>
    <button class="btn sm" id="dl" type="button">{esc(c["download"])}</button></div></div>
  <div class="ed guid" id="out"></div>
</section>
<div class="status" id="status" role="status" aria-live="polite"></div>
<p class="lead" style="margin-top:12px;font-size:14px">{esc(u["hint"])}</p>"""
    scripts = (f'<script src="/devtools/assets/guid-engine.js?v={V}"></script>\n'
               f'<script type="module" src="/devtools/assets/guid-page.js?v={V}"></script>')
    return tool_shell(lang, "guid", "guid_title", "guid_desc", "guid_lead", tool_name(lang, "guid"), main, ui, scripts)


def ts_page(lang):
    c, u = TX.COMMON[lang], TX.UI_TS[lang]
    ui = dict(c, **u)
    main = f"""<div class="card2"><h2>{esc(u["now_h"])}</h2>
  <div class="nowbar"><div class="big"><small>{esc(u["now_s"])}</small><button type="button" class="copyv" id="nowS"></button></div>
  <div class="big"><small>{esc(u["now_ms"])}</small><button type="button" class="copyv" id="nowMs"></button></div>
  <label class="opt" style="margin-left:auto">{esc(u["tz"])} <select id="tz"></select></label></div></div>
<p class="dim" style="margin:-6px 0 12px;font-size:13.5px">{esc(u["hint"])}</p>
<div class="two">
  <section class="card2"><h2>{esc(u["a_h"])}</h2>
    <div class="frm"><input class="field mono" id="ts" type="text" inputmode="decimal" placeholder="{esc(u["a_ph"])}" autocomplete="off" spellcheck="false">
      <select id="unit"><option value="auto">{esc(u["u_auto"])}</option><option value="s">{esc(u["u_s"])}</option><option value="ms">{esc(u["u_ms"])}</option><option value="us">{esc(u["u_us"])}</option><option value="ns">{esc(u["u_ns"])}</option></select>
      <button class="btn sm" id="nowA" type="button">{esc(u["use_now"])}</button></div>
    <p class="errline" id="ea"></p><div id="ra"></div></section>
  <section class="card2"><h2>{esc(u["b_h"])}</h2>
    <div class="frm"><input class="field mono" id="dt" type="text" placeholder="{esc(u["b_ph"])}" autocomplete="off" spellcheck="false">
      <input class="field" id="pick" type="datetime-local" step="1" aria-label="{esc(u["pick"])}" style="flex:0 1 210px">
      <button class="btn sm" id="nowB" type="button">{esc(u["use_now"])}</button></div>
    <p class="errline" id="eb" style="color:var(--dim)"></p><div id="rb"></div></section>
</div>"""
    scripts = (f'<script src="/devtools/assets/timestamp-engine.js?v={V}"></script>\n'
               f'<script type="module" src="/devtools/assets/timestamp-page.js?v={V}"></script>')
    return tool_shell(lang, "timestamp", "ts_title", "ts_desc", "ts_lead", tool_name(lang, "timestamp"), main, ui, scripts)


def cron_page(lang):
    c, u = TX.COMMON[lang], TX.UI_CRON[lang]
    ui = dict(c, **u)
    main = f"""<div class="frm"><input class="field exprbox" id="expr" type="text" placeholder="{esc(u["ph"])}" aria-label="{esc(u["expr"])}" autocomplete="off" spellcheck="false" autocapitalize="off">
  <select id="preset" aria-label="{esc(u["preset"])}"></select></div>
<div class="toolbar"><label class="opt">{esc(u["tz"])} <select id="tz"></select></label>
  <label class="opt">{esc(u["count"])} <select id="count"><option>5</option><option selected>10</option><option>20</option></select></label></div>
<div class="status" id="status" role="status" aria-live="polite"></div>
<div id="result" hidden>
  <div class="card2"><h2>{esc(u["desc_h"])}</h2><p class="desc" id="desc"></p>
    <h2>{esc(u["fields_h"])}</h2><div class="fcells" id="fields"></div></div>
  <div class="card2"><h2>{esc(u["next_h"])}</h2><ul class="runs" id="runs"></ul></div>
</div>
<details class="build"><summary>{esc(u["builder"])}</summary><p class="dim" style="font-size:14px">{esc(u["b_note"])}</p><div id="builder"></div></details>"""
    scripts = (f'<script type="application/json" id="presets">{json.dumps(TX.PRESET_EXPRS)}</script>\n'
               f'<script src="/devtools/assets/timestamp-engine.js?v={V}"></script>\n<script src="/devtools/assets/cron-engine.js?v={V}"></script>\n'
               f'<script type="module" src="/devtools/assets/cron-page.js?v={V}"></script>')
    return tool_shell(lang, "cron", "cron_title", "cron_desc", "cron_lead", tool_name(lang, "cron"), main, ui, scripts)


def color_page(lang):
    c, u = TX.COMMON[lang], TX.UI_COLOR[lang]
    ui = dict(c, **u)
    def frow(i, label, ro=False):
        return (f'<div class="frow"><label for="{i}">{esc(label)}</label><input class="field mono" id="{i}" type="text"{" readonly" if ro else ""} autocomplete="off" spellcheck="false">'
                f'<button class="btn sm" type="button" data-copy="{i}">{esc(c["copy"])}</button></div>')
    main = f"""<div class="cgrid">
  <section>
    <div class="swatch" id="swatch" style="--c:#ff8000"></div>
    <div class="picks"><input type="color" id="picker" aria-label="{esc(u["picker"])}"><label class="opt" style="flex:1">{esc(u["alpha"])} <input type="range" id="alpha" min="0" max="100"> <span id="alphaV" class="dim">100%</span></label></div>
  </section>
  <section>
    {frow("hex", u["hex"])}{frow("rgb", u["rgb"])}{frow("hsl", u["hsl"])}{frow("hsv", u["hsv"], True)}{frow("cmyk", u["cmyk"], True)}
    <p class="errline" id="msg"></p>
    <p class="dim" style="font-size:13.5px;margin:4px 0">{esc(u["hint"])}</p>
  </section>
</div>
<div class="card2"><h2>{esc(u["c_h"])}</h2>
  <p class="dim" style="font-size:14px;margin:4px 0 10px">{esc(u["note"])}</p>
  <div class="frm"><label class="opt">{esc(u["bg"])} <input type="color" id="bgPick"></label><input class="field mono" id="bgHex" type="text" style="max-width:150px" autocomplete="off" spellcheck="false">
    <button class="btn sm" id="swap" type="button">{esc(u["swap"])}</button></div>
  <div class="sample" id="sample"><div class="l">{esc(u["sample"])}</div><div class="s">{esc(u["sample_s"])}</div></div>
  <div class="nowbar"><div><small>{esc(u["ratio"])}</small><span class="ratio" id="ratio"></span></div><div class="dim" id="quick" style="font-size:14px"></div></div>
  <div class="badges">
    <div><span>{esc(u["aa_n"])}</span><span id="aaN"></span></div><div><span>{esc(u["aa_l"])}</span><span id="aaL"></span></div>
    <div><span>{esc(u["aaa_n"])}</span><span id="aaaN"></span></div><div><span>{esc(u["aaa_l"])}</span><span id="aaaL"></span></div>
    <div><span>{esc(u["ui"])}</span><span id="uiC"></span></div>
  </div></div>"""
    scripts = (f'<script src="/devtools/assets/color-engine.js?v={V}"></script>\n<script type="module" src="/devtools/assets/color-page.js?v={V}"></script>')
    return tool_shell(lang, "color", "color_title", "color_desc", "color_lead", tool_name(lang, "color"), main, ui, scripts)



def qr_page(lang):
    c, u = TX.COMMON[lang], TX.UI_QR[lang]
    ui = dict(c, **u)
    main = f"""<div class="two">
  <section class="card2"><h2>{esc(u["text"])}</h2>
    <textarea class="field mono" id="text" rows="5" placeholder="{esc(u["ph"])}" spellcheck="false" autocomplete="off" autocapitalize="off"></textarea>
    <div class="frm"><button class="btn sm" id="sample" type="button">{esc(u["sample"])}</button><button class="btn sm" id="clear" type="button">{esc(c["clear"])}</button></div>
    <div class="qropts">
      <label class="opt">{esc(u["ecc"])} <select id="ecc"><option value="L">{esc(u["ecc_l"])}</option><option value="M" selected>{esc(u["ecc_m"])}</option><option value="Q">{esc(u["ecc_q"])}</option><option value="H">{esc(u["ecc_h"])}</option></select></label>
      <label class="opt">{esc(u["size"])} <input class="field" id="size" type="number" min="64" max="2048" step="32" value="512"></label>
      <label class="opt">{esc(u["margin"])} <input class="field" id="margin" type="number" min="0" max="10" value="4"></label>
      <label class="opt">{esc(u["fg"])} <input type="color" id="fg" value="#000000"><code id="fgHex" class="dim"></code></label>
      <label class="opt">{esc(u["bg"])} <input type="color" id="bg" value="#ffffff"><code id="bgHex" class="dim"></code></label>
      <label class="opt"><input type="checkbox" id="transparent"> {esc(u["transparent"])}</label>
    </div>
    <p class="eccHint" id="eccHint" aria-live="polite"></p>
    <p class="dim" style="font-size:13.5px;margin:8px 0 0">{esc(u["ecc_what"])} {esc(u["note"])}</p></section>
  <section class="card2"><div class="status" id="status" role="status" aria-live="polite"></div>
    <div id="out" hidden><div class="qrbox"><div id="preview" role="img" aria-label="QR"></div></div>
      <p class="errline" id="warn" style="color:var(--warn)"></p>
      <div class="frm"><button class="btn main" id="dlSvg" type="button">{esc(u["dl_svg"])}</button><button class="btn main" id="dlPng" type="button">{esc(u["dl_png"])}</button><button class="btn sm" id="copySvg" type="button">{esc(u["copy_svg"])}</button></div></div></section>
</div>"""
    scripts = (f'<script src="/devtools/assets/qr-engine.js?v={V}"></script>\n<script type="module" src="/devtools/assets/qr-page.js?v={V}"></script>')
    return tool_shell(lang, "qr", "qr_title", "qr_desc", "qr_lead", tool_name(lang, "qr"), main, ui, scripts)



def diff_page(lang):
    c, u = TX.COMMON[lang], TX.UI_DIFF[lang]
    ui = dict(c, **u, jerr=UI[lang]["err"])
    def sel(i, label, opts):
        return f'<label class="opt">{esc(label)} <select id="{i}">' + "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in opts) + "</select></label>"
    main = f"""<div class="toolbar" role="toolbar">
  {sel("mode", u["mode"], [("text", u["m_text"]), ("json", u["m_json"])])}
  {sel("view", u["view"], [("side", u["v_side"]), ("uni", u["v_uni"])])}
  {sel("ws", u["ws"], [("none", u["ws_none"]), ("trim", u["ws_trim"]), ("collapse", u["ws_collapse"])])}
  <label class="opt"><input type="checkbox" id="ic"> {esc(u["ic"])}</label>
  <label class="opt"><input type="checkbox" id="ib"> {esc(u["ib"])}</label>
  <label class="opt"><input type="checkbox" id="only"> {esc(u["only"])}</label>
</div>
<div class="dpanes">
  <section class="pane"><div class="phead"><h2>{esc(u["left"])}</h2><div class="acts">
    <label class="btn sm" for="fileL" style="cursor:pointer">{esc(u["open"])}</label><input id="fileL" type="file" hidden></div></div><div class="ed" id="left"></div></section>
  <section class="pane"><div class="phead"><h2>{esc(u["right"])}</h2><div class="acts">
    <label class="btn sm" for="fileR" style="cursor:pointer">{esc(u["open"])}</label><input id="fileR" type="file" hidden></div></div><div class="ed" id="right"></div></section>
</div>
<div class="toolbar" style="margin-top:12px">
  <button class="btn sm" id="sample" type="button">{esc(c["sample"])}</button>
  <button class="btn sm" id="swap" type="button">{esc(u["swap"])}</button>
  <button class="btn sm" id="clear" type="button">{esc(c["clear"])}</button>
  <button class="btn sm" id="copyDiff" type="button">{esc(u["copy_diff"])}</button>
  <span class="nav" id="nav" hidden><button class="btn sm" id="prev" type="button" aria-label="{esc(u["prev"])}">↑ {esc(u["prev"])}</button><button class="btn sm" id="next" type="button" aria-label="{esc(u["next"])}">↓ {esc(u["next"])}</button><span class="dim" id="navN"></span></span>
</div>
<div class="status" id="status" role="status" aria-live="polite"></div>
<div id="result"></div>"""
    scripts = (f'<script src="/devtools/assets/json-engine.js?v={V}"></script>\n<script src="/devtools/assets/diff-engine.js?v={V}"></script>\n'
               f'<script type="module" src="/devtools/assets/diff-page.js?v={V}"></script>')
    return tool_shell(lang, "diff", "diff_title", "diff_desc", "diff_lead", tool_name(lang, "diff"), main, ui, scripts)


def markdown_page(lang):
    scripts = '<script type="module" src="/devtools/assets/markdown-page.js?v=1"></script>'
    page = tool_shell(lang, "markdown", "md_title", "md_desc", "md_lead", tool_name(lang, "markdown"),
                      MD.controls(lang), MD.UI[lang], scripts)
    return page.replace("</head>", '<link rel="stylesheet" href="/devtools/assets/markdown.css?v=1">\n</head>')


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
        write(base + "/base64/index.html", b64_page(lang))
        write(base + "/jwt/index.html", jwt_page(lang))
        write(base + "/url/index.html", url_page(lang))
        write(base + "/guid/index.html", guid_page(lang))
        write(base + "/timestamp/index.html", ts_page(lang))
        write(base + "/cron/index.html", cron_page(lang))
        write(base + "/color/index.html", color_page(lang))
        write(base + "/qr/index.html", qr_page(lang))
        write(base + "/diff/index.html", diff_page(lang))
        write(base + "/markdown/index.html", markdown_page(lang))
        n += 1 + len(TOOLS)
    print("gen_devtools:", n, "sayfa", "(GİZLİ: noindex)" if HIDDEN else "(YAYINDA)")


if __name__ == "__main__":
    main()
