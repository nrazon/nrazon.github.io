# -*- coding: utf-8 -*-
"""Dalga 3 surec notlari sekilleri (K91, K90, K86, K80). Yalniz yazilardaki bilgiyi cizer. Kullanim: py -3 -X utf8 tools/blog_figs/wave3_notes.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *
from PIL import Image

M, A, S_, K = "merge-puzzle-redesign-playtest", "prerelease-static-audit", "solo-launch-numbers", "kmp-what-stays-platform-specific"
LANGS = ["en", "tr", "es", "pt"]
COL = (BLU, GRN, YEL, RED)

MERGE = {
    "en": ("From open board to levels", "The order in which the design changed", [("1", "Open board: the first phone build. The playtest found it boring"), ("2", "Level-based puzzle: one goal, limited pieces, three stars, no timer, no energy"), ("3", "World 2 failed: dark, flat, repetitive, too easy"), ("4", "Three new looks: sunny garden, seaside, candy village. Characters and visible rewards"), ("5", "Wind rule removed, rainbow piece added")]),
    "tr": ("Açık tahtadan bölümlere", "Tasarımın değişme sırası", [("1", "Açık tahta: ilk telefon yapısı. Oynanış testi sıkıcı buldu"), ("2", "Bölümlü bulmaca: tek hedef, sınırlı parça, üç yıldız, süre ve enerji yok"), ("3", "2. dünya kaldı: karanlık, düz, tekrar eden, fazla kolay"), ("4", "Üç yeni görünüm: güneşli bahçe, sahil, şeker köyü. Karakterler ve görünür ödüller"), ("5", "Rüzgâr kuralı silindi, gökkuşağı parçası eklendi")]),
    "es": ("Del tablero abierto a los niveles", "El orden en que cambió el diseño", [("1", "Tablero abierto: primera versión en el móvil. La prueba la encontró aburrida"), ("2", "Puzle por niveles: un objetivo, piezas limitadas, tres estrellas, sin reloj ni energía"), ("3", "El mundo 2 falló: oscuro, plano, repetitivo, demasiado fácil"), ("4", "Tres estilos nuevos: jardín soleado, costa, pueblo de caramelo. Personajes y premios visibles"), ("5", "Se quitó la regla del viento y se añadió la pieza arcoíris")]),
    "pt": ("Do tabuleiro aberto às fases", "A ordem em que o design mudou", [("1", "Tabuleiro aberto: primeira versão no celular. O teste achou chato"), ("2", "Quebra-cabeça por fases: um objetivo, peças limitadas, três estrelas, sem relógio nem energia"), ("3", "O mundo 2 falhou: escuro, chapado, repetitivo, fácil demais"), ("4", "Três visuais novos: jardim ensolarado, litoral, vila de doces. Personagens e prêmios visíveis"), ("5", "A regra do vento saiu e entrou a peça arco-íris")]),
}
AUDIT = {
    "en": ("Four answers, only one blocks", "What each check can return", [("GECTI", "The pattern is in the code"), ("KALDI", "It is missing. Exit code 1, the release is blocked"), ("BAK", "Code cannot decide. A person has to look"), ("-", "The check does not apply to this app")], "A pattern being present does not prove that it works."),
    "tr": ("Dört yanıt, yalnız biri engeller", "Her denetimin döndürebilecekleri", [("GECTI", "Kalıp kodda var"), ("KALDI", "Kalıp yok. Çıkış kodu 1, sürüm engellenir"), ("BAK", "Kod karar veremez. Bir insanın bakması gerekir"), ("-", "Denetim bu uygulama için geçerli değil")], "Kalıbın var olması, çalıştığını kanıtlamaz."),
    "es": ("Cuatro respuestas, solo una bloquea", "Lo que puede devolver cada control", [("GECTI", "El patrón está en el código"), ("KALDI", "Falta. Código de salida 1, se bloquea la versión"), ("BAK", "El código no puede decidir. Tiene que mirar una persona"), ("-", "El control no se aplica a esta aplicación")], "Que el patrón exista no demuestra que funcione."),
    "pt": ("Quatro respostas, só uma bloqueia", "O que cada verificação pode devolver", [("GECTI", "O padrão está no código"), ("KALDI", "Falta. Código de saída 1, o lançamento é barrado"), ("BAK", "O código não decide. Uma pessoa precisa olhar"), ("-", "A verificação não se aplica a este app")], "O padrão existir não prova que funciona."),
}
LAUNCH = {
    "en": ("Device acquisitions, 1 to 7 December", "94 in total; 85 of them from Google Play explore", "Play explore, per day", "Dec", "Plus 1 paid or direct and 8 not attributed, shown only as weekly totals"),
    "tr": ("Cihaz edinimi, 1-7 Aralık", "Toplam 94; 85'i Google Play keşfinden", "Play keşfi, günlük", "Ara", "Ayrıca 1 ücretli/doğrudan ve 8 ilişkilendirilmemiş; yalnız haftalık toplam olarak"),
    "es": ("Adquisiciones de dispositivos, del 1 al 7 de diciembre", "94 en total; 85 desde Explorar de Google Play", "Explorar de Play, por día", "dic", "Además 1 de pago o directa y 8 sin atribuir, solo como totales semanales"),
    "pt": ("Aquisições de dispositivos, de 1 a 7 de dezembro", "94 no total; 85 pela descoberta do Google Play", "Descoberta do Play, por dia", "dez", "Mais 1 paga ou direta e 8 não atribuídas, só como totais da semana"),
}
KMP = {
    "en": ("One shared module, two thin shells", "Shared screens call interfaces; each shell implements them", ("Android shell", "Widgets, in-app update, billing, image share card"), ("Shared module", "Domain logic, content, calculations, all screens, interfaces"), ("iOS shell", "Banner ads and consent in Swift, analytics bridge, App Store specifics")),
    "tr": ("Tek ortak modül, iki ince kabuk", "Ortak ekranlar arayüzleri çağırır; her kabuk kendi uygular", ("Android kabuğu", "Widget'lar, uygulama içi güncelleme, satın alma, görsel paylaşım kartı"), ("Ortak modül", "Alan mantığı, içerik, hesaplar, tüm ekranlar, arayüzler"), ("iOS kabuğu", "Swift'te banner reklam ve onay, analitik köprüsü, App Store ayrıntıları")),
    "es": ("Un módulo compartido y dos capas finas", "Las pantallas compartidas llaman interfaces; cada capa las implementa", ("Capa Android", "Widgets, actualización en la app, compras, tarjeta de imagen para compartir"), ("Módulo compartido", "Lógica, contenido, cálculos, todas las pantallas, interfaces"), ("Capa iOS", "Banner y consentimiento en Swift, puente de analítica, detalles de App Store")),
    "pt": ("Um módulo compartilhado e duas cascas finas", "As telas compartilhadas chamam interfaces; cada casca as implementa", ("Casca Android", "Widgets, atualização no app, compras, cartão de imagem para compartilhar"), ("Módulo compartilhado", "Lógica, conteúdo, cálculos, todas as telas, interfaces"), ("Casca iOS", "Banner e consentimento em Swift, ponte de analytics, detalhes da App Store")),
}


def fig_launch(lang):
    title, sub, lab, mon, note = LAUNCH[lang]; im, d = canvas()
    text(d, (60, 36), title, font(34, "bold")); text(d, (60, 90), sub, font(22), DIM)
    v = [15, 10, 11, 8, 12, 17, 12]
    assert sum(v) == 85
    text(d, (60, 150), lab, font(22, "semi"), GRN)
    for i, n in enumerate(v):
        x = 90 + i * 150; h = n / 17 * 340
        rrect(d, (x, 560 - h, x + 110, 560), 10, fill=GRN)
        text(d, (x + 55, 560 - h - 22), str(n), font(28, "bold"), TEXT, "mm")
        text(d, (x + 55, 586), f"{i + 1} {mon}", font(21), DIM, "mm")
    text(d, (600, 640), note, font(20), DIM, "mm")
    assert d.textlength(note, font=font(20)) / S <= 1140
    save(im, S_, "daily", lang)


if __name__ == "__main__":
    for lang in LANGS:
        t, s, items = MERGE[lang]
        timeline(M, "path", lang, t, s, [(a, b, COL[i % 4]) for i, (a, b) in enumerate(items)])
        t, s, items, note = AUDIT[lang]
        steps(A, "states", lang, t, s, [(a, b, c) for (a, b), c in zip(items, (GRN, RED, YEL, BLU))], note, arrows=False)
        fig_launch(lang)
        t, s, a, b, c = KMP[lang]
        steps(K, "layers", lang, t, s, [(a[0], a[1], GRN), (b[0], b[1], BLU), (c[0], c[1], YEL)], arrows=False)
    for l in LANGS:  # Lumisprigs ekrani
        im = Image.open(os.path.join(os.path.dirname(G), "Lumisprigs", "market_assets", "screenshots", l, "02_beach.png")).convert("RGB")
        os.makedirs(os.path.join(G, "blog", "img", M), exist_ok=True)
        im.resize((360, round(360 * im.height / im.width)), Image.LANCZOS).save(os.path.join(G, "blog", "img", M, f"beach.{l}.webp"), "WEBP", quality=88, method=6)
