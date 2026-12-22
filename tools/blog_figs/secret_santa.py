# -*- coding: utf-8 -*-
"""Gizli hediye cekilisi iki yazisi (yilbasi_cekilisi, secret_santa_single_cycle): sekiller + yazi sonuna eklenen blok.
Tablo sayilari asagida hesaplanir (kesin sayim, benzetim degil). Kaynak davranis: github-pages/cekilis/draw.js."""
import math
from math import factorial
from common import *
from wave5_common import flow, BLOG, LANGS

MARK = "# Secret Santa eki"


def derange(n):
    a, b = 1, 0
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (a + b)
    return b


def no_swap(n):  # butun donguleri en az 3 uzunlukta olan permutasyonlar
    r = [1] + [0] * n
    for m in range(1, n + 1):
        r[m] = sum(factorial(m - 1) // factorial(m - k) * r[m - k] for k in range(3, m + 1))
    return r[n]


def num(x, l):
    s = format(x, ",")
    return s if l == "en" else s.replace(",", ".")


def pct(x, l):
    s = "%.1f" % x
    return {"en": s + "%", "tr": "%" + s.replace(".", ","), "es": s.replace(".", ",") + " %", "pt": s.replace(".", ",") + "%"}[l]


def arrow(d, a, b, col):
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    ang = math.atan2(by - ay, bx - ax)
    sx, sy = ax + 46 * math.cos(ang), ay + 46 * math.sin(ang)
    ex, ey = bx - 46 * math.cos(ang), by - 46 * math.sin(ang)
    d.line([sx * S, sy * S, ex * S, ey * S], fill=col, width=5 * S)
    d.polygon([(ex * S, ey * S),
               ((ex - 18 * math.cos(ang - .45)) * S, (ey - 18 * math.sin(ang - .45)) * S),
               ((ex - 18 * math.cos(ang + .45)) * S, (ey - 18 * math.sin(ang + .45)) * S)], fill=col)


def ring_fig(pid, l, title, left, right):
    im, d = canvas()
    text(d, (50, 40), title, font(34, "bold"))
    red, green = (240, 110, 110), (110, 210, 150)
    for x0, lab, col in ((50, left, red), (625, right, green)):
        rrect(d, (x0, 110, x0 + 525, 645), 16, fill=PANEL, outline=LINE, width=2)
        for i, ln in enumerate(wrap(d, lab, font(23, "bold"), 480)):
            text(d, (x0 + 262, 140 + i * 30), ln, font(23, "bold"), col, "mm")
        P = {"A": (x0 + 130, 280), "B": (x0 + 395, 280), "C": (x0 + 395, 530), "D": (x0 + 130, 530)}
        if col == red:
            for a, b in (("A", "B"), ("C", "D")):
                off = 16
                p, q = P[a], P[b]
                arrow(d, (p[0], p[1] - off), (q[0], q[1] - off), col)
                arrow(d, (q[0], q[1] + off), (p[0], p[1] + off), col)
        else:
            for a, b in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")):
                arrow(d, P[a], P[b], col)
        for k, (cx, cy) in P.items():
            d.ellipse([(cx - 38) * S, (cy - 38) * S, (cx + 38) * S, (cy + 38) * S], fill=BG, outline=TEXT, width=3 * S)
            text(d, (cx, cy), k, font(32, "bold"), TEXT, "mm")
    save(im, pid, "ring", l)


SIZES_H = (3, 4, 5, 10)
SIZES_A = (3, 4, 5, 6, 10)


def hat_table(l, head, cap):
    return {"head": head, "cap": cap, "rowhead": True,
            "rows": [[str(n), num(factorial(n), l), num(derange(n), l), pct(100 * derange(n) / factorial(n), l)] for n in SIZES_H]}


def algo_table(l, head, cap):
    return {"head": head, "cap": cap, "rowhead": True,
            "rows": [[str(n), num(derange(n), l), pct(100 * (1 - no_swap(n) / derange(n)), l), num(factorial(n - 1), l)] for n in SIZES_A]}


# ---------- yazi 1: nasil yapilir ----------
HOW = {
    "en": dict(
        tldr="List 3 to 50 names, add the pairs who must not draw each other, run the draw, then hand out matches by passing one phone around or by sending each person a private link. No sign-up, and nobody draws themselves.",
        fig=("A draw in four steps", "What the organizer does", [("info", "Names", "One name per line, 3 to 50 people, each written only once."), ("why", "Rules", "Optional: one pair per line for people who must not draw each other."), ("fix", "Draw", "Press the button. The tool looks for one big loop first."), ("info", "Hand out", "Pass the phone around, or send each person their own link.")]),
        alt="Four steps of an online Secret Santa draw: names, rules, draw, hand out", cap="The whole draw from the organizer's side.",
        t1=(["People", "Possible assignments", "Nobody draws themselves", "Chance a random one works"], "A completely random assignment is valid only about one time in three"),
        t2=(["Way to hand out", "Good for", "Watch out for"], "The two ways to hand out matches", [["Pass the phone around", "Everyone in the same room", "Tap \"Hide\" before passing the phone on"], ["Private link per person", "People who are far away", "Send one by one; the link is not encrypted"]]),
        faq=[["Can people who are not in the room take part?", "Yes. Use a private link per person and send each link only to its owner."], ["Someone joins after the draw. What now?", "Add the name and run the draw again. The old matches and links should be thrown away, so tell everyone to use the new ones."]]),
    "tr": dict(
        tldr="3 ile 50 arasında ismi yazın, birbirini çekmemesi gereken çiftleri ekleyin, çekilişi yapın, sonra sonuçları tek telefonu elden ele gezdirerek ya da herkese özel bağlantı göndererek dağıtın. Üyelik yok, kimse kendini çekmez.",
        fig=("Dört adımda çekiliş", "Düzenleyen kişinin yaptıkları", [("info", "İsimler", "Her satıra bir isim, 3 ile 50 kişi, her isim bir kez."), ("why", "Kurallar", "İsteğe bağlı: birbirini çekmemesi gerekenler, her satıra bir çift."), ("fix", "Çekiliş", "Düğmeye basın. Araç önce tek büyük bir döngü arar."), ("info", "Dağıtım", "Telefonu elden ele gezdirin ya da herkese kendi bağlantısını gönderin.")]),
        alt="Çevrim içi gizli hediye çekilişinin dört adımı: isimler, kurallar, çekiliş, dağıtım", cap="Düzenleyen açısından çekilişin tamamı.",
        t1=(["Kişi", "Olası dağılım", "Kimsenin kendini çekmediği", "Rastgele birinin geçerli olma olasılığı"], "Tamamen rastgele bir dağılım yaklaşık üç seferde bir geçerlidir"),
        t2=(["Dağıtım yolu", "Kime uygun", "Dikkat edilecek"], "Sonuçları dağıtmanın iki yolu", [["Telefonu elden ele gezdirmek", "Herkes aynı odadaysa", "Telefonu vermeden önce \"Gizle\"ye dokunun"], ["Kişiye özel bağlantı", "Uzaktaki katılımcılar", "Tek tek gönderin; bağlantı şifreli değildir"]]),
        faq=[["Odada olmayanlar katılabilir mi?", "Evet. Kişiye özel bağlantıyı kullanın ve her bağlantıyı yalnız sahibine gönderin."], ["Çekilişten sonra biri katılmak isterse?", "İsmi ekleyip çekilişi yeniden yapın. Eski sonuçlar ve bağlantılar geçersiz sayılmalı; herkese yenilerini kullanmasını söyleyin."]]),
    "es": dict(
        tldr="Escribe de 3 a 50 nombres, añade las parejas que no deben tocarse, haz el sorteo y reparte los resultados pasando un solo teléfono o enviando a cada persona un enlace privado. Sin registro, y nadie se saca a sí mismo.",
        fig=("Un sorteo en cuatro pasos", "Lo que hace quien organiza", [("info", "Nombres", "Un nombre por línea, de 3 a 50 personas, cada uno una sola vez."), ("why", "Reglas", "Opcional: una pareja por línea para quienes no deben tocarse."), ("fix", "Sorteo", "Pulsa el botón. La herramienta busca primero un solo gran círculo."), ("info", "Reparto", "Pasa el teléfono o envía a cada persona su propio enlace.")]),
        alt="Cuatro pasos de un amigo invisible en línea: nombres, reglas, sorteo, reparto", cap="Todo el sorteo visto por quien organiza.",
        t1=(["Personas", "Repartos posibles", "Nadie se saca a sí mismo", "Probabilidad de que uno al azar valga"], "Un reparto totalmente al azar solo vale más o menos una de cada tres veces"),
        t2=(["Forma de repartir", "Sirve para", "Cuidado con"], "Las dos formas de repartir los resultados", [["Pasar el teléfono", "Todos en la misma sala", "Toca \"Ocultar\" antes de pasarlo"], ["Enlace privado por persona", "Gente que está lejos", "Envíalos uno a uno; el enlace no va cifrado"]]),
        faq=[["¿Puede participar gente que no está presente?", "Sí. Usa un enlace privado por persona y envía cada enlace solo a su dueño."], ["Alguien se apunta después del sorteo. ¿Qué hago?", "Añade el nombre y repite el sorteo. Los resultados y enlaces antiguos deben descartarse: pide a todos que usen los nuevos."]]),
    "pt": dict(
        tldr="Escreva de 3 a 50 nomes, adicione os pares que não podem se tirar, faça o sorteio e distribua os resultados passando um único celular ou enviando a cada pessoa um link privado. Sem cadastro, e ninguém tira a si mesmo.",
        fig=("Um sorteio em quatro passos", "O que faz quem organiza", [("info", "Nomes", "Um nome por linha, de 3 a 50 pessoas, cada um só uma vez."), ("why", "Regras", "Opcional: um par por linha para quem não pode se tirar."), ("fix", "Sorteio", "Toque no botão. A ferramenta procura primeiro um único grande ciclo."), ("info", "Entrega", "Passe o celular ou envie a cada pessoa o próprio link.")]),
        alt="Quatro passos de um amigo secreto online: nomes, regras, sorteio, entrega", cap="O sorteio inteiro do lado de quem organiza.",
        t1=(["Pessoas", "Distribuições possíveis", "Ninguém tira a si mesmo", "Chance de uma aleatória valer"], "Uma distribuição totalmente aleatória só vale cerca de uma vez em três"),
        t2=(["Forma de entregar", "Serve para", "Atenção a"], "As duas formas de entregar os resultados", [["Passar o celular", "Todos na mesma sala", "Toque em \"Ocultar\" antes de passar"], ["Link privado por pessoa", "Quem está longe", "Envie um a um; o link não é criptografado"]]),
        faq=[["Quem não está presente pode participar?", "Sim. Use um link privado por pessoa e envie cada link somente ao dono."], ["Alguém entra depois do sorteio. E agora?", "Adicione o nome e refaça o sorteio. Os resultados e links antigos devem ser descartados: peça a todos que usem os novos."]]),
}

# ---------- yazi 2: algoritma ----------
ALG = {
    "en": dict(
        tldr="Shuffle the names with Fisher-Yates and let each person give to the next one, closing the ring at the end. Nobody gets themselves and no two people swap. With exclusion pairs, search for a ring by backtracking and fall back to a general assignment.",
        ring=("Two swaps or one ring, both without self-picks", "Two swaps: A and B, C and D", "One ring: everyone gives to the next"),
        ring_alt="Four people drawn as two mutual swaps on the left and as one ring on the right", ring_cap="Both are valid draws; only the ring hides who gives to you.",
        t=(["People", "No self-pick", "Share of those with a swap", "Single rings"], "Exact counts, not a simulation"),
        fig=("What the draw function does", "Three outcomes, in order", [("fix", "Ring search", "Up to 60 attempts, each with a budget of 4,000 steps. Success: cycle is true."), ("why", "Fallback", "A general backtracking assignment with 50,000 steps. Success: cycle is false."), ("bad", "Nothing found", "The function returns null and the page says the rules cannot be met.")]),
        alt="The draw function tries a ring, then a general assignment, then returns null", cap="The two stages and the null result.",
        faq=[["How often does a valid shuffle contain a swap?", "For 4 people 33.3% of the valid results do, for 10 people 39.3%."], ["How many different rings are there?", "(n - 1)! for n people: 6 for 4 people and 362,880 for 10."]]),
    "tr": dict(
        tldr="İsimleri Fisher-Yates ile karıştırın, herkes sıradakine hediye versin, sonuncu da ilkine. Kimse kendini çekmez, iki kişi birbirine denk gelmez. Yasak çiftler varsa geri izlemeyle döngü arayın, bulunamazsa genel dağılıma düşün.",
        ring=("İki takas ya da tek döngü: ikisinde de kimse kendini çekmez", "İki takas: A ile B, C ile D", "Tek döngü: herkes sıradakine verir"),
        ring_alt="Dört kişi solda iki karşılıklı takas, sağda tek döngü olarak çizilmiş", ring_cap="İkisi de geçerli; size kimin vereceğini yalnız döngü gizli tutar.",
        t=(["Kişi", "Kimse kendini çekmiyor", "Bunların takas içeren payı", "Tek döngü sayısı"], "Benzetim değil, kesin sayım"),
        fig=("Çekiliş fonksiyonu ne yapar", "Sırayla üç sonuç", [("fix", "Döngü arama", "En çok 60 deneme, her birine 4.000 adım. Bulursa cycle true."), ("why", "Yedek yol", "50.000 adımlık genel geri izlemeli dağılım. Bulursa cycle false."), ("bad", "Bulunamadı", "Fonksiyon null döndürür; sayfa kuralların sağlanamadığını söyler.")]),
        alt="Çekiliş fonksiyonu önce döngü, sonra genel dağılım dener, olmazsa null döndürür", cap="İki aşama ve null sonucu.",
        faq=[["Geçerli bir karıştırmada takas ne sıklıkla olur?", "4 kişide geçerli sonuçların %33,3'ünde, 10 kişide %39,3'ünde."], ["Kaç farklı döngü vardır?", "n kişi için (n - 1)!: 4 kişide 6, 10 kişide 362.880."]]),
    "es": dict(
        tldr="Baraja los nombres con Fisher-Yates y haz que cada persona regale a la siguiente, cerrando el círculo al final. Nadie se saca a sí mismo y no hay intercambios mutuos. Con parejas excluidas, busca un círculo con vuelta atrás y, si no existe, usa un reparto general.",
        ring=("Dos intercambios o un círculo, sin sacarse a sí mismo", "Dos intercambios: A y B, C y D", "Un círculo: cada uno regala al siguiente"),
        ring_alt="Cuatro personas como dos intercambios mutuos a la izquierda y como un círculo a la derecha", ring_cap="Ambos son válidos; solo el círculo oculta quién te regala.",
        t=(["Personas", "Nadie se saca a sí mismo", "De ellos, con intercambio", "Círculos únicos"], "Recuento exacto, no una simulación"),
        fig=("Qué hace la función de sorteo", "Tres resultados, en orden", [("fix", "Buscar círculo", "Hasta 60 intentos, cada uno con 4.000 pasos. Si lo halla, cycle es true."), ("why", "Plan B", "Reparto general con vuelta atrás y 50.000 pasos. Si lo halla, cycle es false."), ("bad", "Sin solución", "La función devuelve null y la página avisa de que las reglas no se pueden cumplir.")]),
        alt="La función intenta un círculo, luego un reparto general y si no devuelve null", cap="Las dos fases y el resultado null.",
        faq=[["¿Cuántas veces hay un intercambio en un reparto válido?", "Con 4 personas en el 33,3 % de los resultados válidos; con 10, en el 39,3 %."], ["¿Cuántos círculos distintos hay?", "(n - 1)! para n personas: 6 con 4 y 362.880 con 10."]]),
    "pt": dict(
        tldr="Embaralhe os nomes com Fisher-Yates e faça cada pessoa presentear a próxima, fechando o ciclo no fim. Ninguém tira a si mesmo e não há trocas mútuas. Com pares proibidos, procure um ciclo com retrocesso e, se não houver, use uma distribuição geral.",
        ring=("Duas trocas ou um ciclo, sem tirar a si mesmo", "Duas trocas: A e B, C e D", "Um ciclo: cada um presenteia o próximo"),
        ring_alt="Quatro pessoas como duas trocas mútuas à esquerda e como um ciclo à direita", ring_cap="Os dois são válidos; só o ciclo esconde quem presenteia você.",
        t=(["Pessoas", "Ninguém tira a si mesmo", "Desses, com troca", "Ciclos únicos"], "Contagem exata, não simulação"),
        fig=("O que a função de sorteio faz", "Três resultados, nesta ordem", [("fix", "Buscar ciclo", "Até 60 tentativas, cada uma com 4.000 passos. Se achar, cycle é true."), ("why", "Plano B", "Distribuição geral com retrocesso e 50.000 passos. Se achar, cycle é false."), ("bad", "Sem solução", "A função devolve null e a página avisa que as regras não podem ser cumpridas.")]),
        alt="A função tenta um ciclo, depois uma distribuição geral e, se falhar, devolve null", cap="As duas fases e o resultado null.",
        faq=[["Com que frequência um sorteio válido tem uma troca?", "Com 4 pessoas em 33,3% dos resultados válidos; com 10, em 39,3%."], ["Quantos ciclos diferentes existem?", "(n - 1)! para n pessoas: 6 com 4 e 362.880 com 10."]]),
}

CODE = """function shuffle(a, rnd) {
  a = a.slice();
  for (var i = a.length - 1; i > 0; i--) {
    var j = Math.floor(rnd() * (i + 1));
    var t = a[i]; a[i] = a[j]; a[j] = t;
  }
  return a;
}"""


def append(module, nsec, blocks, body):
    path = os.path.join(BLOG, module + ".py")
    src = open(path, "rb").read().decode("utf-8")
    g = {"__file__": path}
    exec(src, g)
    if MARK in src:
        return
    counts = {l: len(g["POST"][l]["sections"]) for l in LANGS}
    assert counts == dict.fromkeys(LANGS, nsec), (module, counts)
    nl = "\r\n" if "\r\n" in src else "\n"
    lines = [MARK + " (22.12.2026): kisa cevap, sema, tablo, ek sorular", "_SS = " + repr(blocks),
             "for _l, _d in _SS.items():", "    _c = POST[_l]; _s = _c['sections']; assert len(_s) == %d" % nsec,
             "    _c['tldr'] = _d['tldr']", "    _c['faq'] = list(_c['faq']) + _d['faq']"] + body + ["POST['updated'] = '2026-12-22'"]
    open(path, "wb").write((src.rstrip("\r\n") + nl + nl + nl.join(lines) + nl).encode("utf-8"))
    print("eklendi:", module)


def pid_of(module):
    g = {}
    exec(open(os.path.join(BLOG, module + ".py"), encoding="utf-8").read(), g)
    return g["POST"]["id"]


def main():
    how, alg = {}, {}
    p1, p2 = pid_of("yilbasi_cekilisi"), pid_of("secret_santa_single_cycle")
    for l in LANGS:
        h, a = HOW[l], ALG[l]
        if l != "tr":
            assert not set("ığşİĞŞ") & set(repr(h) + repr(a)), l
        flow(p1, l, *h["fig"])
        flow(p2, l, *a["fig"])
        ring_fig(p2, l, *a["ring"])
        head2, cap2, rows2 = h["t2"]
        how[l] = dict(tldr=h["tldr"], faq=h["faq"], t1=hat_table(l, *h["t1"]), t2={"head": head2, "cap": cap2, "rows": rows2, "rowhead": True},
                      fig={"img": "flow.{lang}.webp", "alt": h["alt"], "cap": h["cap"]})
        alg[l] = dict(tldr=a["tldr"], faq=a["faq"], t=algo_table(l, *a["t"]),
                      ring={"img": "ring.{lang}.webp", "alt": a["ring_alt"], "cap": a["ring_cap"]},
                      fig={"img": "flow.{lang}.webp", "alt": a["alt"], "cap": a["cap"]})
    append("yilbasi_cekilisi", 10, how, ["    _s[1]['table'] = _d['t1']", "    _s[3]['fig'] = _d['fig']", "    _s[5]['table'] = _d['t2']"])
    append("secret_santa_single_cycle", 7, alg, ["    _s[1]['table'] = _d['t']", "    _s[2]['fig'] = _d['ring']", "    _s[3]['code'] = %r" % CODE, "    _s[5]['fig'] = _d['fig']"])


if __name__ == "__main__":
    main()
