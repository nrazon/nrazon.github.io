# -*- coding: utf-8 -*-
"""ludo-pachisi-history-kizma-birader (K98) sekilleri. Kullanim: py -3 -X utf8 tools/blog_figs/ludo_history.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "ludo-pachisi-history-kizma-birader"
T = {
 "en": (("From Pachisi to Ludo", "Only the dates that are reasonably solid", [("Undated", "Pachisi and Chaupar are played in India; exact dates are not firmly established", DIM), ("19th century", "British travellers bring Pachisi home; versions are sold in Britain and the United States", BLU), ("1891", "The simplified game is patented in England as Royal Ludo", GRN), ("1896", "It is sold under the name Ludo", GRN), ("Today", "Paper boards, wooden sets and phones", YEL)]),
        ("One Ludo turn, step by step", "The core rules as most families play them", [("Roll a six", "Only a six takes a piece out of the yard; in most versions it also gives another turn", YEL), ("Choose a piece", "Push the front runner or bring out a new one", BLU), ("Move or capture", "Landing exactly on a rival sends that piece back to its yard", RED), ("Home", "Race all four pieces into the finish area", GRN)], "House rules differ: capture, blocks and the exact roll to enter home. Agree before the first roll.")),
 "tr": (("Pachisi'den Ludo'ya", "Yalnız görece sağlam tarihler", [("Tarihsiz", "Pachisi ve Chaupar Hindistan'da oynanır; kesin tarihler saptanmış değil", DIM), ("19. yüzyıl", "Britanyalılar Pachisi'yi ülkelerine taşır; sürümleri Britanya ve ABD'de satılır", BLU), ("1891", "Sadeleştirilmiş oyun İngiltere'de Royal Ludo adıyla patentlenir", GRN), ("1896", "Ludo adıyla satılır", GRN), ("Bugün", "Karton tahtalar, ahşap setler ve telefonlar", YEL)]),
        ("Bir Ludo turu, adım adım", "Çoğu ailenin oynadığı temel kurallar", [("Altı at", "Piyon evden yalnız altı ile çıkar; çoğu sürümde bir tur daha verir", YEL), ("Piyon seç", "Öndekini ilerlet ya da yeni piyon çıkar", BLU), ("Git ya da kır", "Rakibin üstüne tam gelmek onu evine gönderir", RED), ("Eve var", "Dört piyonu da bitiş alanına ulaştır", GRN)], "Ev kuralları değişir: kırma, blok ve eve girmek için gereken zar. İlk atıştan önce anlaşın.")),
 "es": (("Del pachisi al ludo", "Solo las fechas razonablemente firmes", [("Sin fecha", "Pachisi y chaupar se juegan en la India; no hay fechas exactas firmes", DIM), ("Siglo XIX", "Los británicos llevan el pachisi a casa; se venden versiones en Gran Bretaña y Estados Unidos", BLU), ("1891", "El juego simplificado se patenta en Inglaterra como Royal Ludo", GRN), ("1896", "Se vende con el nombre Ludo", GRN), ("Hoy", "Tableros de cartón, juegos de madera y móviles", YEL)]),
        ("Un turno de ludo, paso a paso", "Las reglas básicas más comunes", [("Saca un seis", "Solo el seis saca una ficha de casa; en la mayoría da otro turno", YEL), ("Elige ficha", "Avanza la primera o saca una nueva", BLU), ("Mueve o captura", "Caer exactamente sobre un rival lo devuelve a su casa", RED), ("Meta", "Lleva las cuatro fichas a la zona final", GRN)], "Las reglas de la casa varían: capturas, bloqueos y tirada exacta para entrar. Acuérdenlo antes.")),
 "pt": (("Do pachisi ao ludo", "Só as datas razoavelmente firmes", [("Sem data", "Pachisi e chaupar são jogados na Índia; não há datas exatas firmes", DIM), ("Século XIX", "Britânicos levam o pachisi para casa; versões são vendidas na Grã-Bretanha e nos EUA", BLU), ("1891", "O jogo simplificado é patenteado na Inglaterra como Royal Ludo", GRN), ("1896", "É vendido com o nome Ludo", GRN), ("Hoje", "Tabuleiros de papelão, de madeira e celulares", YEL)]),
        ("Uma jogada no ludo, passo a passo", "As regras básicas mais comuns", [("Tire um seis", "Só o seis tira uma peça da base; na maioria dá mais uma jogada", YEL), ("Escolha a peça", "Avance a da frente ou tire uma nova", BLU), ("Mova ou capture", "Cair exatamente sobre um rival o manda de volta", RED), ("Chegada", "Leve as quatro peças à área final", GRN)], "Regras da casa variam: captura, bloqueios e o número exato para entrar. Combinem antes.")),
}
for lg, (tl, st) in T.items():
    timeline(PID, "timeline", lg, *tl)
    steps(PID, "turn", lg, *st[:3], note=st[3])
print("tamam")
