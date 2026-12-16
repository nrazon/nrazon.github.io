# Yazi: site bolumunu gizli gelistirip yayina almak. Kaynak: tools/gen_devtools.py HIDDEN, i18n_split.py write_sitemap/SKIP_DIRS, inject_cf_beacon.SKIP_ROOT, seo_fix.SKIP,
# .github/workflows/indexnow.yml, Referans/site_notlari.md bolum 12 (13.12.2026).
POST = {"tags": ["devlog", "tools"],
    "id": "hidden-site-section-launch-checklist", "app": None, "date": "2026-12-17",
    "en": {
        "slug": "build-a-site-section-hidden-then-launch-it-the-checklist",
        "title": "Building a Site Section in Secret: One Flag Is Not Enough",
        "desc": "How I built a new part of my static site hidden from search engines, what the single flag really did and what still had to be changed by hand.",
        "intro": "I wanted to add a set of developer tools to my site and work on it for a while on the live server, without visitors or search engines finding half finished pages. The plan was one flag. The flag helped, but launch day still needed a list.",
        "sections": [
            {"h": "What the flag does", "p": ["The page generator has a variable, HIDDEN. When it is true, every page of the section gets a noindex, nofollow robots tag and a visible note saying it is a preview. Changing it and rebuilding turns both off.", "That part is reliable because the generator writes all the pages. There is no page to forget."]},
            {"h": "What lives outside the section", "p": ["Being hidden is not only about the pages themselves. Other parts of the site can point at them."], "ul": ["The menu on every page.", "A card on the home page.", "The sitemap, with its language alternates.", "The llms.txt file that describes the site.", "The automatic notification to search engines after a push.", "The privacy page, if the new section handles data differently."], "p2": ["None of these read my flag. While hidden, they simply did not mention the section, and the notification workflow skipped the folder. On launch day I added or removed each one. Turning the flag back on today would not undo those."]},
            {"h": "Noindex is not secrecy", "p": ["A hidden page is still public to anyone who has the address. The tag asks search engines not to list it, nothing more. That was fine for unfinished tools. It would not be fine for anything confidential, which belongs behind a login or not online at all."]},
            {"h": "Exclusions that must stay forever", "p": ["Some rules were not about hiding. These pages promise that nothing leaves your device, so the build scripts that add analytics and rewrite pages skip the folder permanently. I wrote down which exclusions are temporary and which are permanent, because they look identical in the code."]},
            {"h": "A small neighbour: ads.txt", "p": ["On the same day I added an ads.txt file at the root of the site for advertising account verification. It has one line, the same as my app-ads.txt. If I ever put ads on the tool pages, the privacy promise there has to be rewritten first."]},
            {"h": "The checklist I keep now", "ul": ["Build with the flag on and open a page: is the robots tag there?", "Search the built site for links to the section: there should be none.", "On launch: flag off, menu, home card, sitemap, llms.txt, privacy text, search notification.", "After launch: open the live pages and check the tag is gone."], "p2": ["You can see the result at https://nesimapps.com/devtools/ ."]},
        ],
        "faq": [
            ["Does noindex hide a page?", "It keeps it out of search results. Anyone with the address can still open it."],
            ["Should hidden pages be in the sitemap?", "No. A sitemap asks search engines to visit the addresses in it."],
            ["Is a feature flag enough for a static site?", "Only for what the flag's generator writes. Menus, sitemaps and other files need their own handling."],
            ["How do I check that a launch worked?", "Open the live pages, look for the robots tag, follow the menu link and read the sitemap."],
        ],
    },
    "tr": {
        "slug": "site-bolumunu-gizli-gelistirip-yayina-almak-kontrol-listesi",
        "title": "Site Bölümünü Gizli Geliştirmek: Tek Bayrak Yetmiyor",
        "desc": "Statik sitemin yeni bölümünü arama motorlarından gizli geliştirdim. Tek bayrağın gerçekte ne yaptığı ve elle değiştirilmesi gerekenler.",
        "intro": "Siteme bir dizi geliştirici aracı eklemek ve bir süre canlı sunucuda üzerinde çalışmak istiyordum; ziyaretçiler ve arama motorları yarım sayfaları görmesin. Plan tek bir bayraktı. Bayrak işe yaradı ama yayın günü yine bir liste gerekti.",
        "sections": [
            {"h": "Bayrak ne yapıyor", "p": ["Sayfa üreticisinde HIDDEN adlı bir değişken var. Doğru olduğunda bölümün her sayfasına noindex, nofollow robot etiketi ve önizleme olduğunu söyleyen görünür bir not ekleniyor. Değiştirip yeniden derlemek ikisini de kapatıyor.", "Bu kısım güvenilir, çünkü bütün sayfaları üretici yazıyor. Unutulacak sayfa yok."]},
            {"h": "Bölümün dışında kalanlar", "p": ["Gizli olmak yalnız sayfaların kendisiyle ilgili değil. Sitenin başka yerleri onlara işaret edebiliyor."], "ul": ["Her sayfadaki menü.", "Ana sayfadaki kart.", "Dil alternatifleriyle birlikte site haritası.", "Siteyi anlatan llms.txt dosyası.", "Gönderimden sonra arama motorlarına yapılan otomatik bildirim.", "Yeni bölüm veriyle farklı davranıyorsa gizlilik sayfası."], "p2": ["Bunların hiçbiri bayrağımı okumuyor. Gizli dönemde bölümden hiç söz etmiyorlardı, bildirim akışı da klasörü atlıyordu. Yayın günü her birini tek tek ekledim ya da kaldırdım. Bugün bayrağı geri açmak bunları geri almaz."]},
            {"h": "Noindex gizlilik demek değil", "p": ["Gizli sayfa, adresini bilen herkese açıktır. Etiket yalnız arama motorlarından onu listelememesini ister. Bitmemiş araçlar için bu yeterliydi. Gizli kalması gereken bir şey için yeterli olmazdı; o ya giriş arkasında durmalı ya da hiç yayına konmamalı."]},
            {"h": "Sonsuza kadar kalması gereken dışlamalar", "p": ["Bazı kurallar gizlemekle ilgili değildi. Bu sayfalar cihazınızdan hiçbir şeyin çıkmayacağına söz veriyor; o yüzden ölçüm kodu ekleyen ve sayfaları yeniden yazan betikler klasörü kalıcı olarak atlıyor. Hangi dışlamanın geçici, hangisinin kalıcı olduğunu yazdım, çünkü kodda birbirinin aynısı görünüyorlar."]},
            {"h": "Küçük bir komşu: ads.txt", "p": ["Aynı gün reklam hesabı doğrulaması için sitenin köküne bir ads.txt dosyası koydum. Tek satırı var, app-ads.txt ile aynı. Araç sayfalarına bir gün reklam koyarsam oradaki gizlilik sözünün önce yeniden yazılması gerekiyor."]},
            {"h": "Artık tuttuğum kontrol listesi", "ul": ["Bayrak açıkken derle ve bir sayfa aç: robot etiketi orada mı?", "Derlenen sitede bölüme giden bağlantı ara: hiç olmamalı.", "Yayında: bayrağı kapat, menü, ana sayfa kartı, site haritası, llms.txt, gizlilik metni, arama bildirimi.", "Yayından sonra: canlı sayfaları aç ve etiketin kalktığını doğrula."], "p2": ["Sonucu https://nesimapps.com/devtools/tr/ adresinde görebilirsiniz."]},
        ],
        "faq": [
            ["Noindex sayfayı gizler mi?", "Arama sonuçlarından uzak tutar. Adresi olan yine açabilir."],
            ["Gizli sayfalar site haritasında olmalı mı?", "Hayır. Site haritası arama motorlarından içindeki adresleri gezmesini ister."],
            ["Statik sitede özellik bayrağı yeterli mi?", "Yalnız bayrağı okuyan üreticinin yazdığı şeyler için. Menüler, site haritası ve diğer dosyalar ayrıca ele alınmalı."],
            ["Yayının tuttuğunu nasıl kontrol ederim?", "Canlı sayfaları açın, robot etiketine bakın, menü bağlantısını izleyin ve site haritasını okuyun."],
        ],
    },
    "es": {
        "slug": "desarrollar-una-seccion-oculta-y-publicarla-la-lista",
        "title": "Una sección del sitio en secreto: una sola marca no basta",
        "desc": "Creé una parte nueva de mi sitio estático oculta a los buscadores. Qué hacía de verdad la única marca y qué hubo que cambiar a mano.",
        "intro": "Quería añadir a mi sitio unas herramientas para programadores y trabajar en ellas un tiempo en el servidor real, sin que visitantes ni buscadores encontraran páginas a medias. El plan era una sola marca. Ayudó, pero el día del lanzamiento hizo falta una lista.",
        "sections": [
            {"h": "Qué hace la marca", "p": ["El generador de páginas tiene una variable, HIDDEN. Cuando es verdadera, cada página de la sección recibe la etiqueta de robots noindex, nofollow y un aviso visible de vista previa. Cambiarla y reconstruir apaga ambas cosas.", "Esa parte es fiable porque el generador escribe todas las páginas. No hay ninguna que olvidar."]},
            {"h": "Lo que vive fuera de la sección", "p": ["Estar oculto no depende solo de las páginas. Otras partes del sitio pueden señalarlas."], "ul": ["El menú de cada página.", "Una tarjeta en la portada.", "El mapa del sitio con sus idiomas alternativos.", "El archivo llms.txt que describe el sitio.", "El aviso automático a los buscadores tras publicar cambios.", "La página de privacidad, si la sección trata los datos de otra forma."], "p2": ["Ninguno lee mi marca. Mientras estaba oculto simplemente no mencionaban la sección y el flujo de aviso saltaba la carpeta. El día del lanzamiento cambié cada uno. Volver a activar la marca hoy no desharía eso."]},
            {"h": "Noindex no es secreto", "p": ["Una página oculta sigue siendo pública para quien tenga la dirección. La etiqueta solo pide a los buscadores que no la listen. Para herramientas sin terminar bastaba. Para algo confidencial no: eso va detrás de un acceso o no se publica."]},
            {"h": "Exclusiones que deben quedarse", "p": ["Algunas reglas no tenían que ver con ocultar. Estas páginas prometen que nada sale de tu dispositivo, así que los scripts que añaden analítica y reescriben páginas saltan la carpeta para siempre. Anoté qué exclusiones son temporales y cuáles permanentes, porque en el código se ven iguales."]},
            {"h": "Un vecino pequeño: ads.txt", "p": ["El mismo día añadí en la raíz un archivo ads.txt para verificar la cuenta de publicidad. Tiene una línea, la misma que mi app-ads.txt. Si algún día pongo anuncios en las herramientas, primero habrá que reescribir la promesa de privacidad."]},
            {"h": "La lista que guardo ahora", "ul": ["Construye con la marca activada y abre una página: ¿está la etiqueta?", "Busca en el sitio generado enlaces a la sección: no debe haber ninguno.", "Al lanzar: marca apagada, menú, tarjeta, mapa del sitio, llms.txt, privacidad y aviso a buscadores.", "Después: abre las páginas reales y comprueba que la etiqueta ya no está."], "p2": ["El resultado está en https://nesimapps.com/devtools/es/ ."]},
        ],
        "faq": [
            ["¿Noindex oculta una página?", "La mantiene fuera de los resultados. Quien tenga la dirección puede abrirla."],
            ["¿Las páginas ocultas van en el mapa del sitio?", "No. Un mapa del sitio pide a los buscadores que visiten sus direcciones."],
            ["¿Basta una marca de función en un sitio estático?", "Solo para lo que escribe el generador que la lee. Menús, mapa y otros archivos necesitan su propio cambio."],
            ["¿Cómo compruebo el lanzamiento?", "Abre las páginas reales, mira la etiqueta de robots, sigue el enlace del menú y lee el mapa del sitio."],
        ],
    },
    "pt": {
        "slug": "construir-uma-secao-oculta-e-depois-lancar-a-lista",
        "title": "Uma seção do site em segredo: uma única chave não basta",
        "desc": "Criei uma parte nova do meu site estático escondida dos buscadores. O que a única chave fazia de verdade e o que precisou mudar à mão.",
        "intro": "Eu queria adicionar ao meu site um conjunto de ferramentas para desenvolvedores e trabalhar nelas por um tempo no servidor real, sem visitantes ou buscadores acharem páginas pela metade. O plano era uma única chave. Ela ajudou, mas o dia do lançamento ainda pediu uma lista.",
        "sections": [
            {"h": "O que a chave faz", "p": ["O gerador de páginas tem uma variável, HIDDEN. Quando é verdadeira, toda página da seção recebe a marcação de robôs noindex, nofollow e um aviso visível de prévia. Mudar e reconstruir desliga as duas coisas.", "Essa parte é confiável porque o gerador escreve todas as páginas. Não há página para esquecer."]},
            {"h": "O que fica fora da seção", "p": ["Ficar oculto não depende só das páginas. Outras partes do site podem apontar para elas."], "ul": ["O menu de cada página.", "Um cartão na página inicial.", "O mapa do site, com os idiomas alternativos.", "O arquivo llms.txt que descreve o site.", "O aviso automático aos buscadores depois de publicar.", "A página de privacidade, se a seção trata dados de outro jeito."], "p2": ["Nenhum deles lê a minha chave. Enquanto oculto, simplesmente não citavam a seção, e o fluxo de aviso pulava a pasta. No lançamento mudei um por um. Religar a chave hoje não desfaria isso."]},
            {"h": "Noindex não é segredo", "p": ["Uma página oculta continua pública para quem tem o endereço. A marcação só pede aos buscadores que não a listem. Para ferramentas inacabadas bastava. Para algo confidencial, não: isso vai atrás de um login ou não vai ao ar."]},
            {"h": "Exclusões que ficam para sempre", "p": ["Algumas regras não eram sobre esconder. Essas páginas prometem que nada sai do seu aparelho, então os scripts que inserem medição e reescrevem páginas pulam a pasta permanentemente. Anotei quais exclusões são temporárias e quais são permanentes, porque no código parecem iguais."]},
            {"h": "Um vizinho pequeno: ads.txt", "p": ["No mesmo dia coloquei na raiz um arquivo ads.txt para verificar a conta de publicidade. Ele tem uma linha, a mesma do meu app-ads.txt. Se um dia eu puser anúncios nas ferramentas, a promessa de privacidade precisa ser reescrita antes."]},
            {"h": "A lista que guardo agora", "ul": ["Construa com a chave ligada e abra uma página: a marcação está lá?", "Procure no site gerado links para a seção: não deve haver nenhum.", "No lançamento: chave desligada, menu, cartão, mapa do site, llms.txt, privacidade e aviso aos buscadores.", "Depois: abra as páginas no ar e confira que a marcação sumiu."], "p2": ["O resultado está em https://nesimapps.com/devtools/pt/ ."]},
        ],
        "faq": [
            ["Noindex esconde a página?", "Mantém fora dos resultados de busca. Quem tem o endereço abre."],
            ["Páginas ocultas entram no mapa do site?", "Não. O mapa pede aos buscadores que visitem os endereços dele."],
            ["Uma chave de recurso basta num site estático?", "Só para o que o gerador que a lê escreve. Menus, mapa e outros arquivos precisam de cuidado próprio."],
            ["Como confiro se o lançamento deu certo?", "Abra as páginas no ar, veja a marcação de robôs, siga o link do menu e leia o mapa do site."],
        ],
    },
}

# ek bolumler (uzunluk kurali: dil basina yaklasik 1000+ kelime), son bolumden once
POST["en"]["sections"][-1:-1] = [
    {"h": "Why build on the live server", "p": ["A local server is enough for layout, but some things only show on the real site: the address structure, the language switch, how the pages behave behind the real host and on a real phone. Working in place also meant there was no separate branch drifting away from the rest of the site.", "The cost is that a mistake is public in the small sense that anyone with the address can see it. For a set of developer tools that was acceptable."]},
    {"h": "Where the folder names got in the way", "p": ["My first plan was to use /tools/ for the section. That name was already taken: the generator scripts live in a folder called tools at the root of the site. And the short language folders are deleted and rewritten on every build.", "So the section got its own name and its own language folders inside it. Looking at what the build deletes before choosing a path saved me from losing pages on the first rebuild."]},
    {"h": "One command for the whole site", "p": ["The section has its own generator, but it is called from the same build command as everything else. That matters for a hidden section: if it needed a separate step, I would eventually forget it and publish a menu pointing at stale pages.", "Hand written files, such as the scripts and the style sheet, stay outside the generator. It only writes the HTML pages, so a rebuild never overwrites work done by hand."]},
]
POST["tr"]["sections"][-1:-1] = [
    {"h": "Neden canlı sunucuda geliştirdim", "p": ["Yerleşim için yerel sunucu yeterli, ama bazı şeyler yalnız gerçek sitede görülüyor: adres yapısı, dil geçişi, sayfaların gerçek barındırmada ve gerçek telefonda davranışı. Yerinde çalışmak, sitenin geri kalanından uzaklaşan ayrı bir dal olmaması anlamına da geliyordu.", "Bedeli, bir hatanın adresi bilen herkese görünebilmesi. Bir dizi geliştirici aracı için bu kabul edilebilirdi."]},
    {"h": "Klasör adları nerede ayağıma dolandı", "p": ["İlk planım bölüm için /tools/ kullanmaktı. O ad doluydu: üretici betikler sitenin kökünde tools adlı klasörde duruyor. Kısa dil klasörleri de her derlemede silinip yeniden yazılıyor.", "Bu yüzden bölüm kendi adını ve içinde kendi dil klasörlerini aldı. Yol seçmeden önce derlemenin neyi sildiğine bakmak, ilk yeniden derlemede sayfa kaybetmekten kurtardı."]},
    {"h": "Bütün site tek komutla", "p": ["Bölümün kendi üreticisi var ama geri kalan her şeyle aynı derleme komutundan çağrılıyor. Gizli bir bölüm için bu önemli: ayrı bir adım isteseydi bir gün unutur, eski sayfaları gösteren bir menü yayınlardım.", "Betikler ve stil dosyası gibi elle yazılanlar üreticinin dışında. O yalnız HTML sayfalarını yazıyor, böylece yeniden derleme elle yapılan işin üzerine yazmıyor."]},
]
POST["es"]["sections"][-1:-1] = [
    {"h": "Por qué trabajar en el servidor real", "p": ["Para la maquetación basta un servidor local, pero algunas cosas solo se ven en el sitio real: la estructura de direcciones, el cambio de idioma y el comportamiento en el alojamiento y en un móvil de verdad. Trabajar en el sitio también evitaba una rama aparte que se alejara del resto.", "El precio es que un error puede verlo cualquiera que tenga la dirección. Para unas herramientas de programación era aceptable."]},
    {"h": "Dónde estorbaron los nombres de carpeta", "p": ["Mi primer plan era usar /tools/ para la sección. El nombre estaba ocupado: los scripts generadores viven en una carpeta tools en la raíz del sitio. Y las carpetas cortas de idioma se borran y reescriben en cada compilación.", "Así que la sección tuvo nombre propio y sus carpetas de idioma dentro. Mirar qué borra la compilación antes de elegir la ruta me evitó perder páginas en la primera reconstrucción."]},
    {"h": "Un solo comando para todo el sitio", "p": ["La sección tiene su generador, pero se llama desde el mismo comando que lo demás. Para una sección oculta importa: si pidiera un paso aparte, un día lo olvidaría y publicaría un menú apuntando a páginas viejas.", "Los archivos escritos a mano, como los scripts y la hoja de estilo, quedan fuera del generador. Este solo escribe las páginas HTML, así que reconstruir no pisa el trabajo manual."]},
]
POST["pt"]["sections"][-1:-1] = [
    {"h": "Por que trabalhar no servidor real", "p": ["Para layout basta um servidor local, mas algumas coisas só aparecem no site de verdade: a estrutura de endereços, a troca de idioma e o comportamento na hospedagem real e num celular. Trabalhar no lugar também evitava um ramo separado que se afastasse do resto.", "O preço é que um erro fica visível a quem tiver o endereço. Para ferramentas de desenvolvimento isso era aceitável."]},
    {"h": "Onde os nomes de pasta atrapalharam", "p": ["Meu primeiro plano era usar /tools/ para a seção. O nome já estava ocupado: os scripts geradores ficam numa pasta tools na raiz do site. E as pastas curtas de idioma são apagadas e reescritas a cada build.", "Então a seção ganhou nome próprio e pastas de idioma dentro dela. Olhar o que o build apaga antes de escolher o caminho me poupou de perder páginas na primeira reconstrução."]},
    {"h": "Um comando para o site inteiro", "p": ["A seção tem seu gerador, mas ele é chamado pelo mesmo comando de build de todo o resto. Numa seção oculta isso pesa: se exigisse um passo à parte, um dia eu esqueceria e publicaria um menu apontando para páginas velhas.", "Os arquivos escritos à mão, como scripts e folha de estilo, ficam fora do gerador. Ele só escreve as páginas HTML, então reconstruir não atropela o trabalho manual."]},
]
