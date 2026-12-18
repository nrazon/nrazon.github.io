# Tombala / Bingo web araçları (18.12.2026): 5 tek sayfalık araç. Mantık ve arayüz: tombala-arac.js (testi tools/tombala_arac.test.js).
# Çıktı klasörleri ELLE DÜZENLENMEZ: bu betik yazar. Kullanım: py -3 -X utf8 tools/gen_tombala_araclari.py (build_site.py çağırır).
#   TR: tombala-karti/, tombala-sayi-cekici/      EN: tambola-ticket-generator/, tambola-number-caller/, bingo-card-generator/
# Çiftler (hreflang): tombala-karti <-> tambola-ticket-generator, tombala-sayi-cekici <-> tambola-number-caller; bingo-card-generator yalnız EN.
# Bu klasörler i18n_split SKIP_DIRS, seo_fix SKIP içindedir; sitemap i18n_split.write_sitemap'te (TOOLS_TOMBALA) eklenir.
import html
import json
import os
import urllib.parse

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nesimapps.com"
PLAY = "https://play.google.com/store/apps/details?id=com.tombalings.nesimapps"

# (dizin, dil, tür, eş dizin)
PAGES = [
    ("tombala-karti", "tr", "cards90", "tambola-ticket-generator"),
    ("tombala-sayi-cekici", "tr", "caller90", "tambola-number-caller"),
    ("tambola-ticket-generator", "en", "cards90", "tombala-karti"),
    ("tambola-number-caller", "en", "caller90", "tombala-sayi-cekici"),
    ("bingo-card-generator", "en", "bingo75", None),
]
TOOLS_TOMBALA = {d: (l, k, p) for d, l, k, p in PAGES}  # i18n_split sitemap için

T = {
    "tr": {
        "home": "/tr/", "app": "/tr/tombalings/", "appname": "Tombalings", "home_name": "Nesim Apps",
        "cards90": {
            "title": "Tombala kartı oluştur ve yazdır (ücretsiz, 6'lı set) | Tombalings",
            "desc": "Ücretsiz tombala kartı oluşturucu: 1'den 90'a tüm sayıları içeren 6'lı kart takımları üretin, A4'e yazdırın. Kayıt yok, veriler tarayıcıdan çıkmaz.",
            "og": "Tombala kartı oluştur ve yazdır", "ogdesc": "6'lı tombala kart takımları üret, yazdır. Ücretsiz, kayıt yok.",
            "h1": "Tombala kartı oluştur ve yazdır",
            "lead": "Her set 6 karttan oluşur ve 1'den 90'a kadar her sayı sette tam bir kez geçer. Etkinlik adını yazın, kaç set istediğinizi seçin, yazdırın.",
            "ctl_name": "Etkinlik adı (isteğe bağlı)", "ctl_sets": "Set sayısı (her set 6 kart)", "go": "Kartları üret", "print": "Yazdır",
            "default_title": "Tombala", "card": "Kart", "set": "Set", "made": "{n} kart üretildi. Yazdırmak için «Yazdır»a basın; her set bir A4 sayfasına sığar.",
            "h2": "Tombala kartı nasıl oluşturulur ve yazdırılır?",
            "steps": [("Etkinlik adını yazın", "(örneğin \"Yılbaşı Tombalası\"); her kartın üstünde görünür."), ("Set sayısını seçin:", "her set 6 kart içerir. Kalabalık için birkaç set üretin."),
                      ("«Kartları üret»e basın,", "sonra «Yazdır»a dokunun. Her set bir A4 sayfasıdır; tarayıcı yazdırma penceresinden PDF olarak da kaydedebilirsiniz."),
                      ("Sayıları çekmek için", "<a href=\"/tombala-sayi-cekici/\">online tombala sayı çekiciyi</a> kullanın.")],
            "faqh": "Sık sorulan sorular",
            "faq": [("Bir tombala kartında kaç sayı olur?", "15 sayı: 3 satır, her satırda 5 sayı ve 9 sütun. Sütunlar 1-9, 10-19, 20-29 ... 80-90 aralıklarına ayrılır ve her sütunda 1 ile 3 arasında sayı bulunur."),
                    ("«6'lı set» ne demek?", "Altı kartın birlikte 1'den 90'a tüm sayıları tam bir kez içermesi. Çekilen her sayı sette tek bir kartta bulunur; böylece dağıtım adil olur ve iki oyuncunun aynı kartı alması engellenir."),
                    ("Kartları nasıl yazdırırım?", "«Kartları üret»e, ardından «Yazdır»a basın. Her set bir A4 sayfasına sığar. Çizgiler siyah-beyaz yazıcıda da okunur; arka plan rengi yazdırmak gerekmez."),
                    ("Tombala oyununun kuralları neler?", "Önce çinko (bir satırı tamamlayan), sonra ikinci çinko ve en son tombala (15 sayının tamamı) kazanılır. Ayrıntılı anlatım: <a href=\"/tr/rehber/tombala-nasil-oynanir-kurallar-ve-ipuclari/\">Tombala nasıl oynanır</a>."),
                    ("Ücretsiz mi? Verilerim kaydediliyor mu?", "Tamamen ücretsiz, hesap gerekmez. Kartlar tarayıcınızda üretilir; kartlar ve sayılar sunucuya gönderilmez, saklanmaz. Site yalnızca anonim ziyaret istatistiği tutar (gizlilik sayfasına bakın).")],
            "other": "Sayı çekmek için:", "other_name": "Online tombala sayı çekici", "other_url": "/tombala-sayi-cekici/",
            "jsonname": "Tombala kartı oluşturucu",
        },
        "caller90": {
            "title": "Online tombala sayı çekici (1-90, sesli okur) | Tombalings",
            "desc": "Ücretsiz online tombala sayı çekici: 1'den 90'a sayıları karışık sırayla çeker, çekilenleri tabloda işaretler, isterseniz sesli okur ve otomatik çeker. Kayıt yok.",
            "og": "Online tombala sayı çekici", "ogdesc": "1-90 sayıları çek, tabloda işaretle, sesli oku. Ücretsiz, kayıt yok.",
            "h1": "Online tombala sayı çekici",
            "lead": "1'den 90'a sayıları karışık sırayla çeker ve çekilenleri tabloda işaretler. «Sıradaki sayı»ya basın ya da otomatik çekimi açın; isterseniz sayıları sesli okur.",
            "next": "Sıradaki sayı", "undo": "Geri al", "reset": "Yeniden başla", "reset_sure": "Emin misiniz? Tekrar dokunun", "auto": "Otomatik çek", "sec": "saniyede bir",
            "speak": "Sesli oku", "prev": "Önceki:", "start": "Başlamak için «Sıradaki sayı»ya basın (ya da boşluk tuşuna).", "keys": "Boşluk veya Enter ile sıradaki sayıyı çekin.", "done": "Tüm sayılar çekildi.",
            "lang": "tr-TR",
            "h2": "Tombala sayı çekici nasıl kullanılır?",
            "steps": [("Telefonu ya da bilgisayarı ortaya koyun;", "oyuncular kartlarını önlerinde tutar (kartları <a href=\"/tombala-karti/\">buradan yazdırabilirsiniz</a>)."),
                      ("«Sıradaki sayı»ya basın:", "sayı büyük görünür, tabloda işaretlenir. Yanlış çekimi «Geri al» ile düzeltin."),
                      ("Kolaylık için:", "«Sesli oku»yu açın; sayılar yüksek sesle okunur. «Otomatik çek» seçili saniyede bir sayı çeker."),
                      ("Oyun bitince", "«Yeniden başla» ile sayılar yeniden karıştırılır.")],
            "faqh": "Sık sorulan sorular",
            "faq": [("Sayılar gerçekten rastgele mi?", "Evet. 1'den 90'a tüm sayılar tarayıcının güvenli rastgele üreticisiyle karıştırılır ve her sayı yalnızca bir kez çekilir."),
                    ("Çekilmiş sayıları nasıl takip ederim?", "Ekrandaki tabloda çekilen sayılar renkli görünür, son sayı vurgulanır ve son çekilenler listelenir."),
                    ("Sesli okuma çalışmıyor, ne yapmalıyım?", "Sesli okuma tarayıcınızın konuşma özelliğini kullanır. Telefonun sesini ve tarayıcının ses iznini kontrol edin; çalışmazsa sayılar yine ekranda görünür."),
                    ("Verilerim kaydediliyor mu?", "Hayır. Her şey tarayıcınızda çalışır; hesap gerekmez, çekilen sayılar sunucuya gönderilmez. Site yalnızca anonim ziyaret istatistiği tutar (gizlilik sayfasına bakın).")],
            "other": "Kart yazdırmak için:", "other_name": "Tombala kartı oluştur ve yazdır", "other_url": "/tombala-karti/",
            "jsonname": "Online tombala sayı çekici",
        },
        "cta_h": "Kartla uğraşmadan oynamak ister misiniz?",
        "cta_p": "Tombalings: Tombala ve Bingo, sevimli rakiplere karşı. Ücretsiz oynanır; gerçek para, bahis ya da ödül yoktur.",
        "cta_btn": "Google Play'de aç",
        "bc_tools": "Tombala araçları",
        "foot": "Yalnızca eğlence ve aile/arkadaş etkinlikleri içindir; bahis ve gerçek parayla ilgisi yoktur. Kartlar ve sayılar tarayıcıdan çıkmaz; site yalnızca anonim ziyaret istatistiği tutar.",
        "privacy": "/site-privacy.html", "privacy_name": "Gizlilik",
        "noscript": "Bu araç JavaScript ile çalışır.",
    },
    "en": {
        "home": "/", "app": "/tombalings/", "appname": "Tombalings", "home_name": "Nesim Apps",
        "cards90": {
            "title": "Free Tambola & Housie Ticket Generator (90-Ball, Printable) | Tombalings",
            "desc": "Free tambola / housie ticket generator: make strips of six 90-ball tickets that use every number from 1 to 90 once, then print them on A4. No sign-up, nothing leaves your browser.",
            "og": "Free tambola / housie ticket generator", "ogdesc": "Generate and print strips of six 90-ball tambola tickets. Free, no sign-up.",
            "h1": "Tambola / Housie ticket generator",
            "lead": "Each set is a strip of six tickets in which every number from 1 to 90 appears exactly once. Add an event name, choose how many sets you need and print.",
            "ctl_name": "Event name (optional)", "ctl_sets": "Number of sets (6 tickets each)", "go": "Generate tickets", "print": "Print",
            "default_title": "Tambola", "card": "Ticket", "set": "Set", "made": "{n} tickets generated. Press Print; each set fits one A4 page.",
            "h2": "How do I make and print tambola tickets?",
            "steps": [("Type an event name", "(for example \"Family Tambola Night\"); it shows on every ticket."), ("Choose the number of sets:", "each set has 6 tickets. Make several sets for a big group."),
                      ("Press Generate tickets,", "then Print. Each set is one A4 page; you can also save it as a PDF from the print dialog."),
                      ("To call numbers,", "use the <a href=\"/tambola-number-caller/\">online tambola number caller</a>.")],
            "faqh": "Frequently asked questions",
            "faq": [("How many numbers are on a tambola ticket?", "Fifteen: 3 rows with 5 numbers each, spread over 9 columns. The columns hold 1-9, 10-19, 20-29 ... 80-90, with one to three numbers in every column."),
                    ("What is a strip of six tickets?", "Six tickets that together contain every number from 1 to 90 exactly once. Every number that is called lands on exactly one ticket of the strip, which keeps the game fair and means no two players hold the same ticket."),
                    ("How do I print the tickets?", "Press Generate tickets and then Print. Each set fits one A4 page. The lines are readable on a black-and-white printer; you do not need to print background colours."),
                    ("What are the rules of tambola (housie)?", "You tick off called numbers on your ticket and win prizes for completing lines and finally the full house. This is the 90-ball game also known as Tombala in Turkey. See <a href=\"/guides/how-to-play-tombala-rules-and-tips/\">how to play Tombala</a>."),
                    ("Is it free? Is my data stored?", "It is completely free and needs no account. The tickets are made in your browser; tickets and numbers are not sent to a server or stored. The site only keeps anonymous visit statistics (see Privacy).")],
            "other": "To call the numbers:", "other_name": "Online tambola number caller", "other_url": "/tambola-number-caller/",
            "jsonname": "Tambola / Housie ticket generator",
        },
        "caller90": {
            "title": "Online Tambola / Housie Number Caller (1-90, Voice) | Tombalings",
            "desc": "Free online tambola (housie) number caller: draws 1-90 in random order, marks called numbers on a board, reads them aloud and can auto-call. No sign-up.",
            "og": "Online tambola / housie number caller", "ogdesc": "Call numbers 1-90, track them on a board and hear them read aloud. Free.",
            "h1": "Online tambola / housie number caller",
            "lead": "Draws the numbers 1 to 90 in random order and marks every called number on the board. Press Next number or switch on auto-call; it can also read each number aloud.",
            "next": "Next number", "undo": "Undo", "reset": "Start over", "reset_sure": "Sure? Tap again", "auto": "Auto-call", "sec": "seconds each",
            "speak": "Read aloud", "prev": "Previous:", "start": "Press Next number (or the space bar) to begin.", "keys": "Press space or Enter for the next number.", "done": "All numbers have been called.",
            "lang": "en-US",
            "h2": "How do I use the tambola number caller?",
            "steps": [("Put the phone or computer where everyone can see it;", "players keep their tickets in front of them (you can <a href=\"/tambola-ticket-generator/\">print tickets here</a>)."),
                      ("Press Next number:", "the number appears large and is marked on the board. Fix a wrong call with Undo."),
                      ("For convenience,", "switch on Read aloud to hear each number. Auto-call draws a number every few seconds."),
                      ("When the game ends,", "press Start over to reshuffle all 90 numbers.")],
            "faqh": "Frequently asked questions",
            "faq": [("Are the numbers really random?", "Yes. The numbers 1 to 90 are shuffled with your browser's secure random generator and each number is called only once."),
                    ("How do I keep track of called numbers?", "Called numbers are coloured on the board, the latest one is highlighted and the previous calls are listed."),
                    ("Read aloud does not work. What now?", "It uses your browser's speech feature. Check the phone volume and the browser's sound permission; the numbers still appear on screen."),
                    ("Is my data stored?", "No. Everything runs in your browser. No account is needed and the called numbers are not sent to a server. The site only keeps anonymous visit statistics (see Privacy).")],
            "other": "To print tickets:", "other_name": "Tambola / Housie ticket generator", "other_url": "/tambola-ticket-generator/",
            "jsonname": "Online tambola number caller",
        },
        "bingo75": {
            "title": "Free Bingo Card Generator (75-Ball, Printable) + Number Caller | Tombalings",
            "desc": "Free 75-ball bingo card generator: make as many printable bingo cards as you need (B-I-N-G-O, free centre) and call the numbers online. No sign-up, nothing leaves your browser.",
            "og": "Free printable bingo card generator (75-ball)", "ogdesc": "Generate and print 75-ball bingo cards and call the numbers online. Free.",
            "h1": "Bingo card generator (75-ball)",
            "lead": "Make printable 75-ball bingo cards with a free centre square, then call the numbers right below. Four cards fit one A4 page.",
            "ctl_name": "Event name (optional)", "ctl_sets": "Number of cards (1-40)", "go": "Generate cards", "print": "Print",
            "default_title": "Bingo", "card": "Card", "set": "Set", "made": "{n} cards generated. Press Print; four cards fit one A4 page.",
            "next": "Next number", "undo": "Undo", "reset": "Start over", "reset_sure": "Sure? Tap again", "auto": "Auto-call", "sec": "seconds each",
            "speak": "Read aloud", "prev": "Previous:", "start": "Press Next number (or the space bar) to begin.", "keys": "Press space or Enter for the next number.", "done": "All numbers have been called.",
            "lang": "en-US", "callerh": "Number caller",
            "h2": "How do I make and use bingo cards?",
            "steps": [("Type an event name", "(optional) and choose how many cards you need."),
                      ("Press Generate cards,", "then Print. Each card has five columns (B-I-N-G-O) and a free centre square; four cards fit one A4 page."),
                      ("Call the numbers", "with the number caller below: letters and numbers are shown and can be read aloud."),
                      ("Mark the called numbers", "on your card and shout Bingo when you complete a line.")],
            "faqh": "Frequently asked questions",
            "faq": [("How are 75-ball bingo cards laid out?", "5 by 5 squares. Column B uses 1-15, I uses 16-30, N uses 31-45, G uses 46-60 and O uses 61-75. The centre square is free."),
                    ("Can two cards be the same?", "Every card is generated at random, so identical cards are extremely unlikely."),
                    ("What patterns can we play?", "Any line, column or diagonal, four corners or a full card. Pick the pattern before you start. More ideas: <a href=\"/guides/how-to-play-75-ball-bingo-patterns-and-tips/\">75-ball bingo patterns and tips</a>."),
                    ("Is it free? Is my data stored?", "It is completely free and needs no account. Cards are made in your browser; cards and numbers are not stored or sent to a server. The site only keeps anonymous visit statistics (see Privacy).")],
            "other": "Playing the 90-ball version?", "other_name": "Tambola / Housie ticket generator", "other_url": "/tambola-ticket-generator/",
            "jsonname": "Bingo card generator (75-ball)",
        },
        "cta_h": "Want to play without the paper?",
        "cta_p": "Tombalings: Tombala and Bingo against cute rivals. Free to play; no real money, no betting, no prizes.",
        "cta_btn": "Open on Google Play",
        "bc_tools": "Tombala tools",
        "foot": "For fun and family or friends events only; it has nothing to do with betting or real money. Tickets and numbers stay in your browser; the site only keeps anonymous visit statistics.",
        "privacy": "/site-privacy.html", "privacy_name": "Privacy",
        "noscript": "This tool needs JavaScript.",
    },
}

CSS = """:root{--bg:#FFF7E8;--card:#FFFFFF;--text:#2B1A12;--dim:#6C5A4E;--red:#C8372A;--gold:#E8A93A;--line:#E6D6BC}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:860px;margin:0 auto;padding:14px 16px 56px}
a{color:var(--red)}
.crumbs{font-size:14px;color:var(--dim);margin:4px 0 8px}.crumbs a{color:var(--dim)}
h1{font-size:clamp(26px,5.5vw,38px);margin:6px 0 8px;line-height:1.12}
p.lead{color:var(--dim);margin:0 0 16px;font-size:17px}
.panel{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;margin:14px 0;box-shadow:0 2px 10px rgba(120,70,30,.06)}
.ctl{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end}
.ctl label{display:block;font-weight:600;font-size:14px;margin-bottom:4px}
.ctl .f{flex:1;min-width:180px}.ctl .n{flex:0 0 150px}
input[type=text],input[type=number],select{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:#fff;color:var(--text);font:inherit}
button{border:0;border-radius:14px;padding:11px 18px;font:inherit;font-weight:700;cursor:pointer;color:#fff;background:var(--red)}
button:disabled{opacity:.45;cursor:default}
button.alt{background:#F1E3C8;color:var(--text)}
button.bigbtn{font-size:20px;padding:16px 26px}
.info-line{color:var(--dim);font-size:14px;margin:10px 0 0}
.sheet{margin:16px 0}.sheet-h{font-size:15px;color:var(--dim);margin:0 0 6px;font-weight:600}
.tickets{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
@media(max-width:640px){.tickets{grid-template-columns:1fr}}
.ticket{background:#fff;border:2px solid var(--red);border-radius:10px;padding:6px 6px 8px;break-inside:avoid}
.t-head{display:flex;justify-content:space-between;gap:8px;font-size:12px;color:var(--red);padding:0 4px 4px}.t-head span{color:var(--dim)}
.t-grid{display:grid;grid-template-columns:repeat(9,1fr);border:1px solid var(--red)}
.t-grid .c{aspect-ratio:1/1.05;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:clamp(14px,3.2vw,22px);border:1px solid #E7BDB6}
.t-grid .c.e{background:repeating-linear-gradient(135deg,#FBE9E5 0 5px,#fff 5px 10px)}
.b-grid{display:grid;grid-template-columns:repeat(5,1fr);border:1px solid var(--red)}
.b-grid .c{aspect-ratio:1/0.85;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:clamp(15px,3.5vw,24px);border:1px solid #E7BDB6}
.b-grid .c.h{background:var(--red);color:#fff;aspect-ratio:auto;padding:4px 0;font-size:18px}.b-grid .c.free{background:#FFE9B8;font-size:12px;color:var(--dim)}
.bingos{grid-template-columns:repeat(2,1fr)}
.caller{text-align:center}
.big{font-size:clamp(70px,22vw,150px);font-weight:800;line-height:1;margin:6px 0;color:var(--red);min-height:1.05em}.big.idle{color:#E0CDB0;font-size:clamp(50px,14vw,90px)}
.hist{color:var(--dim);min-height:1.5em;font-size:15px}.hint{color:var(--dim);font-size:14px;min-height:1.4em}
.row{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:12px 0}
.opts{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;align-items:center;color:var(--dim);font-size:15px}
.opts label{display:flex;gap:6px;align-items:center}.opts select{width:auto;padding:6px 8px}
.count{font-weight:700;color:var(--text)}
.board{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:4px;margin-top:12px}
.board.b75{grid-template-columns:repeat(15,minmax(0,1fr))}
.bc{aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;border-radius:8px;background:#F4E9D4;color:#8B7B6C;font-weight:700;font-size:clamp(11px,2.4vw,16px)}
.bc.on{background:var(--red);color:#fff}.bc.now{background:var(--gold);color:#2B1A12;outline:3px solid var(--red)}
.cta{display:flex;gap:14px;align-items:center;flex-wrap:wrap;border-color:var(--gold);background:#FFF1D1}
.cta img{width:64px;height:64px;border-radius:14px}.cta .t{flex:1;min-width:200px}.cta h2{margin:0 0 2px;font-size:18px}.cta p{margin:0;color:var(--dim);font-size:14px}
.btn{display:inline-block;background:var(--red);color:#fff;text-decoration:none;font-weight:700;border-radius:14px;padding:11px 18px}
.info{color:var(--dim);margin-top:26px}.info h2{color:var(--text);font-size:21px;margin:22px 0 8px}.info h3{color:var(--text);font-size:16px;margin:14px 0 4px}.info p,.info li{margin:4px 0}
footer{margin-top:28px;color:var(--dim);font-size:13px}footer a{color:var(--dim)}
@media print{
  body{background:#fff}.noprint,.crumbs,h1,p.lead,.info,footer,.cta{display:none!important}
  main{max-width:none;padding:0}.sheet{page-break-after:always;margin:0}.sheet:last-child{page-break-after:auto}
  .sheet-h{font-size:13px;color:#000}.tickets{gap:8mm}.ticket{border:1.5px solid #000}.t-head{color:#000}.t-grid,.b-grid{border-color:#000}
  .t-grid .c,.b-grid .c{border-color:#555;color:#000}.t-grid .c{height:12mm;aspect-ratio:auto;font-size:15pt}.t-grid .c.e{background:repeating-linear-gradient(135deg,#ddd 0 1.5mm,#fff 1.5mm 3mm)}
  .b-grid .c{height:15mm;aspect-ratio:auto;font-size:17pt}.b-grid .c.h{background:#000;color:#fff;height:auto}.b-grid .c.free{background:#eee}
  .tickets{grid-template-columns:repeat(2,1fr)!important}
}"""


def esc(s):
    return html.escape(s, quote=True)


def build(slug, lang, kind, peer):
    t = T[lang]
    p = t[kind]
    url = f"{BASE}/{slug}/"
    peer_lang = None
    alts = [(lang, url)]
    if peer:
        peer_lang = "en" if lang == "tr" else "tr"
        alts.append((peer_lang, f"{BASE}/{peer}/"))
    en_url = next((u for l, u in alts if l == "en"), url)
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="{u}">\n' for l, u in sorted(alts)) + f'<link rel="alternate" hreflang="x-default" href="{en_url}">\n'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": p["jsonname"], "url": url, "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": lang,
         "description": p["desc"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD" if lang == "en" else "TRY"},
         "isPartOf": {"@type": "WebSite", "name": "Nesim Apps", "url": BASE + "/"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(__import__("re").sub(r"<[^>]+>", "", a))}} for q, a in p["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["home_name"], "item": BASE + t["home"]},
            {"@type": "ListItem", "position": 2, "name": t["appname"], "item": BASE + t["app"]},
            {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]}]}
    referrer = urllib.parse.quote(f"utm_source=nesimapps.com&utm_medium=web_tool&utm_campaign={slug}", safe="")
    play = f"{PLAY}&referrer={referrer}"

    cards_ui = ""
    caller_ui = ""
    script_mounts = []
    tool_id = slug
    if kind in ("cards90", "bingo75"):
        mode = "tombala" if kind == "cards90" else "bingo"
        n_default = 1 if kind == "cards90" else 4
        cards_ui = f"""<section class="panel noprint" id="cards" data-cards>
  <div class="ctl">
    <div class="f"><label for="nm">{esc(p['ctl_name'])}</label><input type="text" id="nm" data-name maxlength="40" placeholder="{esc(p['default_title'])}"></div>
    <div class="n"><label for="st">{esc(p['ctl_sets'])}</label><input type="number" id="st" data-sets min="1" max="{10 if kind == 'cards90' else 40}" value="{n_default}"></div>
    <button data-go type="button">{esc(p['go'])}</button>
    <button class="alt" data-print type="button" disabled>{esc(p['print'])}</button>
  </div>
  <p class="info-line" data-info></p>
</section>
<div data-out></div>"""
        tt = {"tool": tool_id, "defaultTitle": p["default_title"], "card": p["card"], "set": p["set"], "made": p["made"]}
        script_mounts.append(f'TombalaArac.mountCards(document.querySelector("[data-cards]").parentNode, "{mode}", {json.dumps(tt, ensure_ascii=False)});')
    if kind in ("caller90", "bingo75"):
        mx = 90 if kind == "caller90" else 75
        head = f'<h2 style="margin:0 0 4px;font-size:20px">{esc(p["callerh"])}</h2>' if kind == "bingo75" else ""
        caller_ui = f"""<section class="panel caller noprint" id="caller" data-caller>
  {head}
  <div class="big idle" data-big>–</div>
  <div class="hist" data-hist></div>
  <div class="hint" data-hint></div>
  <div class="row"><button class="bigbtn" data-next type="button">{esc(p['next'])}</button></div>
  <div class="row"><button class="alt" data-undo type="button">{esc(p['undo'])}</button><button class="alt" data-reset type="button">{esc(p['reset'])}</button></div>
  <div class="opts">
    <label><input type="checkbox" data-auto> {esc(p['auto'])}
      <select data-sec aria-label="{esc(p['sec'])}"><option value="5">5</option><option value="8" selected>8</option><option value="12">12</option><option value="20">20</option></select> {esc(p['sec'])}</label>
    <label><input type="checkbox" data-speak> {esc(p['speak'])}</label>
    <span class="count" data-count></span>
  </div>
  <div class="board{' b75' if mx == 75 else ''}" data-board></div>
</section>"""
        tt = {"tool": tool_id, "lang": p["lang"], "prev": p["prev"], "start": p["start"], "keys": p["keys"], "done": p["done"], "reset": p["reset"], "resetSure": p["reset_sure"]}
        script_mounts.append(f'TombalaArac.mountCaller(document.getElementById("caller"), {mx}, {json.dumps(tt, ensure_ascii=False)});')

    steps = "".join(f"    <li><b>{esc(a)}</b> {b}</li>\n" for a, b in p["steps"])
    faq = "".join(f"  <h3>{esc(q)}</h3>\n  <p>{a}</p>\n" for q, a in p["faq"])
    other = f'<p>{esc(p["other"])} <a href="{p["other_url"]}">{esc(p["other_name"])}</a></p>'
    body = f"""<main>
  <nav class="crumbs noprint"><a href="{t['home']}">{esc(t['home_name'])}</a> › <a href="{t['app']}">{esc(t['appname'])}</a> › {esc(t['bc_tools'])}</nav>
  <h1>{esc(p['h1'])}</h1>
  <p class="lead">{esc(p['lead'])}</p>
  <noscript><p>{esc(t['noscript'])}</p></noscript>
  {cards_ui}
  {caller_ui}
  <section class="panel cta noprint">
    <img src="/tombalings/icon.png" alt="Tombalings" width="64" height="64">
    <div class="t"><h2>{esc(t['cta_h'])}</h2><p>{esc(t['cta_p'])}</p></div>
    <a class="btn" href="{play}" data-cta rel="noopener">{esc(t['cta_btn'])}</a>
  </section>
  <section class="info noprint">
    <h2>{esc(p['h2'])}</h2>
    <ol>
{steps}    </ol>
    <h2>{esc(p['faqh'])}</h2>
{faq}    {other}
  </section>
  <footer class="noprint"><p>{esc(t['foot'])} · <a href="{t['privacy']}">{esc(t['privacy_name'])}</a></p></footer>
</main>"""
    mount = "\n".join(script_mounts)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
{hreflang}<meta name="robots" content="index,follow">
<meta property="og:title" content="{esc(p['og'])}">
<meta property="og:description" content="{esc(p['ogdesc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/tombalings/icon.png">
<style>
{CSS}
</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{body}
<script src="/tombala-arac.js?v=1"></script>
<script>
{mount}
document.querySelectorAll("[data-cta]").forEach(function(a){{a.addEventListener("click",function(){{if(window.gtag)window.gtag("event","tombala_tool_cta",{{tool:"{slug}"}})}})}});
</script>
<script defer src="/analytics.js?v=5"></script>
</body>
</html>
"""


def main():
    for slug, lang, kind, peer in PAGES:
        d = os.path.join(G, slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(build(slug, lang, kind, peer))
    print(f"gen_tombala_araclari: {len(PAGES)} sayfa")


if __name__ == "__main__":
    main()
