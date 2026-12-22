# -*- coding: utf-8 -*-
"""Dalga 5 grup A: K41 Billing, K64 Swift etiketi, K84 Play Games, K107 yinelenen anahtar.
Kullanim: py -3 -X utf8 tools/blog_figs/wave5_a.py"""
from wave5_common import run


def L(tldr, alt, cap, title, sub, *steps):
    return dict(tldr=tldr, alt=alt, cap=cap, fig=(title, sub, list(steps)))


DATA = [
 dict(module="billing_stopwatch", pid="play-billing-stopwatch-crash", n=7, at=1,
  error="java.lang.IllegalStateException: This stopwatch is already running",
  code=(5, "./gradlew :app:dependencyInsight --dependency billing --configuration releaseRuntimeClasspath"),
  lang={
   "en": L("Crash from inside Play Billing 8.0.0 with automatic service reconnection turned on. Fix: move the billing dependency to 8.1.0 or later (I used 8.3.0). The command further down shows which version your build really resolves.",
           "Flow from service disconnect through automatic reconnection to the stopwatch exception and the version upgrade", "Where the crash comes from and what removes it.",
           "From disconnect to crash", "What my Crashlytics report and the public issue point to",
           ("info", "Trigger", "The billing service disconnects while automatic reconnection is on"), ("why", "Library", "Billing 8.0.0 timing code starts a stopwatch that is already running"), ("bad", "Crash", "IllegalStateException inside obfuscated Billing classes"), ("fix", "Fix", "Billing 8.1.0 or later, then watch the next releases")),
   "tr": L("Otomatik hizmet yeniden bağlanması açık Play Billing 8.0.0'ın içinden gelen çökme. Çözüm: faturalama bağımlılığını 8.1.0 ya da üstüne çıkar (ben 8.3.0 kullandım). Aşağıdaki komut derlemenin gerçekte hangi sürümü çözdüğünü gösterir.",
           "Bağlantı kopmasından otomatik yeniden bağlanmaya, kronometre istisnasına ve sürüm yükseltmeye giden akış", "Çökmenin kaynağı ve onu gideren adım.",
           "Kopmadan çökmeye", "Crashlytics raporumun ve herkese açık kaydın gösterdiği yol",
           ("info", "Tetikleyici", "Otomatik yeniden bağlanma açıkken faturalama hizmetinin bağlantısı kopar"), ("why", "Kitaplık", "Billing 8.0.0 zamanlama kodu zaten çalışan bir kronometreyi başlatır"), ("bad", "Çökme", "Karartılmış Billing sınıflarında IllegalStateException"), ("fix", "Çözüm", "Billing 8.1.0 ya da üstü, sonra yeni sürümleri izle")),
   "es": L("Fallo dentro de Play Billing 8.0.0 con la reconexión automática activada. Solución: subir la dependencia de facturación a la 8.1.0 o posterior (yo usé la 8.3.0). El comando de más abajo muestra qué versión resuelve realmente tu compilación.",
           "Flujo desde la desconexión del servicio hasta la reconexión automática, la excepción del cronómetro y la actualización", "De dónde viene el fallo y qué lo elimina.",
           "De la desconexión al fallo", "Lo que indican mi informe de Crashlytics y la incidencia pública",
           ("info", "Disparador", "El servicio de facturación se desconecta con la reconexión automática activa"), ("why", "Biblioteca", "El código de tiempo de Billing 8.0.0 inicia un cronómetro que ya está en marcha"), ("bad", "Fallo", "IllegalStateException dentro de clases ofuscadas de Billing"), ("fix", "Solución", "Billing 8.1.0 o posterior y vigilar las siguientes versiones")),
   "pt": L("Falha dentro do Play Billing 8.0.0 com a reconexão automática ligada. Correção: subir a dependência de cobrança para a 8.1.0 ou posterior (usei a 8.3.0). O comando mais abaixo mostra qual versão a sua compilação realmente resolve.",
           "Fluxo da desconexão do serviço à reconexão automática, à exceção do cronômetro e à atualização", "De onde vem a falha e o que a elimina.",
           "Da desconexão à falha", "O que indicam meu relatório do Crashlytics e o problema público",
           ("info", "Gatilho", "O serviço de cobrança desconecta com a reconexão automática ligada"), ("why", "Biblioteca", "O código de tempo do Billing 8.0.0 inicia um cronômetro que já está rodando"), ("bad", "Falha", "IllegalStateException dentro de classes ofuscadas do Billing"), ("fix", "Correção", "Billing 8.1.0 ou posterior e acompanhar as versões seguintes")),
  }),
 dict(module="kn_swift_argument_labels", pid="kotlin-native-swift-argument-labels", n=11, at=1,
  error="method 'showInterstitial(onDone:)' has different argument labels from those required\nby protocol 'IosNativeServices' ('showInterstitial(onDone_:)')",
  code=(7, 'grep -rn "fun showInterstitial" shared/src'),
  lang={
   "en": L("Two Kotlin types exported to Swift share a method name but not the signature, so Swift expects onDone_. Fix: give the platform method its own name, for example showInterstitialAd. The block below shows the shape of the Swift compiler message with our names.",
           "Two Kotlin interfaces with the same method name and different return types lead to a Swift label error, fixed by renaming", "Same name, different return type: the case that failed for us.",
           "Same name, different signature", "Both types are exported from Kotlin to Swift",
           ("info", "Shared", "Ads.showInterstitial(onDone) returns nothing"), ("why", "Native", "IosNativeServices.showInterstitial(onDone) returns Boolean"), ("bad", "Swift build", "Expects the label onDone_ and reports different argument labels"), ("fix", "Fix", "Rename the native method to showInterstitialAd")),
   "tr": L("Swift'e aktarılan iki Kotlin türü aynı metot adını taşıyor ama imzaları farklı; bu yüzden Swift onDone_ bekliyor. Çözüm: platform metoduna ayrı ad ver, örneğin showInterstitialAd. Aşağıdaki blok, Swift derleyici mesajının bizim adlarımızla biçimidir.",
           "Aynı metot adına ve farklı dönüş türüne sahip iki Kotlin arayüzü Swift etiket hatasına yol açar, yeniden adlandırmayla çözülür", "Aynı ad, farklı dönüş türü: bizde patlayan durum.",
           "Aynı ad, farklı imza", "İki tür de Kotlin'den Swift'e aktarılıyor",
           ("info", "Ortak", "Ads.showInterstitial(onDone) bir şey döndürmüyor"), ("why", "Yerel", "IosNativeServices.showInterstitial(onDone) Boolean döndürüyor"), ("bad", "Swift derlemesi", "onDone_ etiketini bekler, 'different argument labels' der"), ("fix", "Çözüm", "Yerel metodu showInterstitialAd olarak adlandır")),
   "es": L("Dos tipos de Kotlin exportados a Swift comparten nombre de método pero no firma, así que Swift espera onDone_. Solución: dar al método de la plataforma un nombre propio, por ejemplo showInterstitialAd. El bloque muestra la forma del mensaje del compilador de Swift con nuestros nombres.",
           "Dos interfaces de Kotlin con el mismo nombre de método y distinto tipo de retorno causan un error de etiquetas en Swift, resuelto al renombrar", "Mismo nombre, distinto retorno: el caso que nos falló.",
           "Mismo nombre, firma distinta", "Ambos tipos se exportan de Kotlin a Swift",
           ("info", "Compartido", "Ads.showInterstitial(onDone) no devuelve nada"), ("why", "Nativo", "IosNativeServices.showInterstitial(onDone) devuelve Boolean"), ("bad", "Compilación Swift", "Espera la etiqueta onDone_ y avisa de etiquetas distintas"), ("fix", "Solución", "Renombrar el método nativo a showInterstitialAd")),
   "pt": L("Dois tipos Kotlin exportados para Swift têm o mesmo nome de método mas assinaturas diferentes, então o Swift espera onDone_. Correção: dar ao método da plataforma um nome próprio, por exemplo showInterstitialAd. O bloco mostra o formato da mensagem do compilador Swift com os nossos nomes.",
           "Duas interfaces Kotlin com o mesmo nome de método e retorno diferente causam erro de rótulos no Swift, resolvido ao renomear", "Mesmo nome, retorno diferente: o caso que falhou.",
           "Mesmo nome, assinatura diferente", "Os dois tipos são exportados de Kotlin para Swift",
           ("info", "Compartilhado", "Ads.showInterstitial(onDone) não retorna nada"), ("why", "Nativo", "IosNativeServices.showInterstitial(onDone) retorna Boolean"), ("bad", "Compilação Swift", "Espera o rótulo onDone_ e acusa rótulos diferentes"), ("fix", "Correção", "Renomear o método nativo para showInterstitialAd")),
  }),
 dict(module="play_games_developer_error_fingerprint", pid="play-games-developer-error-fingerprint", n=10, at=2,
  error="APP NOT CORRECTLY CONFIGURED TO USE GOOGLE PLAY GAME SERVICES\nDEVELOPER_ERROR",
  code=(3, "adb logcat -d -v time | grep -i \"Cert SHA1\"\napksigner verify --print-certs base.apk"),
  lang={
   "en": L("The certificate that signed the build on the phone is not registered in Play Games. Read the real SHA-1 from logcat (Cert SHA1 fingerprint), also look under previous app signing keys, and add one Android OAuth client per key.",
           "Flow: read the certificate from logcat, compare it with both app signing entries, add a credential for each key", "Measure the certificate first, then add the credential.",
           "Which certificate signed this build?", "Three steps that solved it in two of my games",
           ("bad", "Symptom", "Sign-in fails; leaderboard and achievement buttons stay silent"), ("info", "1. Measure", "Read Cert SHA1 fingerprint from logcat on the phone"), ("why", "2. Compare", "Check the key in use and the previous app signing keys"), ("fix", "3. Register", "One Android OAuth client and one credential per key")),
   "tr": L("Telefondaki derlemeyi imzalayan sertifika Play Games'e kayıtlı değil. Gerçek SHA-1'i logcat'ten oku (Cert SHA1 fingerprint), önceki uygulama imzalama anahtarlarına da bak ve her anahtar için bir Android OAuth istemcisi ekle.",
           "Akış: sertifikayı logcat'ten oku, iki imza girdisiyle karşılaştır, her anahtar için kimlik bilgisi ekle", "Önce sertifikayı ölç, sonra kimlik bilgisini ekle.",
           "Bu derlemeyi hangi sertifika imzaladı?", "İki oyunumda sorunu çözen üç adım",
           ("bad", "Belirti", "Oturum açılmaz; skor tablosu ve başarım düğmeleri sessiz kalır"), ("info", "1. Ölç", "Telefonda logcat'ten Cert SHA1 fingerprint değerini oku"), ("why", "2. Karşılaştır", "Kullanımdaki anahtara ve önceki imzalama anahtarlarına bak"), ("fix", "3. Kaydet", "Her anahtar için bir Android OAuth istemcisi ve kimlik bilgisi")),
   "es": L("El certificado que firmó la versión instalada no está registrado en Play Games. Lee el SHA-1 real en logcat (Cert SHA1 fingerprint), mira también las claves de firma anteriores y añade un cliente OAuth de Android por cada clave.",
           "Flujo: leer el certificado en logcat, compararlo con las dos entradas de firma y añadir una credencial por clave", "Primero mide el certificado, luego añade la credencial.",
           "¿Qué certificado firmó esta versión?", "Tres pasos que lo resolvieron en dos de mis juegos",
           ("bad", "Síntoma", "Falla el inicio de sesión; los botones de clasificación y logros no responden"), ("info", "1. Medir", "Leer Cert SHA1 fingerprint en el logcat del teléfono"), ("why", "2. Comparar", "Mirar la clave en uso y las claves de firma anteriores"), ("fix", "3. Registrar", "Un cliente OAuth de Android y una credencial por clave")),
   "pt": L("O certificado que assinou a versão no celular não está registrado no Play Games. Leia o SHA-1 real no logcat (Cert SHA1 fingerprint), olhe também as chaves de assinatura anteriores e adicione um cliente OAuth Android para cada chave.",
           "Fluxo: ler o certificado no logcat, comparar com as duas entradas de assinatura e adicionar uma credencial por chave", "Primeiro meça o certificado, depois adicione a credencial.",
           "Qual certificado assinou esta versão?", "Três passos que resolveram em dois dos meus jogos",
           ("bad", "Sintoma", "O login falha; os botões de ranking e conquistas não respondem"), ("info", "1. Medir", "Ler Cert SHA1 fingerprint no logcat do celular"), ("why", "2. Comparar", "Olhar a chave em uso e as chaves de assinatura anteriores"), ("fix", "3. Registrar", "Um cliente OAuth Android e uma credencial por chave")),
  }),
 dict(module="dict_duplicate_key", pid="duplicate-dictionary-key-crash-turkish-phones", n=9, at=1,
  error="java.lang.IllegalStateException: Dict: yinelenen anahtar <key>",
  code=(3, '@Test\nfun dictBuildsWithoutDuplicates() {\n    assertTrue(Dict.map.isNotEmpty())\n    for ((k, v) in Dict.map) assertEquals("translation count: $k", 3, v.size)\n}'),
  lang={
   "en": L("A duplicate key in a translation map that is built lazily only fails on translated languages. Fix: remove the duplicate and add a unit test that touches the map on every run. The message below is from my own check; “yinelenen anahtar” is Turkish for duplicate key.",
           "English skips the translation map while other languages build it and hit the duplicate key; a unit test builds it every time", "Why the English phone never saw the crash.",
           "One language skips the faulty code", "The map is built on the first translated string",
           ("info", "English", "t() returns the key; the map is never built"), ("bad", "Turkish, Spanish, Portuguese", "First lookup builds the map, finds the duplicate and the app closes"), ("fix", "Fix", "A unit test reads Dict.map, so every run builds it")),
   "tr": L("Tembel kurulan çeviri tablosundaki yinelenen anahtar yalnız çevrilen dillerde patlar. Çözüm: yineleneni sil ve her koşuda tabloya dokunan bir birim testi ekle. Aşağıdaki mesaj benim kendi denetimimden gelir.",
           "İngilizce çeviri tablosunu atlarken diğer diller tabloyu kurup yinelenen anahtara takılır; birim testi her seferinde kurar", "İngilizce telefonun çökmeyi neden görmediği.",
           "Bir dil hatalı kodu atlıyor", "Tablo ilk çevrilen metinde kuruluyor",
           ("info", "İngilizce", "t() anahtarı döndürür; tablo hiç kurulmaz"), ("bad", "Türkçe, İspanyolca, Portekizce", "İlk arama tabloyu kurar, yineleneni bulur, uygulama kapanır"), ("fix", "Çözüm", "Birim testi Dict.map'i okur, tablo her koşuda kurulur")),
   "es": L("Una clave repetida en un mapa de traducciones creado de forma perezosa solo falla en los idiomas traducidos. Solución: quitar el duplicado y añadir una prueba unitaria que use el mapa en cada ejecución. El mensaje de abajo es de mi propia comprobación; “yinelenen anahtar” significa clave repetida en turco.",
           "El inglés omite el mapa de traducción y otros idiomas lo crean y encuentran la clave repetida; una prueba lo crea siempre", "Por qué el teléfono en inglés nunca vio el fallo.",
           "Un idioma omite el código defectuoso", "El mapa se crea con el primer texto traducido",
           ("info", "Inglés", "t() devuelve la clave; el mapa nunca se crea"), ("bad", "Turco, español, portugués", "La primera búsqueda crea el mapa, halla el duplicado y la app se cierra"), ("fix", "Solución", "Una prueba unitaria lee Dict.map y lo crea en cada ejecución")),
   "pt": L("Uma chave repetida num mapa de traduções criado de forma preguiçosa só falha nos idiomas traduzidos. Correção: remover a repetida e adicionar um teste unitário que use o mapa em toda execução. A mensagem abaixo vem da minha própria verificação; “yinelenen anahtar” significa chave repetida em turco.",
           "O inglês pula o mapa de tradução e outros idiomas o criam e encontram a chave repetida; um teste o cria sempre", "Por que o celular em inglês nunca viu a falha.",
           "Um idioma pula o código com defeito", "O mapa é criado no primeiro texto traduzido",
           ("info", "Inglês", "t() retorna a chave; o mapa nunca é criado"), ("bad", "Turco, espanhol, português", "A primeira busca cria o mapa, acha a repetida e o app fecha"), ("fix", "Correção", "Um teste unitário lê Dict.map e o cria em toda execução")),
  }),
]

if __name__ == "__main__":
    run(DATA)
