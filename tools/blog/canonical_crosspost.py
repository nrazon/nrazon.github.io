# Yazi: canonical baglantiyla capraz yayin. Kaynak: Referans/DEVTO_MEDIUM_AKISI.md, Araclar/devto/medium_kuyruk_yontemi.md (28.11: 4/5 taslakta canonical geri dondu; 24 saatte ~15 siniri 22.11'de goruldu), Araclar/devto/devto_post.py (canonical_url).
POST = {"tags": ["devlog", "tools"],
    "id": "canonical-link-cross-posting-blog", "app": None, "date": "2026-12-17",
    "en": {
        "slug": "republishing-blog-posts-on-writing-platforms-with-a-canonical-link",
        "title": "Republishing Blog Posts Elsewhere Without Losing the Original",
        "desc": "I publish on my own site and repost on writing platforms. How the canonical link works, what went wrong, and why I reload the page to check it.",
        "intro": "My articles are written for my own site. I also want them where developers already read, which for me means DEV.to and Medium. Copies of the same text can compete with each other in search, so every copy has to say where the original is.",
        "sections": [
            {"h": "What a canonical link says", "p": ["A canonical link is a line in a page's head that names the address you consider the original. Search engines treat it as a strong hint, not a command. It does not stop anyone reading the copy, and it does not remove the copy from the platform."]},
            {"h": "DEV.to: set it through the API", "p": ["DEV.to has an API, so a small script sends each English article with a canonical_url field pointing to my site. The same script rewrites links inside the body and picks a cover. I send a few articles a day, not the whole archive at once."]},
            {"h": "Medium: import, then correct", "p": ["I have no publishing API to use for Medium, so I import from the DEV.to address. The import then records DEV.to as the canonical address, which is not what I want. In the story's advanced settings I change it to my site, and I rewrite the closing \"Originally published at\" line to my address too."]},
            {"h": "The setting that did not stick", "p": ["To save time I once set the canonical field with a script in the browser and pressed the save button. It looked fine. After reloading, four of five drafts still had the old address.", "Typing into the field and saving worked. The lesson is not about one website: a change is done when you reload the page and the value is still there. A button that reacts is not proof."]},
            {"h": "A limit on scheduling", "p": ["Medium stops you after roughly 15 stories published or scheduled within 24 hours, with a message saying so. The count follows when you schedule, not the dates you pick. If you move a backlog, spread the work over more than one day."]},
            {"h": "My order of work", "ul": ["Publish on my site first and check that the page is live.", "Send to DEV.to with canonical_url.", "Import to Medium, fix the canonical link and the closing line.", "Reload and read both values.", "Only then schedule."], "p2": ["The order matters. A copy that is live with the wrong canonical address for a while is the thing this is meant to prevent."]},
        ],
        "faq": [
            ["Does republishing hurt search ranking?", "It can split signals between copies. A canonical link pointing to the original is the usual way to reduce that."],
            ["Is a canonical link a guarantee?", "No. Search engines may choose a different address. It is a strong signal."],
            ["How do I check a canonical link?", "View the page source and look for link rel=canonical, or use the platform's settings and reload."],
            ["Should the copy also mention the original in text?", "I add a closing line with the address, for people rather than for search engines."],
        ],
    },
    "tr": {
        "slug": "blog-yazilarini-yazi-platformlarina-canonical-baglantiyla-tasimak",
        "title": "Yazıyı Başka Yerde Yayınlarken Aslını Kaybetmemek",
        "desc": "Yazıları önce kendi sitemde yayınlayıp yazı platformlarına taşıyorum. Canonical bağlantı nasıl çalışıyor, ne ters gitti ve neden yenileyip bakıyorum.",
        "intro": "Yazılarımı kendi sitem için yazıyorum. Geliştiricilerin zaten okuduğu yerlerde de bulunsun istiyorum; benim için bu DEV.to ve Medium demek. Aynı metnin kopyaları aramada birbiriyle yarışabiliyor, o yüzden her kopyanın aslının nerede olduğunu söylemesi gerekiyor.",
        "sections": [
            {"h": "Canonical bağlantı ne söyler", "p": ["Canonical bağlantı, sayfanın başlık bölümünde asıl saydığınız adresi söyleyen bir satırdır. Arama motorları bunu emir değil güçlü bir ipucu olarak alır. Kopyanın okunmasını engellemez, kopyayı platformdan da kaldırmaz."]},
            {"h": "DEV.to: arayüzle ayarlanıyor", "p": ["DEV.to'nun bir API'si var; küçük bir betik her İngilizce yazıyı canonical_url alanı sitemi gösterecek şekilde gönderiyor. Aynı betik gövdedeki bağlantıları düzeltiyor ve kapak seçiyor. Bütün arşivi bir anda değil, günde birkaç yazı gönderiyorum."]},
            {"h": "Medium: içe aktar, sonra düzelt", "p": ["Medium için kullanabildiğim bir yayın API'si yok, bu yüzden DEV.to adresinden içe aktarıyorum. İçe aktarma asıl adres olarak DEV.to'yu kaydediyor, istediğim bu değil. Yazının gelişmiş ayarlarında adresi siteme çeviriyor, sondaki \"Originally published at\" satırını da kendi adresimle yeniden yazıyorum."]},
            {"h": "Tutmayan ayar", "p": ["Zaman kazanmak için bir keresinde canonical alanını tarayıcıda betikle doldurup kaydet düğmesine bastım. Her şey yolunda görünüyordu. Sayfayı yenileyince beş taslağın dördünde eski adres duruyordu.", "Alana yazarak kaydetmek işe yaradı. Ders tek bir siteye özgü değil: değişiklik, sayfayı yenilediğinizde değer hâlâ oradaysa yapılmıştır. Tepki veren bir düğme kanıt değildir."]},
            {"h": "Zamanlamada bir sınır", "p": ["Medium, 24 saat içinde yaklaşık 15 yazı yayınlandıktan ya da zamanlandıktan sonra bunu söyleyen bir uyarıyla sizi durduruyor. Sayım seçtiğiniz tarihlere değil zamanlama anına göre yapılıyor. Birikmiş yazı taşıyorsanız işi birden fazla güne yayın."]},
            {"h": "Çalışma sıram", "ul": ["Önce sitemde yayınla ve sayfanın açıldığını doğrula.", "canonical_url ile DEV.to'ya gönder.", "Medium'a içe aktar, canonical bağlantıyı ve son satırı düzelt.", "Sayfayı yenile ve iki değeri de oku.", "Ancak ondan sonra zamanla."], "p2": ["Sıra önemli. Yanlış asıl adresle bir süre yayında kalan kopya, tam da önlemek istediğim şey."]},
        ],
        "faq": [
            ["Başka yerde yeniden yayınlamak aramaya zarar verir mi?", "Sinyalleri kopyalar arasında bölebilir. Aslı gösteren canonical bağlantı bunu azaltmanın olağan yolu."],
            ["Canonical bağlantı garanti mi?", "Hayır. Arama motoru başka bir adres seçebilir. Güçlü bir sinyaldir."],
            ["Canonical bağlantıyı nasıl kontrol ederim?", "Sayfa kaynağında link rel=canonical arayın ya da platform ayarına bakıp sayfayı yenileyin."],
            ["Kopyada aslı metin olarak da anmalı mı?", "Ben sona adresi yazan bir satır ekliyorum; arama motorlarından çok insanlar için."],
        ],
    },
    "es": {
        "slug": "republicar-articulos-en-plataformas-con-enlace-canonico",
        "title": "Republicar tus artículos sin perder el original",
        "desc": "Publico en mi sitio y republico en plataformas de escritura. Cómo funciona el enlace canónico, qué falló y por qué recargo la página para comprobarlo.",
        "intro": "Escribo los artículos para mi sitio. También quiero que estén donde los programadores ya leen, que para mí son DEV.to y Medium. Las copias de un mismo texto pueden competir entre sí en las búsquedas, así que cada copia debe decir dónde está el original.",
        "sections": [
            {"h": "Qué dice un enlace canónico", "p": ["Es una línea en la cabecera de la página que indica la dirección que consideras original. Los buscadores la toman como una pista fuerte, no como una orden. No impide leer la copia ni la retira de la plataforma."]},
            {"h": "DEV.to: se fija con la API", "p": ["DEV.to tiene API, así que un pequeño script envía cada artículo en inglés con el campo canonical_url apuntando a mi sitio. El mismo script ajusta los enlaces del texto y elige portada. Envío unos pocos al día, no todo el archivo de golpe."]},
            {"h": "Medium: importar y corregir", "p": ["No tengo una API de publicación para Medium, así que importo desde la dirección de DEV.to. La importación anota DEV.to como dirección canónica, que no es lo que quiero. En los ajustes avanzados la cambio por la de mi sitio y reescribo también la línea final \"Originally published at\"."]},
            {"h": "El ajuste que no se guardó", "p": ["Para ahorrar tiempo, una vez rellené el campo canónico con un script en el navegador y pulsé guardar. Parecía correcto. Al recargar, cuatro de cinco borradores seguían con la dirección antigua.", "Escribir en el campo y guardar sí funcionó. La lección no es de una sola web: un cambio está hecho cuando recargas y el valor sigue ahí. Un botón que responde no es una prueba."]},
            {"h": "Un límite al programar", "p": ["Medium te frena tras unas 15 historias publicadas o programadas en 24 horas, con un aviso que lo explica. La cuenta va por el momento en que programas, no por las fechas elegidas. Si mueves muchos textos, repártelos en varios días."]},
            {"h": "Mi orden de trabajo", "ul": ["Publicar primero en mi sitio y comprobar que la página está en línea.", "Enviar a DEV.to con canonical_url.", "Importar en Medium y corregir el enlace canónico y la línea final.", "Recargar y leer ambos valores.", "Solo entonces programar."], "p2": ["El orden importa. Una copia publicada un tiempo con la dirección canónica equivocada es justo lo que se quiere evitar."]},
        ],
        "faq": [
            ["¿Republicar perjudica el posicionamiento?", "Puede repartir señales entre copias. Un enlace canónico al original es la forma habitual de reducirlo."],
            ["¿El enlace canónico es una garantía?", "No. El buscador puede elegir otra dirección. Es una señal fuerte."],
            ["¿Cómo lo compruebo?", "Mira el código de la página y busca link rel=canonical, o revisa los ajustes de la plataforma y recarga."],
            ["¿La copia debe mencionar el original en el texto?", "Añado una línea final con la dirección, más para las personas que para los buscadores."],
        ],
    },
    "pt": {
        "slug": "republicar-artigos-em-plataformas-com-link-canonico",
        "title": "Republicando seus artigos sem perder o original",
        "desc": "Publico no meu site e republico em plataformas de escrita. Como funciona o link canônico, o que deu errado e por que recarrego a página para conferir.",
        "intro": "Escrevo os artigos para o meu site. Também quero que estejam onde os desenvolvedores já leem, que para mim é o DEV.to e o Medium. Cópias do mesmo texto podem competir entre si na busca, então cada cópia precisa dizer onde está o original.",
        "sections": [
            {"h": "O que diz um link canônico", "p": ["É uma linha no cabeçalho da página que informa o endereço que você considera o original. Os buscadores tratam como uma dica forte, não como ordem. Não impede ninguém de ler a cópia nem a tira da plataforma."]},
            {"h": "DEV.to: definido pela API", "p": ["O DEV.to tem API, então um pequeno script envia cada artigo em inglês com o campo canonical_url apontando para o meu site. O mesmo script ajusta os links do texto e escolhe a capa. Envio poucos por dia, não o arquivo inteiro de uma vez."]},
            {"h": "Medium: importar e corrigir", "p": ["Não tenho uma API de publicação para o Medium, então importo a partir do endereço do DEV.to. A importação registra o DEV.to como endereço canônico, que não é o que quero. Nas configurações avançadas troco pelo do meu site e reescrevo também a linha final \"Originally published at\"."]},
            {"h": "A configuração que não ficou", "p": ["Para ganhar tempo, uma vez preenchi o campo canônico com um script no navegador e cliquei em salvar. Parecia certo. Ao recarregar, quatro de cinco rascunhos continuavam com o endereço antigo.", "Digitar no campo e salvar funcionou. A lição não vale só para um site: a mudança está feita quando você recarrega e o valor continua lá. Um botão que responde não é prova."]},
            {"h": "Um limite no agendamento", "p": ["O Medium barra depois de cerca de 15 textos publicados ou agendados em 24 horas, com um aviso dizendo isso. A contagem vale pelo momento em que você agenda, não pelas datas escolhidas. Se for mover um acervo, divida em mais de um dia."]},
            {"h": "Minha ordem de trabalho", "ul": ["Publicar primeiro no meu site e conferir que a página está no ar.", "Enviar ao DEV.to com canonical_url.", "Importar no Medium e corrigir o link canônico e a linha final.", "Recarregar e ler os dois valores.", "Só então agendar."], "p2": ["A ordem importa. Uma cópia no ar por um tempo com o endereço canônico errado é justamente o que se quer evitar."]},
        ],
        "faq": [
            ["Republicar prejudica o ranqueamento?", "Pode dividir sinais entre as cópias. Um link canônico para o original é o jeito usual de reduzir isso."],
            ["O link canônico é garantia?", "Não. O buscador pode escolher outro endereço. É um sinal forte."],
            ["Como conferir?", "Veja o código-fonte e procure link rel=canonical, ou olhe as configurações da plataforma e recarregue."],
            ["A cópia deve citar o original no texto?", "Coloco uma linha final com o endereço, mais para as pessoas do que para os buscadores."],
        ],
    },
}

# ek bolumler (uzunluk kurali: dil basina yaklasik 1000+ kelime), son bolumden once
POST["en"]["sections"][-1:-1] = [
    {"h": "Why publish on my own site first", "p": ["My site is the only place where I control the address, the layout and the translations. Each article exists there in four languages; the copies elsewhere are English only. If a platform changes its rules or closes, nothing of mine disappears with it.", "Publishing there first also gives the copies something to point at. A canonical link to a page that is not live yet is worse than none."]},
    {"h": "Links and pictures inside the text", "p": ["A copy is more than the text. Links between my articles should still work, so the script rewrites them to full addresses, and it chooses a cover picture for each post. A relative link that works on my site would break on another one.", "The script also remembers which articles were already sent, so running it twice does not create duplicates on the platform."]},
    {"h": "Keeping track", "p": ["With many articles the hard part is no longer the publishing but knowing the state of each one: on the site, sent, imported, scheduled. I keep that in a small status file that a script prints as a table.", "It also keeps me from guessing. Before saying how many are left, I run the command instead of relying on memory."]},
    {"h": "What the canonical link does not solve", "p": ["It does not make a copy rank, and it does not promise that the original will. It only states which address is the source. Traffic that reads the copy on the platform stays on the platform unless the article itself gives a reason to visit.", "So the closing line with the original address is there for people, and the canonical link is there for machines."]},
]
POST["tr"]["sections"][-1:-1] = [
    {"h": "Neden önce kendi sitemde", "p": ["Adresi, düzeni ve çevirileri yalnız kendi sitemde ben belirliyorum. Her yazı orada dört dilde; başka yerdeki kopyalar yalnız İngilizce. Bir platform kurallarını değiştirirse ya da kapanırsa bana ait hiçbir şey onunla birlikte kaybolmuyor.", "Önce orada yayınlamak kopyalara gösterecek bir adres de veriyor. Henüz yayında olmayan bir sayfayı gösteren canonical bağlantı, hiç olmamasından kötü."]},
    {"h": "Metnin içindeki bağlantılar ve görseller", "p": ["Kopya yalnız metin değil. Yazılarım arasındaki bağlantılar çalışmaya devam etmeli, bu yüzden betik onları tam adrese çeviriyor ve her yazıya bir kapak seçiyor. Sitemde çalışan göreli bir bağlantı başka yerde kırılır.", "Betik hangi yazıların gönderildiğini de hatırlıyor; iki kez çalıştırmak platformda kopya oluşturmuyor."]},
    {"h": "Takibi tutmak", "p": ["Yazı sayısı artınca zor olan yayınlamak değil, her birinin durumunu bilmek: sitede, gönderildi, içe aktarıldı, zamanlandı. Bunu bir betiğin tablo olarak bastığı küçük bir durum dosyasında tutuyorum.", "Bu beni tahmin yürütmekten de alıkoyuyor. Kaç tane kaldığını söylemeden önce hafızama güvenmek yerine komutu çalıştırıyorum."]},
    {"h": "Canonical bağlantının çözmediği şey", "p": ["Kopyayı üst sıraya çıkarmıyor, aslının çıkacağına da söz vermiyor. Yalnız hangi adresin kaynak olduğunu söylüyor. Kopyayı platformda okuyan kişi, yazı ziyaret için bir sebep vermedikçe platformda kalıyor.", "Yani sondaki asıl adres satırı insanlar için, canonical bağlantı makineler için."]},
]
POST["es"]["sections"][-1:-1] = [
    {"h": "Por qué primero en mi sitio", "p": ["Mi sitio es el único lugar donde controlo la dirección, el diseño y las traducciones. Cada artículo existe allí en cuatro idiomas; las copias de fuera solo en inglés. Si una plataforma cambia sus reglas o cierra, nada mío desaparece con ella.", "Publicar allí primero también da a las copias algo a lo que apuntar. Un enlace canónico a una página que aún no existe es peor que ninguno."]},
    {"h": "Enlaces e imágenes dentro del texto", "p": ["Una copia es más que el texto. Los enlaces entre mis artículos deben seguir funcionando, así que el script los convierte en direcciones completas y elige una portada para cada uno. Un enlace relativo que funciona en mi sitio se rompería en otro.", "El script además recuerda qué artículos ya se enviaron, para que ejecutarlo dos veces no cree duplicados."]},
    {"h": "Llevar la cuenta", "p": ["Con muchos artículos lo difícil ya no es publicar, sino saber el estado de cada uno: en el sitio, enviado, importado, programado. Lo guardo en un pequeño archivo de estado que un script muestra como tabla.", "También evita que adivine. Antes de decir cuántos quedan ejecuto el comando en lugar de fiarme de la memoria."]},
    {"h": "Lo que el enlace canónico no resuelve", "p": ["No hace que la copia posicione ni promete que lo haga el original. Solo declara qué dirección es la fuente. Quien lee la copia en la plataforma se queda allí salvo que el artículo dé un motivo para visitar.", "Así que la línea final con la dirección es para las personas y el enlace canónico, para las máquinas."]},
]
POST["pt"]["sections"][-1:-1] = [
    {"h": "Por que primeiro no meu site", "p": ["Meu site é o único lugar onde controlo o endereço, o layout e as traduções. Cada artigo existe ali em quatro idiomas; as cópias fora são só em inglês. Se uma plataforma mudar as regras ou fechar, nada meu some junto.", "Publicar ali primeiro também dá às cópias algo para apontar. Um link canônico para uma página que ainda não está no ar é pior que nenhum."]},
    {"h": "Links e imagens dentro do texto", "p": ["Uma cópia é mais que o texto. Os links entre meus artigos precisam continuar funcionando, então o script os transforma em endereços completos e escolhe uma capa para cada um. Um link relativo que funciona no meu site quebraria em outro.", "O script também lembra quais artigos já foram enviados, para que rodar duas vezes não crie duplicatas."]},
    {"h": "Acompanhando tudo", "p": ["Com muitos artigos, o difícil já não é publicar, e sim saber o estado de cada um: no site, enviado, importado, agendado. Guardo isso num pequeno arquivo de status que um script mostra como tabela.", "Também me impede de chutar. Antes de dizer quantos faltam, rodo o comando em vez de confiar na memória."]},
    {"h": "O que o link canônico não resolve", "p": ["Ele não faz a cópia ranquear nem promete que o original vá ranquear. Só declara qual endereço é a fonte. Quem lê a cópia na plataforma fica lá, a menos que o artigo dê um motivo para visitar.", "Então a linha final com o endereço é para as pessoas, e o link canônico é para as máquinas."]},
]
