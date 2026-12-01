"""Ep 4 YouTube metadata in 9 languages -> meta/ep4.json (title, description with chapters and sources, tags)."""
import json, os
os.chdir('/home/claude/an5/ep4')
CH = ['00:00', '00:46', '01:42', '02:38', '03:29', '04:25', '05:47', '06:57', '08:01', '08:40', '10:02', '10:54', '11:44']
SOURCES = ('Ganopolski, Winkelmann & Schellnhuber (2016) Nature · Wright et al. (2006) Nature · Watts et al. (2025) Nature Geoscience · '
           'Meyers & Malinverno (2018) PNAS · Farnsworth et al. (2023) Nature Geoscience · Sherwood & Huber (2010) PNAS · Graham et al. (2024) · '
           'Ozaki & Reinhard (2021) Nature Geoscience · Wolf & Toon (2015) JGR · O\'Malley-James et al. (2013) Int. J. Astrobiology · '
           'Sawala et al. (2025) Nature Astronomy · Schröder & Smith (2008) MNRAS')
LANGS = 'English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語, العربية'
L = {
 'en': dict(title="How Long Would You Survive in Every Era of Earth's Future?",
  intro="Simulatium runs real-science simulations, and you're the one inside them.\n\nTonight you travel forward through every era of Earth's future with nothing: no suit, no tools, just you. A new ice age, a new ocean tearing Africa apart, the Mediterranean squeezed into mountains, the killer heat of Pangaea Ultima, a ring-of-fire eclipse, the day the oxygen runs out, the oceans boiling into space, the very last life on Earth, and the red giant Sun. How long would you last in each one? And which era is the worst place on the whole list?",
  chap=['Cold open: 1 billion years from now', 'Welcome to Simulatium', '+100,000 years: the ice comes back', '+10 million years: a new ocean', '+50 million years: the sea that disappeared', '+250 million years: Pangaea Ultima', '+600 million years: the ring of fire', '+1 billion years: the air runs out', '+1.5 billion years: the oceans leave', '+2.8 billion years: the last life', 'The end of Earth', "Today: Earth's story in one day", 'Next time'],
  src='Sources (also shown on screen):', cta='Which era did you guess would be the worst? And which future era would you visit for one day? Tell us in the comments.',
  lang='Watch in your language: tap ⚙ → Audio track. Available in', tags='#WhatIf #Simulatium #FutureEarth #Survival'),
 'es': dict(title='¿Cuánto sobrevivirías en cada era del futuro de la Tierra?',
  intro="Simulatium ejecuta simulaciones con ciencia real, y tú estás dentro de ellas.\n\nEsta noche viajas hacia adelante por cada era del futuro de la Tierra sin nada: sin traje, sin herramientas, solo tú. Una nueva glaciación, un océano que parte África, el Mediterráneo convertido en montañas, el calor letal de Pangea Última, un eclipse anillo de fuego, el día en que se acaba el oxígeno, los océanos escapando al espacio, la última vida de la Tierra y el Sol gigante rojo. ¿Cuánto durarías en cada una? ¿Y cuál es la peor de la lista?",
  chap=['Apertura: dentro de mil millones de años', 'Bienvenido a Simulatium', '+100.000 años: vuelve el hielo', '+10 millones de años: un océano nuevo', '+50 millones de años: el mar que desapareció', '+250 millones de años: Pangea Última', '+600 millones de años: el anillo de fuego', '+1.000 millones de años: se acaba el aire', '+1.500 millones de años: se van los océanos', '+2.800 millones de años: la última vida', 'El fin de la Tierra', 'Hoy: la historia de la Tierra en un día', 'La próxima vez'],
  src='Fuentes (también en pantalla):', cta='¿Qué era pensaste que sería la peor? ¿Y qué era del futuro visitarías un día? Cuéntanoslo en los comentarios.',
  lang='Míralo en tu idioma: toca ⚙ → Pista de audio. Disponible en', tags='#QuéPasaríaSi #Simulatium #FuturoDeLaTierra #Supervivencia'),
 'pt': dict(title='Quanto Tempo Você Sobreviveria em Cada Era do Futuro da Terra?',
  intro="O Simulatium roda simulações com ciência real, e você está dentro delas.\n\nHoje você viaja para a frente por cada era do futuro da Terra sem nada: sem traje, sem ferramentas, só você. Uma nova era do gelo, um oceano rasgando a África, o Mediterrâneo virando montanhas, o calor mortal da Pangeia Última, um eclipse anel de fogo, o dia em que o oxigênio acaba, os oceanos fugindo para o espaço, a última vida da Terra e o Sol gigante vermelho. Quanto tempo você duraria em cada uma? E qual é a pior da lista?",
  chap=['Abertura: daqui a um bilhão de anos', 'Bem-vindo ao Simulatium', '+100 mil anos: o gelo volta', '+10 milhões de anos: um novo oceano', '+50 milhões de anos: o mar que sumiu', '+250 milhões de anos: Pangeia Última', '+600 milhões de anos: o anel de fogo', '+1 bilhão de anos: o ar acaba', '+1,5 bilhão de anos: os oceanos vão embora', '+2,8 bilhões de anos: a última vida', 'O fim da Terra', 'Hoje: a história da Terra em um dia', 'Da próxima vez'],
  src='Fontes (também na tela):', cta='Qual era você achou que seria a pior? E qual era do futuro você visitaria por um dia? Conta nos comentários.',
  lang='Assista no seu idioma: toque em ⚙ → Faixa de áudio. Disponível em', tags='#EseFosse #Simulatium #FuturoDaTerra #Sobrevivência'),
 'hi': dict(title='धरती के भविष्य के हर दौर में तुम कितनी देर ज़िंदा रहते?',
  intro="सिम्युलेटियम असली विज्ञान पर आधारित सिमुलेशन चलाता है, और उनके अंदर तुम हो।\n\nआज रात तुम धरती के भविष्य के हर दौर में आगे का सफ़र करते हो, खाली हाथ: न सूट, न औज़ार, बस तुम। नया हिमयुग, अफ़्रीका को चीरता नया महासागर, पहाड़ों में बदलता भूमध्य सागर, पैंजिया अल्टिमा की जानलेवा गर्मी, आग का छल्ला बनाता सूर्यग्रहण, वह दिन जब ऑक्सीजन ख़त्म होती है, अंतरिक्ष में उड़ते महासागर, धरती का आख़िरी जीवन और लाल दानव सूरज। हर दौर में तुम कितनी देर टिकते? और लिस्ट में सबसे बुरा दौर कौन सा है?",
  chap=['शुरुआत: आज से एक अरब साल बाद', 'सिम्युलेटियम में स्वागत', '+1 लाख साल: बर्फ़ लौटती है', '+1 करोड़ साल: नया महासागर', '+5 करोड़ साल: ग़ायब हुआ सागर', '+25 करोड़ साल: पैंजिया अल्टिमा', '+60 करोड़ साल: आग का छल्ला', '+1 अरब साल: हवा ख़त्म', '+1.5 अरब साल: महासागर चले जाते हैं', '+2.8 अरब साल: आख़िरी जीवन', 'धरती का अंत', 'आज: एक दिन में धरती की कहानी', 'अगली बार'],
  src='स्रोत (स्क्रीन पर भी):', cta='तुम्हारे हिसाब से सबसे बुरा दौर कौन सा था? और भविष्य के किस दौर में एक दिन बिताना चाहोगे? कमेंट में बताओ।',
  lang='अपनी भाषा में देखें: ⚙ → ऑडियो ट्रैक दबाएँ। उपलब्ध भाषाएँ:', tags='#WhatIf #Simulatium #धरती_का_भविष्य #सर्वाइवल'),
 'fr': dict(title='Combien de Temps Survivrais-tu à Chaque Ère du Futur de la Terre ?',
  intro="Simulatium lance des simulations fondées sur la vraie science, et c'est toi qui es dedans.\n\nCe soir, tu avances à travers chaque ère du futur de la Terre sans rien : pas de combinaison, pas d'outils, juste toi. Une nouvelle glaciation, un océan qui déchire l'Afrique, la Méditerranée devenue montagnes, la chaleur mortelle de la Pangée Ultime, une éclipse anneau de feu, le jour où l'oxygène s'épuise, les océans qui fuient dans l'espace, la dernière vie sur Terre et le Soleil géante rouge. Combien de temps tiendrais-tu dans chacune ? Et laquelle est la pire de la liste ?",
  chap=["Ouverture : dans un milliard d'années", 'Bienvenue dans Simulatium', '+100 000 ans : le retour de la glace', "+10 millions d'années : un nouvel océan", "+50 millions d'années : la mer disparue", "+250 millions d'années : la Pangée Ultime", "+600 millions d'années : l'anneau de feu", "+1 milliard d'années : plus d'air", "+1,5 milliard d'années : les océans s'en vont", "+2,8 milliards d'années : la dernière vie", 'La fin de la Terre', "Aujourd'hui : l'histoire de la Terre en un jour", 'La prochaine fois'],
  src="Sources (aussi à l'écran) :", cta="Quelle ère pensais-tu être la pire ? Et quelle ère du futur visiterais-tu une journée ? Dis-le en commentaire.",
  lang='Regarde dans ta langue : appuie sur ⚙ → Piste audio. Disponible en', tags='#EtSi #Simulatium #FuturDeLaTerre #Survie'),
 'de': dict(title='Wie Lange Würdest Du in Jedem Zeitalter der Zukunft der Erde Überleben?',
  intro="Simulatium führt Simulationen mit echter Wissenschaft durch, und du steckst mittendrin.\n\nHeute reist du vorwärts durch jedes Zeitalter der Zukunft der Erde, mit nichts: kein Anzug, kein Werkzeug, nur du. Eine neue Eiszeit, ein Ozean, der Afrika zerreißt, das Mittelmeer als Gebirge, die tödliche Hitze von Pangaea Ultima, eine Feuerring-Finsternis, der Tag, an dem der Sauerstoff ausgeht, Ozeane, die ins All entweichen, das letzte Leben auf der Erde und die Sonne als Roter Riese. Wie lange würdest du jeweils durchhalten? Und welches ist das schlimmste?",
  chap=['Intro: in einer Milliarde Jahren', 'Willkommen bei Simulatium', '+100.000 Jahre: das Eis kehrt zurück', '+10 Millionen Jahre: ein neuer Ozean', '+50 Millionen Jahre: das verschwundene Meer', '+250 Millionen Jahre: Pangaea Ultima', '+600 Millionen Jahre: der Feuerring', '+1 Milliarde Jahre: die Luft geht aus', '+1,5 Milliarden Jahre: die Ozeane verschwinden', '+2,8 Milliarden Jahre: das letzte Leben', 'Das Ende der Erde', 'Heute: die Erdgeschichte an einem Tag', 'Nächstes Mal'],
  src='Quellen (auch im Bild):', cta='Welches Zeitalter hast du für das schlimmste gehalten? Und welches würdest du einen Tag lang besuchen? Schreib es in die Kommentare.',
  lang='In deiner Sprache ansehen: ⚙ antippen → Audiospur. Verfügbar auf', tags='#WasWäreWenn #Simulatium #ZukunftDerErde #Überleben'),
 'id': dict(title='Berapa Lama Kamu Bisa Bertahan di Setiap Era Masa Depan Bumi?',
  intro="Simulatium menjalankan simulasi berbasis sains sungguhan, dan kamulah yang ada di dalamnya.\n\nMalam ini kamu melaju ke setiap era masa depan Bumi tanpa apa-apa: tanpa baju pelindung, tanpa alat, hanya kamu. Zaman es baru, samudra yang membelah Afrika, Laut Tengah yang jadi pegunungan, panas mematikan Pangea Ultima, gerhana cincin api, hari ketika oksigen habis, lautan yang lepas ke luar angkasa, kehidupan terakhir di Bumi, dan Matahari raksasa merah. Berapa lama kamu bertahan di masing-masing? Dan mana yang paling buruk?",
  chap=['Pembuka: satu miliar tahun lagi', 'Selamat datang di Simulatium', '+100.000 tahun: es kembali', '+10 juta tahun: samudra baru', '+50 juta tahun: laut yang hilang', '+250 juta tahun: Pangea Ultima', '+600 juta tahun: cincin api', '+1 miliar tahun: udara habis', '+1,5 miliar tahun: lautan pergi', '+2,8 miliar tahun: kehidupan terakhir', 'Akhir Bumi', 'Hari ini: kisah Bumi dalam satu hari', 'Lain kali'],
  src='Sumber (juga tampil di layar):', cta='Era mana yang kamu tebak paling buruk? Dan era masa depan mana yang ingin kamu kunjungi sehari? Tulis di kolom komentar.',
  lang='Tonton dalam bahasamu: ketuk ⚙ → Trek audio. Tersedia dalam', tags='#BagaimanaJika #Simulatium #MasaDepanBumi #BertahanHidup'),
 'ja': dict(title='地球の未来のすべての時代で、あなたはどれだけ生き延びられる？',
  intro="シミュラティウムは本物の科学にもとづくシミュレーション。その中にいるのは、あなたです。\n\n今夜あなたは、スーツも道具もなく、地球の未来のすべての時代へ進みます。新しい氷河期、アフリカを裂く新しい海、山脈に変わる地中海、パンゲア・ウルティマの殺人的な暑さ、炎の輪の日食、酸素が尽きる日、宇宙へ逃げていく海、地球最後の生命、そして赤色巨星の太陽。それぞれで、どれだけ生き延びられる？一番ひどい時代はどこ？",
  chap=['オープニング：十億年後', 'シミュラティウムへようこそ', '+10万年：氷が戻る', '+1000万年：新しい海', '+5000万年：消えた海', '+2億5000万年：パンゲア・ウルティマ', '+6億年：炎の輪', '+10億年：空気が尽きる', '+15億年：海が去る', '+28億年：最後の生命', '地球の終わり', '今日：地球の歴史を一日で', '次回'],
  src='出典（画面にも表示）：', cta='一番ひどいと予想した時代はどこ？未来の時代を一日だけ訪れるなら？コメントで教えてください。',
  lang='あなたの言語で見る：⚙ → 音声トラック。対応言語：', tags='#もしも #Simulatium #地球の未来 #サバイバル'),
 'ar': dict(title='كم ستصمد في كل حقبة من مستقبل الأرض؟',
  intro="سيميولاتيوم يشغّل محاكاة قائمة على العلم الحقيقي، وأنت من بداخلها.\n\nالليلة تسافر إلى الأمام عبر كل حقبة من مستقبل الأرض بلا شيء: لا بدلة، لا أدوات، أنت فقط. عصر جليدي جديد، محيط يشق أفريقيا، المتوسط وقد صار جبالًا، حر بانجيا ألتيما القاتل، كسوف حلقة النار، يوم نفاد الأكسجين، محيطات تتسرب إلى الفضاء، آخر حياة على الأرض، والشمس عملاقًا أحمر. كم ستصمد في كل منها؟ وأيها الأسوأ في القائمة؟",
  chap=['البداية: بعد مليار سنة', 'أهلًا بك في سيميولاتيوم', '+100 ألف سنة: عودة الجليد', '+10 ملايين سنة: محيط جديد', '+50 مليون سنة: البحر الذي اختفى', '+250 مليون سنة: بانجيا ألتيما', '+600 مليون سنة: حلقة النار', '+1 مليار سنة: نفاد الهواء', '+1.5 مليار سنة: رحيل المحيطات', '+2.8 مليار سنة: آخر حياة', 'نهاية الأرض', 'اليوم: قصة الأرض في يوم واحد', 'في المرة القادمة'],
  src='المصادر (تظهر أيضًا على الشاشة):', cta='أي حقبة توقعت أنها الأسوأ؟ وأي حقبة من المستقبل ستزورها ليوم واحد؟ أخبرنا في التعليقات.',
  lang='شاهد بلغتك: اضغط ⚙ ← المسار الصوتي. متوفر بـ', tags='#ماذا_لو #Simulatium #مستقبل_الأرض #البقاء'),
}
out = {'loc': {}, 'tags': ['how long would you survive every era of earths future', "every era of earth's future", 'how long would you survive',
                           'future of earth', 'earth future timeline', 'what if', 'pangaea ultima', 'red giant sun', 'end of earth',
                           'last life on earth', 'next ice age', 'new ocean africa', 'ring of fire eclipse', 'oxygen runs out', 'oceans evaporate',
                           'andromeda collision', 'survival simulation', 'science documentary', 'animated documentary', 'simulation', 'simulatium']}
for k, d in L.items():
    assert len(d['chap']) == len(CH), k
    assert len(d['title']) <= 100, k
    chap = '\n'.join(f'{t} {n}' for t, n in zip(CH, d['chap']))
    desc = f"{d['intro']}\n\n{chap}\n\n{d['src']} {SOURCES}\n\n{d['cta']}\n\n{d['lang']} {LANGS}.\n\n{d['tags']}"
    assert len(desc.encode('utf-8')) < 5000, (k, len(desc.encode('utf-8')))
    out['loc'][k] = {'title': d['title'], 'description': desc}
json.dump(out, open('meta/ep4.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['description']) for k, v in out['loc'].items()}, len(','.join(out['tags'])))
