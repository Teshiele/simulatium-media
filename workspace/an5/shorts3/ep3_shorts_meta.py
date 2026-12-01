import json
M = json.load(open('/home/claude/an5/ep3/meta/ep3.json'))['loc']
LINKW = {'en': 'Full simulation', 'es': 'Simulación completa', 'pt': 'Simulação completa', 'hi': 'पूरा सिमुलेशन', 'fr': 'Simulation complète',
         'de': 'Ganze Simulation', 'id': 'Simulasi lengkap', 'ja': 'フル版', 'ar': 'المحاكاة الكاملة'}
LINK = {l: (f"{LINKW[l]} : « {M[l]['title']} » — Simulatium." if l == 'fr' else f"{LINKW[l]}: „{M[l]['title']}“ — Simulatium." if l == 'de' else f"{LINKW[l]}: «{M[l]['title']}» — Simulatium.") if l not in ('en', 'ja') else (f"Full simulation: '{M['en']['title']}' on Simulatium." if l == 'en' else f"フル版：「{M['ja']['title']}」はシミュラティウムで。") for l in LINKW}
TAGL = {'en': '#whatif #shorts', 'es': '#quépasaríasi #shorts', 'pt': '#ese #shorts', 'hi': '#क्याहोगाअगर #shorts', 'fr': '#etsi #shorts',
        'de': '#waswärewenn #shorts', 'id': '#bagaimanajika #shorts', 'ja': '#もしも #shorts', 'ar': '#ماذا_لو #shorts'}
S = {
 'asteroid': ({
  'en': ("The Asteroid Just Hit. You Have One Hour. #whatif", "You're standing in Hell Creek, 66 million years ago, when the sky flashes white. The rock thrown into space is coming back down, and the whole sky starts to glow. How long would you last?", '#dinosaurs #asteroid'),
  'es': ("El asteroide acaba de caer. Te queda una hora. #quépasaríasi", "Estás en Hell Creek, hace 66 millones de años, cuando el cielo se vuelve blanco. La roca lanzada al espacio vuelve a caer y todo el cielo empieza a brillar. ¿Cuánto durarías?", '#dinosaurios #asteroide'),
  'pt': ("O asteroide acabou de cair. Você tem uma hora. #ese", "Você está em Hell Creek, 66 milhões de anos atrás, quando o céu fica branco. A rocha lançada ao espaço está voltando, e o céu inteiro começa a brilhar. Quanto tempo você duraria?", '#dinossauros #asteroide'),
  'hi': ("एस्टेरॉयड अभी टकराया है। आपके पास एक घंटा है। #क्याहोगाअगर", "आप 6.6 करोड़ साल पहले हेल क्रीक में खड़े हैं, और आसमान सफ़ेद चमक उठता है। अंतरिक्ष में उछली चट्टानें वापस गिर रही हैं, और पूरा आसमान दहकने लगता है। आप कितनी देर टिकेंगे?", '#डायनासोर #एस्टेरॉयड'),
  'fr': ("L'astéroïde vient de frapper. Il te reste une heure. #etsi", "Tu es à Hell Creek, il y a 66 millions d'années, quand le ciel devient blanc. La roche projetée dans l'espace retombe, et tout le ciel se met à briller. Combien de temps tiendrais-tu ?", '#dinosaures #astéroïde'),
  'de': ("Der Asteroid ist eingeschlagen. Du hast eine Stunde. #waswärewenn", "Du stehst in Hell Creek, vor 66 Millionen Jahren, als der Himmel weiß aufblitzt. Ins All geschleudertes Gestein stürzt zurück, und der ganze Himmel beginnt zu glühen. Wie lange würdest du durchhalten?", '#dinosaurier #asteroid'),
  'id': ("Asteroid Baru Menghantam. Waktumu Satu Jam. #bagaimanajika", "Kamu berdiri di Hell Creek, 66 juta tahun lalu, saat langit berkilat putih. Batu yang terlempar ke luar angkasa jatuh kembali, dan seluruh langit mulai membara. Berapa lama kamu bertahan?", '#dinosaurus #asteroid'),
  'ja': ("小惑星が衝突した。残り時間は1時間。#もしも", "6600万年前のヘルクリーク。空が白く光る。宇宙へ飛ばされた岩が降り注ぎ、空全体が輝き始める。あなたはどれだけ生き延びられる？", '#恐竜 #小惑星'),
  'ar': ("الكويكب ارتطم للتو. أمامك ساعة واحدة. #ماذا_لو", "أنت في هيل كريك قبل 66 مليون سنة حين تومض السماء بالأبيض. الصخور التي قُذفت إلى الفضاء تعود هابطة، وتبدأ السماء كلها بالتوهج. كم ستصمد؟", '#ديناصورات #كويكب')},
  ['what if', 'asteroid', 'dinosaur extinction', 'chicxulub', 'hell creek', 'k-pg extinction', 'survival', 'prehistoric', 'simulation', 'simulatium', 'shorts']),
 'snowball': ({
  'en': ("It Isn't the Cold That Kills You Here #whatif", "Minus fifty. Snowball Earth, 700 million years ago, frozen from the poles to the equator. But the cold isn't your real problem.", '#snowballearth #survival'),
  'es': ("Aquí no te mata el frío #quépasaríasi", "Cincuenta bajo cero. La Tierra bola de nieve, hace 700 millones de años, congelada de los polos al ecuador. Pero el frío no es tu verdadero problema.", '#tierrabolanieve #supervivencia'),
  'pt': ("Aqui não é o frio que te mata #ese", "Cinquenta abaixo de zero. A Terra Bola de Neve, 700 milhões de anos atrás, congelada dos polos ao equador. Mas o frio não é o seu problema de verdade.", '#terrabolaneve #sobrevivência'),
  'hi': ("यहाँ ठंड आपकी जान नहीं लेती #क्याहोगाअगर", "माइनस पचास। स्नोबॉल अर्थ, 70 करोड़ साल पहले, ध्रुवों से भूमध्य रेखा तक जमी हुई। लेकिन असली ख़तरा ठंड नहीं है।", '#स्नोबॉलअर्थ #सर्वाइवल'),
  'fr': ("Ici, ce n'est pas le froid qui te tue #etsi", "Moins cinquante. La Terre boule de neige, il y a 700 millions d'années, gelée des pôles à l'équateur. Mais le froid n'est pas ton vrai problème.", '#terrebouledeneige #survie'),
  'de': ("Hier bringt dich nicht die Kälte um #waswärewenn", "Minus fünfzig. Die Schneeball-Erde vor 700 Millionen Jahren, gefroren von den Polen bis zum Äquator. Doch die Kälte ist nicht dein eigentliches Problem.", '#schneeballerde #überleben'),
  'id': ("Bukan Dingin yang Membunuhmu di Sini #bagaimanajika", "Minus lima puluh. Bumi Bola Salju, 700 juta tahun lalu, membeku dari kutub sampai khatulistiwa. Tapi dingin bukan masalahmu yang sebenarnya.", '#bumibolasalju #bertahanhidup'),
  'ja': ("ここであなたを殺すのは寒さじゃない #もしも", "マイナス50度。7億年前のスノーボールアース、極から赤道まで凍りついた地球。でも本当の問題は寒さじゃない。", '#スノーボールアース #サバイバル'),
  'ar': ("ليس البرد ما يقتلك هنا #ماذا_لو", "خمسون تحت الصفر. الأرض الكرة الثلجية قبل 700 مليون سنة، متجمدة من القطبين إلى خط الاستواء. لكن البرد ليس مشكلتك الحقيقية.", '#الأرض_الكرة_الثلجية #البقاء')},
  ['what if', 'snowball earth', 'cryogenian', 'ice age', 'oxygen', 'survival', 'prehistoric', 'earth history', 'simulation', 'simulatium', 'shorts']),
 'dunk': ({
  'en': ("Don't Go in the Water. 375 Million Years Ago. #whatif", "The first forests are growing on land, but the sea belongs to Dunkleosteus: as long as a car, armoured head, jaws like guillotines. How long would you last in the water?", '#dunkleosteus #prehistoric'),
  'es': ("No te metas en el agua. Hace 375 millones de años. #quépasaríasi", "Los primeros bosques crecen en tierra, pero el mar es de Dunkleosteus: largo como un coche, cabeza acorazada y mandíbulas como guillotinas. ¿Cuánto durarías en el agua?", '#dunkleosteus #prehistoria'),
  'pt': ("Não entre na água. 375 milhões de anos atrás. #ese", "As primeiras florestas crescem em terra, mas o mar pertence ao Dunkleosteus: do tamanho de um carro, cabeça blindada e mandíbulas como guilhotinas. Quanto tempo você duraria na água?", '#dunkleosteus #préhistória'),
  'hi': ("पानी में मत जाना। 37.5 करोड़ साल पहले। #क्याहोगाअगर", "ज़मीन पर पहले जंगल उग रहे हैं, लेकिन समंदर डंकलिओस्टियस का है: कार जितना लंबा, बख़्तरबंद सिर, गिलोटिन जैसे जबड़े। पानी में आप कितनी देर टिकेंगे?", '#डंकलिओस्टियस #प्रागैतिहासिक'),
  'fr': ("N'entre pas dans l'eau. Il y a 375 millions d'années. #etsi", "Les premières forêts poussent sur terre, mais la mer appartient à Dunkleosteus : long comme une voiture, tête cuirassée, mâchoires comme des guillotines. Combien de temps tiendrais-tu dans l'eau ?", '#dunkleosteus #préhistoire'),
  'de': ("Geh nicht ins Wasser. Vor 375 Millionen Jahren. #waswärewenn", "An Land wachsen die ersten Wälder, doch das Meer gehört Dunkleosteus: so lang wie ein Auto, gepanzerter Kopf, Kiefer wie Guillotinen. Wie lange würdest du im Wasser überleben?", '#dunkleosteus #urzeit'),
  'id': ("Jangan Masuk ke Air. 375 Juta Tahun Lalu. #bagaimanajika", "Hutan pertama tumbuh di darat, tapi laut milik Dunkleosteus: sepanjang mobil, kepala berlapis baja, rahang seperti guillotin. Berapa lama kamu bertahan di air?", '#dunkleosteus #prasejarah'),
  'ja': ("水に入るな。3億7500万年前。#もしも", "陸には最初の森が育っている。でも海の支配者はダンクルオステウス。車ほどの長さ、装甲の頭、ギロチンのような顎。水の中でどれだけ生き延びられる？", '#ダンクルオステウス #古生物'),
  'ar': ("لا تنزل إلى الماء. قبل 375 مليون سنة. #ماذا_لو", "أول الغابات تنمو على اليابسة، لكن البحر ملك دانكليوستيوس: بطول سيارة، برأس مدرّع وفكين كالمقصلة. كم ستصمد في الماء؟", '#دانكليوستيوس #ما_قبل_التاريخ')},
  ['what if', 'dunkleosteus', 'devonian', 'prehistoric fish', 'sea monster', 'survival', 'prehistoric', 'simulation', 'simulatium', 'shorts']),
 'titanoboa': ({
  'en': ("That's Not a Log. 59 Million Years Ago. #whatif", "The hottest rainforest on Earth grew the biggest snake that ever lived: Titanoboa, 13 metres long and over a tonne. And you're standing in its river.", '#titanoboa #prehistoric'),
  'es': ("Eso no es un tronco. Hace 59 millones de años. #quépasaríasi", "La selva más caliente de la Tierra creó la serpiente más grande que ha existido: Titanoboa, 13 metros y más de una tonelada. Y tú estás en su río.", '#titanoboa #prehistoria'),
  'pt': ("Isso não é um tronco. 59 milhões de anos atrás. #ese", "A floresta mais quente da Terra criou a maior cobra que já existiu: Titanoboa, 13 metros e mais de uma tonelada. E você está no rio dela.", '#titanoboa #préhistória'),
  'hi': ("वह लकड़ी का लट्ठा नहीं है। 5.9 करोड़ साल पहले। #क्याहोगाअगर", "धरती के सबसे गर्म वर्षावन ने अब तक का सबसे बड़ा साँप बनाया: टाइटनोबोआ, 13 मीटर लंबा और एक टन से ज़्यादा भारी। और आप उसकी नदी में खड़े हैं।", '#टाइटनोबोआ #प्रागैतिहासिक'),
  'fr': ("Ce n'est pas un tronc. Il y a 59 millions d'années. #etsi", "La forêt tropicale la plus chaude de la Terre a produit le plus grand serpent ayant jamais existé : Titanoboa, 13 mètres et plus d'une tonne. Et tu es dans sa rivière.", '#titanoboa #préhistoire'),
  'de': ("Das ist kein Baumstamm. Vor 59 Millionen Jahren. #waswärewenn", "Der heißeste Regenwald der Erde brachte die größte Schlange aller Zeiten hervor: Titanoboa, 13 Meter lang und über eine Tonne schwer. Und du stehst in ihrem Fluss.", '#titanoboa #urzeit'),
  'id': ("Itu Bukan Batang Kayu. 59 Juta Tahun Lalu. #bagaimanajika", "Hutan hujan terpanas di Bumi melahirkan ular terbesar yang pernah ada: Titanoboa, 13 meter dan lebih dari satu ton. Dan kamu berdiri di sungainya.", '#titanoboa #prasejarah'),
  'ja': ("それは丸太じゃない。5900万年前。#もしも", "地球で最も暑い熱帯雨林が、史上最大のヘビを生んだ。ティタノボア、全長13メートル、体重1トン以上。そしてあなたはその川に立っている。", '#ティタノボア #古生物'),
  'ar': ("هذا ليس جذع شجرة. قبل 59 مليون سنة. #ماذا_لو", "أحرّ غابة مطيرة على الأرض أنجبت أكبر ثعبان عاش على الإطلاق: تيتانوبوا، بطول 13 مترًا ووزن يتجاوز الطن. وأنت تقف في نهره.", '#تيتانوبوا #ما_قبل_التاريخ')},
  ['what if', 'titanoboa', 'giant snake', 'paleocene', 'biggest snake ever', 'rainforest', 'survival', 'prehistoric', 'simulation', 'simulatium', 'shorts']),
}
out = {}
for k, (d, tags) in S.items():
    out[k] = {'file': f'/home/claude/an5/shorts3/out/Simulatium_Short_{k}.mp4',
              'loc': {l: {'title': t, 'description': f"{ds}\n\n{LINK[l]}\n\n{TAGL[l]} {h}"} for l, (t, ds, h) in d.items()}, 'tags': tags}
    for l, (t, _, _) in d.items(): assert len(t) <= 100, (k, l, len(t))
json.dump(out, open('/home/claude/bbc/meta/ep3_shorts.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['loc']) for k, v in out.items()}); print(out['dunk']['loc']['es']['description'])
