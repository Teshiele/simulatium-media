"""Ep 3 YouTube metadata in 9 languages -> meta/ep3.json (title, description with chapters and sources, tags)."""
import json, os
CH = ['00:00', '00:57', '01:52', '02:38', '04:10', '05:25', '07:00', '08:09', '09:40', '10:52', '11:52', '13:26', '14:23', '15:14', '17:41', '18:43', '19:56', '20:46', '21:44']
SOURCES = ('Wilde et al. (2001) Nature · Zahnle et al. (2007) Space Science Reviews · Catling & Zahnle (2020) Science Advances · '
           'OSHA Safety Bulletin (2004) · Hoffman et al. (2017) Science Advances · Stockey et al. (2024) Nature Geoscience · '
           'Edwards et al. (1992) Nature · Engelman (2023) Diversity · Glasspool & Scott (2010) Nature Geoscience · '
           'Kammerer et al. (2023) Current Biology · Sun et al. (2012) Science · Feng et al. (2025) PNAS · Schulte et al. (2010) Science · '
           'Melosh et al. (1990) Nature · Head et al. (2009) Nature · Johanson & White (1979) Science · Shubin, Daeschler & Jenkins (2006) Nature')
LANGS = 'English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語, العربية'
L = {
 'en': dict(
  title='How Long Would You Survive in Every Era of Earth?',
  intro="Simulatium runs real-science simulations, and you're the one inside them.\n\nTonight you land in every era of Earth's history with nothing: no suit, no tools, just you. From the molten Hadean to the day the asteroid hit, the clock on your wrist counts how long you'd last. Nine seconds? Two minutes? Weeks? A whole lifetime?\n\nYou'll breathe air with no oxygen, freeze on Snowball Earth, swim with the first predators, walk the first forests, dodge Dunkleosteus, Inostrancevia and T. rex, watch the sky catch fire, meet Dinkinesh (Lucy), and find out which era finally takes the top spot on the board, and why.",
  chap=['Cold open: 4.4 billion years ago', 'Welcome to Simulatium', 'Hadean', 'Archean: the orange sky', 'Snowball Earth', 'Cambrian Explosion', 'Silurian: the first plants', 'Devonian: the walking fish', 'Carboniferous: too much oxygen', 'Permian', 'The Great Dying', 'Jurassic', 'Cretaceous', 'The asteroid', 'Palaeocene: Titanoboa', 'Dinkinesh (Lucy)', 'Ice Age', 'Today', 'Next time'],
  src='Sources (also shown on screen):', cta="Which era did you guess at the start? Were you right? Tell us in the comments.",
  lang='Watch in your language: tap ⚙ → Audio track. Available in', tags='#WhatIf #Simulatium #EveryEra #Survival'),
 'es': dict(
  title='¿Cuánto sobrevivirías en cada era de la Tierra?',
  intro="Simulatium ejecuta simulaciones con ciencia real, y tú estás dentro de ellas.\n\nEsta noche aterrizas en cada era de la historia de la Tierra sin nada: sin traje, sin herramientas, solo tú. Desde el Hádico fundido hasta el día del asteroide, el reloj de tu muñeca cuenta cuánto durarías. ¿Nueve segundos? ¿Dos minutos? ¿Semanas? ¿Toda una vida?\n\nRespirarás aire sin oxígeno, te congelarás en la Tierra bola de nieve, nadarás con los primeros depredadores, caminarás por los primeros bosques, esquivarás a Dunkleosteus, Inostrancevia y T. rex, verás arder el cielo, conocerás a Dinkinesh (Lucy) y descubrirás qué era ocupa por fin el primer puesto, y por qué.",
  chap=['Apertura: hace 4.400 millones de años', 'Bienvenido a Simulatium', 'Hádico', 'Arcaico: el cielo naranja', 'Tierra bola de nieve', 'Explosión cámbrica', 'Silúrico: las primeras plantas', 'Devónico: el pez que camina', 'Carbonífero: demasiado oxígeno', 'Pérmico', 'La Gran Mortandad', 'Jurásico', 'Cretácico', 'El asteroide', 'Paleoceno: Titanoboa', 'Dinkinesh (Lucy)', 'Edad de Hielo', 'Hoy', 'La próxima vez'],
  src='Fuentes (también en pantalla):', cta='¿Qué era elegiste al principio? ¿Acertaste? Cuéntanoslo en los comentarios.',
  lang='Míralo en tu idioma: toca ⚙ → Pista de audio. Disponible en', tags='#QuéPasaríaSi #Simulatium #Supervivencia #Prehistoria'),
 'pt': dict(
  title='Quanto Tempo Você Sobreviveria em Cada Era da Terra?',
  intro="O Simulatium roda simulações com ciência real, e você está dentro delas.\n\nHoje você pousa em cada era da história da Terra sem nada: sem roupa especial, sem ferramentas, só você. Do Hadeano derretido ao dia do asteroide, o relógio no seu pulso conta quanto tempo você duraria. Nove segundos? Dois minutos? Semanas? A vida inteira?\n\nVocê vai respirar ar sem oxigênio, congelar na Terra Bola de Neve, nadar com os primeiros predadores, andar nas primeiras florestas, fugir do Dunkleosteus, do Inostrancevia e do T. rex, ver o céu pegar fogo, conhecer Dinkinesh (Lucy) e descobrir qual era finalmente fica com o primeiro lugar, e por quê.",
  chap=['Abertura: 4,4 bilhões de anos atrás', 'Bem-vindo ao Simulatium', 'Hadeano', 'Arqueano: o céu laranja', 'Terra Bola de Neve', 'Explosão Cambriana', 'Siluriano: as primeiras plantas', 'Devoniano: o peixe que anda', 'Carbonífero: oxigênio demais', 'Permiano', 'A Grande Mortandade', 'Jurássico', 'Cretáceo', 'O asteroide', 'Paleoceno: Titanoboa', 'Dinkinesh (Lucy)', 'Era do Gelo', 'Hoje', 'Da próxima vez'],
  src='Fontes (também na tela):', cta='Qual era você escolheu no começo? Acertou? Conta nos comentários.',
  lang='Assista no seu idioma: toque em ⚙ → Faixa de áudio. Disponível em', tags='#EseFosse #Simulatium #Sobrevivência #PréHistória'),
 'hi': dict(
  title='धरती के हर दौर में तुम कितनी देर ज़िंदा रहते?',
  intro="सिम्युलेटियम असली विज्ञान पर आधारित सिमुलेशन चलाता है, और उनके अंदर तुम हो।\n\nआज रात तुम धरती के इतिहास के हर दौर में खाली हाथ उतरते हो: न सूट, न औज़ार, बस तुम। पिघली हुई हेडियन धरती से लेकर एस्टेरॉयड वाले दिन तक, तुम्हारी कलाई की घड़ी गिनती है कि तुम कितनी देर टिकते। नौ सेकंड? दो मिनट? हफ़्ते? पूरी ज़िंदगी?\n\nतुम बिना ऑक्सीजन वाली हवा में साँस लोगे, स्नोबॉल अर्थ पर जमोगे, पहले शिकारियों के साथ तैरोगे, पहले जंगलों में चलोगे, डंकलिओस्टियस, इनोस्ट्रान्सेविया और टी. रेक्स से बचोगे, आसमान को जलते देखोगे, दिंकिनेश (लूसी) से मिलोगे, और जानोगे कि आख़िर कौन सा दौर बोर्ड पर सबसे ऊपर पहुँचता है, और क्यों।",
  chap=['शुरुआत: 4.4 अरब साल पहले', 'सिम्युलेटियम में स्वागत', 'हेडियन', 'आर्कियन: नारंगी आसमान', 'स्नोबॉल अर्थ', 'कैम्ब्रियन विस्फोट', 'सिल्यूरियन: पहले पौधे', 'डेवोनियन: चलने वाली मछली', 'कार्बोनिफ़ेरस: ज़्यादा ऑक्सीजन', 'पर्मियन', 'महाविनाश', 'जुरासिक', 'क्रिटेशियस', 'एस्टेरॉयड', 'पैलियोसीन: टाइटनोबोआ', 'दिंकिनेश (लूसी)', 'हिमयुग', 'आज', 'अगली बार'],
  src='स्रोत (स्क्रीन पर भी):', cta='शुरू में तुमने कौन सा दौर चुना था? सही निकले? कमेंट में बताओ।',
  lang='अपनी भाषा में देखें: ⚙ → ऑडियो ट्रैक दबाएँ। उपलब्ध भाषाएँ:', tags='#WhatIf #Simulatium #सर्वाइवल #धरती'),
 'fr': dict(
  title='Combien de Temps Survivrais-tu à Chaque Ère de la Terre ?',
  intro="Simulatium lance des simulations fondées sur la vraie science, et c'est toi qui es dedans.\n\nCe soir, tu atterris dans chaque ère de l'histoire de la Terre sans rien : pas de combinaison, pas d'outils, juste toi. De l'Hadéen en fusion au jour de l'astéroïde, la montre à ton poignet compte combien de temps tu tiendrais. Neuf secondes ? Deux minutes ? Des semaines ? Une vie entière ?\n\nTu vas respirer un air sans oxygène, geler sur la Terre boule de neige, nager avec les premiers prédateurs, marcher dans les premières forêts, éviter Dunkleosteus, Inostrancevia et T. rex, voir le ciel s'embraser, rencontrer Dinkinesh (Lucy) et découvrir quelle ère décroche enfin la première place, et pourquoi.",
  chap=["Ouverture : il y a 4,4 milliards d'années", 'Bienvenue dans Simulatium', 'Hadéen', 'Archéen : le ciel orange', 'Terre boule de neige', 'Explosion cambrienne', 'Silurien : les premières plantes', 'Dévonien : le poisson qui marche', "Carbonifère : trop d'oxygène", 'Permien', 'La Grande Extinction', 'Jurassique', 'Crétacé', "L'astéroïde", 'Paléocène : Titanoboa', 'Dinkinesh (Lucy)', 'Ère glaciaire', "Aujourd'hui", 'La prochaine fois'],
  src="Sources (aussi à l'écran) :", cta="Quelle ère avais-tu choisie au début ? Tu avais raison ? Dis-le en commentaire.",
  lang='Regarde dans ta langue : appuie sur ⚙ → Piste audio. Disponible en', tags='#EtSi #Simulatium #Survie #Préhistoire'),
 'de': dict(
  title='Wie Lange Würdest Du in Jedem Zeitalter der Erde Überleben?',
  intro="Simulatium führt Simulationen mit echter Wissenschaft durch, und du steckst mittendrin.\n\nHeute landest du in jedem Zeitalter der Erdgeschichte mit nichts: kein Anzug, kein Werkzeug, nur du. Vom glühenden Hadaikum bis zum Tag des Asteroiden zählt die Uhr an deinem Handgelenk, wie lange du durchhalten würdest. Neun Sekunden? Zwei Minuten? Wochen? Ein ganzes Leben?\n\nDu atmest Luft ohne Sauerstoff, erfrierst auf der Schneeball-Erde, schwimmst mit den ersten Räubern, gehst durch die ersten Wälder, weichst Dunkleosteus, Inostrancevia und T. rex aus, siehst den Himmel brennen, triffst Dinkinesh (Lucy) und erfährst, welches Zeitalter am Ende den Spitzenplatz holt, und warum.",
  chap=['Intro: vor 4,4 Milliarden Jahren', 'Willkommen bei Simulatium', 'Hadaikum', 'Archaikum: der orange Himmel', 'Schneeball-Erde', 'Kambrische Explosion', 'Silur: die ersten Pflanzen', 'Devon: der Fisch, der läuft', 'Karbon: zu viel Sauerstoff', 'Perm', 'Das Große Sterben', 'Jura', 'Kreide', 'Der Asteroid', 'Paläozän: Titanoboa', 'Dinkinesh (Lucy)', 'Eiszeit', 'Heute', 'Nächstes Mal'],
  src='Quellen (auch im Bild):', cta='Welches Zeitalter hast du am Anfang getippt? Lagst du richtig? Schreib es in die Kommentare.',
  lang='In deiner Sprache ansehen: ⚙ antippen → Audiospur. Verfügbar auf', tags='#WasWäreWenn #Simulatium #Überleben #Urzeit'),
 'id': dict(
  title='Berapa Lama Kamu Bisa Bertahan di Setiap Era Bumi?',
  intro="Simulatium menjalankan simulasi berbasis sains sungguhan, dan kamulah yang ada di dalamnya.\n\nMalam ini kamu mendarat di setiap era sejarah Bumi tanpa apa-apa: tanpa baju pelindung, tanpa alat, hanya kamu. Dari Hadean yang membara sampai hari asteroid menghantam, jam di pergelangan tanganmu menghitung berapa lama kamu bertahan. Sembilan detik? Dua menit? Berminggu-minggu? Seumur hidup?\n\nKamu akan menghirup udara tanpa oksigen, membeku di Bumi Bola Salju, berenang bersama predator pertama, menyusuri hutan pertama, menghindari Dunkleosteus, Inostrancevia, dan T. rex, melihat langit terbakar, bertemu Dinkinesh (Lucy), dan mengetahui era mana yang akhirnya menempati puncak peringkat, dan kenapa.",
  chap=['Pembuka: 4,4 miliar tahun lalu', 'Selamat datang di Simulatium', 'Hadean', 'Arkean: langit jingga', 'Bumi Bola Salju', 'Ledakan Kambrium', 'Silur: tumbuhan pertama', 'Devon: ikan yang berjalan', 'Karbon: oksigen berlebih', 'Perm', 'Kepunahan Besar', 'Jura', 'Kapur', 'Asteroid', 'Paleosen: Titanoboa', 'Dinkinesh (Lucy)', 'Zaman Es', 'Hari ini', 'Lain kali'],
  src='Sumber (juga tampil di layar):', cta='Era mana tebakanmu di awal? Benar? Tulis di kolom komentar.',
  lang='Tonton dalam bahasamu: ketuk ⚙ → Trek audio. Tersedia dalam', tags='#BagaimanaJika #Simulatium #BertahanHidup #Prasejarah'),
 'ja': dict(
  title='地球のすべての時代で、あなたはどれだけ生き延びられる？',
  intro="シミュラティウムは本物の科学にもとづくシミュレーション。その中にいるのは、あなたです。\n\n今夜あなたは、スーツも道具もなく、手ぶらで地球の歴史のすべての時代に降り立ちます。どろどろの冥王代から小惑星が落ちた日まで、手首の時計がどれだけ生き延びられるかを数えます。九秒？二分？数週間？それとも一生？\n\n酸素のない空気を吸い、スノーボールアースで凍え、最初の捕食者と泳ぎ、最初の森を歩き、ダンクルオステウス、イノストランケビア、ティラノサウルスから逃げ、燃える空を見上げ、ディンキネシュ（ルーシー）に出会い、ランクの頂点に立つ時代とその理由を知ることになります。",
  chap=['オープニング：四十四億年前', 'シミュラティウムへようこそ', '冥王代', '太古代：オレンジの空', 'スノーボールアース', 'カンブリア爆発', 'シルル紀：最初の植物', 'デボン紀：歩く魚', '石炭紀：酸素が多すぎる', 'ペルム紀', '大絶滅', 'ジュラ紀', '白亜紀', '小惑星', '暁新世：ティタノボア', 'ディンキネシュ（ルーシー）', '氷河期', '今日', '次回'],
  src='出典（画面にも表示）：', cta='最初に予想した時代は当たりましたか？コメントで教えてください。',
  lang='あなたの言語で見る：⚙ → 音声トラック。対応言語：', tags='#もしも #Simulatium #サバイバル #古生物'),
 'ar': dict(
  title='كم ستصمد في كل حقبة من تاريخ الأرض؟',
  intro="سيميولاتيوم يشغّل محاكاة قائمة على العلم الحقيقي، وأنت من بداخلها.\n\nالليلة تهبط في كل حقبة من تاريخ الأرض بلا شيء: لا بدلة، لا أدوات، أنت فقط. من الدهر الجهنمي المنصهر إلى يوم ارتطام الكويكب، تعدّ الساعة على معصمك كم ستصمد. تسع ثوانٍ؟ دقيقتان؟ أسابيع؟ عمر كامل؟\n\nستتنفس هواءً بلا أكسجين، وتتجمد على الأرض الكرة الثلجية، وتسبح مع أول المفترسات، وتمشي في أول الغابات، وتفلت من دانكليوستيوس وإنوسترانسيفيا والتيرانوصور، وترى السماء تشتعل، وتلتقي دينكينيش (لوسي)، وتعرف أي حقبة تحتل أخيرًا قمة اللوحة، ولماذا.",
  chap=['البداية: قبل 4.4 مليار سنة', 'أهلًا بك في سيميولاتيوم', 'الدهر الجهنمي', 'الدهر السحيق: السماء البرتقالية', 'الأرض الكرة الثلجية', 'الانفجار الكامبري', 'السيلوري: أول النباتات', 'الديفوني: السمكة التي تمشي', 'الكربوني: أكسجين أكثر من اللازم', 'البرمي', 'الموت العظيم', 'الجوراسي', 'الطباشيري', 'الكويكب', 'الباليوسيني: تيتانوبوا', 'دينكينيش (لوسي)', 'العصر الجليدي', 'اليوم', 'في المرة القادمة'],
  src='المصادر (تظهر أيضًا على الشاشة):', cta='أي حقبة خمّنت في البداية؟ هل أصبت؟ أخبرنا في التعليقات.',
  lang='شاهد بلغتك: اضغط ⚙ ← المسار الصوتي. متوفر بـ', tags='#ماذا_لو #Simulatium #البقاء #ما_قبل_التاريخ'),
}
out = {'loc': {}, 'tags': ['how long would you survive every era of earth', 'every era of earth', 'how long would you survive',
                           'how long would you last', 'every era', 'what if', 'earth history', 'prehistoric earth', 'geologic time',
                           'snowball earth', 'cambrian explosion', 'great dying', 'dinosaurs', 't rex', 'asteroid', 'titanoboa', 'lucy',
                           'ice age', 'survival simulation', 'science documentary', 'animated documentary', 'simulation', 'simulatium']}
for k, d in L.items():
    assert len(d['chap']) == len(CH), k
    assert len(d['title']) <= 100, k
    chap = '\n'.join(f'{t} {n}' for t, n in zip(CH, d['chap']))
    desc = f"{d['intro']}\n\n{chap}\n\n{d['src']} {SOURCES}\n\n{d['cta']}\n\n{d['lang']} {LANGS}.\n\n{d['tags']}"
    assert len(desc.encode('utf-8')) < 5000, (k, len(desc.encode('utf-8')))
    out['loc'][k] = {'title': d['title'], 'description': desc}
os.makedirs('meta', exist_ok=True)
json.dump(out, open('meta/ep3.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['description']) for k, v in out['loc'].items()}, len(','.join(out['tags'])))
