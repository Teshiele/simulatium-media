import json, sys
sys.path.insert(0, '/home/claude/bbc/meta')
CH = ['00:00','00:22','00:58','01:57','03:08','04:06','05:14','06:12','06:52','07:46']
L = {
'en': dict(t="What If the Sun Disappeared?",
 intro="What if the Sun vanished right now, light, heat and gravity, all at once? For eight minutes you wouldn't notice a thing. We ran the numbers on what happens next.\n\nAt 8 minutes 20 seconds the sky goes dark, the Moon goes out with it, and Jupiter keeps shining for more than an hour. Within a week Earth's average temperature falls to about −18°C, and within a year to about −73°C. Plants die within weeks, but the oceans freeze over from the top and the deep sea stays liquid, where hydrothermal vents keep life going without any sunlight. Earth flies off at 30 km/s, and it would take about 42,000 years to cross the distance to the nearest star. The twist: starless planets may be the most common kind in our galaxy.",
 ch=['Cold open','The rules','The first hour of darkness','The power stays on, for now','Week one','Year one','Earth flies off','Millions of years later','The twist','Verdict'],
 src="Sources: Caltech planetary scientist David Stevenson on Earth cooling without the Sun (about −18°C in a week, about −73°C in a year) · NASA on light travel time from the Sun · Sumi et al. (2023) and NASA Goddard on rogue planets (about 20 times more than stars) · NOAA on hydrothermal vent ecosystems · World Meteorological Organization, strongest recorded wind gust · Proxima Centauri distance 4.24 light-years. Travel-time maths comes from our own simple model.",
 cta="Tell us in the comments: what would you do with your last eight minutes of sunlight?",
 lang="Watch in your language: tap ⚙ → Audio track. Available in English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 and العربية.",
 tags="#WhatIf #Simulatium #Space"),
'es': dict(t="¿Y si el Sol desapareciera?",
 intro="¿Y si el Sol desapareciera ahora mismo, con su luz, su calor y su gravedad? Durante ocho minutos no notarías nada. Calculamos lo que pasa después.\n\nA los 8 minutos y 20 segundos el cielo se oscurece, la Luna se apaga y Júpiter sigue brillando más de una hora. En una semana, unos −18 °C; en un año, unos −73 °C. Las plantas mueren en semanas, pero el océano profundo sigue líquido bajo el hielo, y las fumarolas hidrotermales mantienen la vida sin luz. La Tierra sale volando a 30 km/s. El giro: los planetas sin estrella podrían ser los más comunes de la galaxia.",
 ch=['Introducción','Las reglas','La primera hora de oscuridad','La electricidad sigue, por ahora','Semana uno','Año uno','La Tierra sale volando','Millones de años después','El giro','Veredicto'],
 src="Fuentes: David Stevenson (Caltech) · NASA · Sumi et al. 2023 · NOAA · OMM · Próxima Centauri, 4,24 años luz.",
 cta="Cuéntanos en los comentarios: ¿qué harías con tus últimos ocho minutos de sol?",
 lang="Escúchalo en tu idioma: toca ⚙ → Pista de audio. Voces generadas por IA.", tags="#QuéPasaríaSi #Simulatium #Espacio"),
'pt': dict(t="E se o Sol desaparecesse?",
 intro="E se o Sol sumisse agora mesmo, com luz, calor e gravidade? Por oito minutos você não notaria nada. Fizemos as contas do que vem depois.\n\nAos 8 minutos e 20 segundos o céu escurece, a Lua apaga e Júpiter continua brilhando por mais de uma hora. Em uma semana, cerca de −18 °C; em um ano, cerca de −73 °C. As plantas morrem em semanas, mas o oceano profundo continua líquido sob o gelo, e as fontes hidrotermais mantêm a vida sem luz. A Terra sai voando a 30 km/s. A virada: planetas sem estrela podem ser os mais comuns da galáxia.",
 ch=['Abertura','As regras','A primeira hora no escuro','A energia continua, por enquanto','Semana um','Ano um','A Terra sai voando','Milhões de anos depois','A virada','Veredito'],
 src="Fontes: David Stevenson (Caltech) · NASA · Sumi et al. 2023 · NOAA · OMM · Proxima Centauri, 4,24 anos-luz.",
 cta="Conta pra gente nos comentários: o que você faria com seus últimos oito minutos de sol?",
 lang="Assista no seu idioma: toque em ⚙ → Faixa de áudio. Vozes geradas por IA.", tags="#ESe #Simulatium #Espaço"),
'hi': dict(t="अगर सूरज गायब हो जाए तो?",
 intro="अगर सूरज अभी, इसी पल, अपनी रोशनी, गर्मी और गुरुत्व समेत गायब हो जाए? आठ मिनट तक आपको कुछ पता नहीं चलेगा। हमने आगे का हिसाब लगाया।\n\n8 मिनट 20 सेकंड पर आसमान अंधेरा, चाँद भी बुझ जाता है, और बृहस्पति एक घंटे से ज़्यादा चमकता रहता है। एक हफ़्ते में करीब −18°C, एक साल में करीब −73°C। पौधे हफ़्तों में मर जाते हैं, लेकिन बर्फ़ के नीचे गहरा समुद्र तरल रहता है और हाइड्रोथर्मल वेंट बिना धूप के जीवन चलाते हैं। धरती 30 किमी/सेकंड से उड़ जाती है। ट्विस्ट: बिना तारे वाले ग्रह शायद आकाशगंगा में सबसे आम हैं।",
 ch=['शुरुआत','नियम','अंधेरे का पहला घंटा','बिजली अभी बाकी','पहला हफ़्ता','पहला साल','धरती उड़ चली','लाखों साल बाद','ट्विस्ट','फ़ैसला'],
 src="स्रोत: डेविड स्टीवेन्सन (Caltech) · NASA · Sumi et al. 2023 · NOAA · WMO · प्रॉक्सिमा सेंटॉरी, 4.24 प्रकाश-वर्ष।",
 cta="कमेंट्स में बताइए: धूप के आख़िरी आठ मिनटों में आप क्या करेंगे?",
 lang="अपनी भाषा में देखें: ⚙ → ऑडियो ट्रैक। आवाज़ें AI से बनी हैं।", tags="#क्याहोगाअगर #Simulatium #अंतरिक्ष"),
'fr': dict(t="Et si le Soleil disparaissait ?",
 intro="Et si le Soleil disparaissait maintenant, lumière, chaleur et gravité comprises ? Pendant huit minutes, tu ne remarquerais rien. On a calculé la suite.\n\nÀ 8 minutes 20 secondes, le ciel devient noir, la Lune s'éteint et Jupiter brille encore plus d'une heure. En une semaine, environ −18 °C ; en un an, environ −73 °C. Les plantes meurent en quelques semaines, mais l'océan profond reste liquide sous la glace, et les cheminées hydrothermales font vivre des êtres sans lumière. La Terre file à 30 km/s. Le rebondissement : les planètes sans étoile sont peut-être les plus nombreuses de la galaxie.",
 ch=['Introduction','Les règles','La première heure dans le noir','Le courant tient, pour l\'instant','Semaine un','Année un','La Terre s\'envole','Des millions d\'années plus tard','Le rebondissement','Verdict'],
 src="Sources : David Stevenson (Caltech) · NASA · Sumi et al. 2023 · NOAA · OMM · Proxima du Centaure, 4,24 années-lumière.",
 cta="Dis-nous en commentaire : que ferais-tu de tes huit dernières minutes de soleil ?",
 lang="Regarde dans ta langue : ⚙ → Piste audio. Voix générées par IA.", tags="#EtSi #Simulatium #Espace"),
'de': dict(t="Was wäre, wenn die Sonne verschwindet?",
 intro="Was wäre, wenn die Sonne jetzt verschwindet, mit Licht, Wärme und Schwerkraft? Acht Minuten lang würdest du nichts merken. Wir haben ausgerechnet, was dann passiert.\n\nNach 8 Minuten und 20 Sekunden wird der Himmel dunkel, der Mond geht aus, und Jupiter leuchtet noch über eine Stunde. Nach einer Woche etwa −18 °C, nach einem Jahr etwa −73 °C. Pflanzen sterben innerhalb von Wochen, doch der tiefe Ozean bleibt unter dem Eis flüssig, und Hydrothermalquellen halten Leben ohne Licht am Laufen. Die Erde fliegt mit 30 km/s davon. Die Wendung: Planeten ohne Stern könnten die häufigsten in unserer Galaxie sein.",
 ch=['Intro','Die Regeln','Die erste Stunde Dunkelheit','Der Strom bleibt, vorerst','Woche eins','Jahr eins','Die Erde fliegt davon','Millionen Jahre später','Die Wendung','Urteil'],
 src="Quellen: David Stevenson (Caltech) · NASA · Sumi et al. 2023 · NOAA · WMO · Proxima Centauri, 4,24 Lichtjahre.",
 cta="Schreib in die Kommentare: Was würdest du mit deinen letzten acht Minuten Sonnenlicht machen?",
 lang="In deiner Sprache: ⚙ → Audiospur. KI-generierte Stimmen.", tags="#WasWäreWenn #Simulatium #Weltraum"),
'id': dict(t="Bagaimana Jika Matahari Menghilang?",
 intro="Bagaimana jika Matahari lenyap sekarang juga, beserta cahaya, panas, dan gravitasinya? Selama delapan menit kamu tidak akan sadar. Kami menghitung apa yang terjadi selanjutnya.\n\nPada menit 8 lewat 20 detik langit gelap, Bulan ikut padam, dan Jupiter masih bersinar lebih dari satu jam. Dalam seminggu sekitar −18°C, dalam setahun sekitar −73°C. Tumbuhan mati dalam hitungan minggu, tapi laut dalam tetap cair di bawah es, dan ventilasi hidrotermal menjaga kehidupan tanpa cahaya. Bumi melesat pergi dengan 30 km/detik. Kejutannya: planet tanpa bintang mungkin jenis paling umum di galaksi kita.",
 ch=['Pembuka','Aturan','Jam pertama dalam gelap','Listrik masih menyala','Minggu pertama','Tahun pertama','Bumi melesat pergi','Jutaan tahun kemudian','Kejutan','Putusan'],
 src="Sumber: David Stevenson (Caltech) · NASA · Sumi et al. 2023 · NOAA · WMO · Proxima Centauri, 4,24 tahun cahaya.",
 cta="Tulis di komentar: apa yang akan kamu lakukan dengan delapan menit terakhir sinar matahari?",
 lang="Tonton dalam bahasamu: ketuk ⚙ → Trek audio. Suara dibuat dengan AI.", tags="#BagaimanaJika #Simulatium #LuarAngkasa"),
'ja': dict(t="もしも太陽が消えたら？",
 intro="もし今この瞬間、太陽が光も熱も重力もまとめて消えたら？ 8分間は何も気づかない。その先を計算してみた。\n\n8分20秒後に空は真っ暗に。月も消え、木星だけが1時間以上輝き続ける。1週間で約−18℃、1年で約−73℃。植物は数週間で枯れるが、深海は氷の下で液体のまま、熱水噴出孔が光なしで命を支える。地球は秒速30キロで飛び去る。そしてどんでん返し：恒星を持たない惑星こそ、銀河でいちばん多いのかもしれない。",
 ch=['オープニング','ルール','暗闇の最初の1時間','電気はまだ使える','1週間目','1年目','地球が飛び去る','数百万年後','どんでん返し','最終判定'],
 src="出典：デビッド・スティーブンソン（カリフォルニア工科大学）・NASA・Sumi et al. 2023・NOAA・世界気象機関・プロキシマ・ケンタウリ（4.24光年）",
 cta="コメントで教えて：最後の8分間の日差しで、何をする？",
 lang="自分の言語で見る：⚙ → 音声トラック。音声はAIで生成しています。", tags="#もしも #Simulatium #宇宙"),
'ar': dict(t="ماذا لو اختفت الشمس؟",
 intro="ماذا لو اختفت الشمس الآن، بضوئها وحرارتها وجاذبيتها؟ لمدة ثماني دقائق لن تلاحظ شيئًا. حسبنا ما يحدث بعد ذلك.\n\nبعد 8 دقائق و20 ثانية تُظلم السماء، وينطفئ القمر، ويظل المشتري يلمع لأكثر من ساعة. خلال أسبوع نحو −18 درجة، وخلال سنة نحو −73 درجة. تموت النباتات خلال أسابيع، لكن المحيط العميق يبقى سائلًا تحت الجليد، والفتحات الحرارية المائية تُبقي الحياة دون ضوء. تنطلق الأرض بسرعة 30 كم في الثانية. والمفاجأة: الكواكب بلا نجوم قد تكون الأكثر شيوعًا في مجرتنا.",
 ch=['البداية','القواعد','الساعة الأولى من الظلام','الكهرباء باقية حتى الآن','الأسبوع الأول','السنة الأولى','الأرض تنطلق بعيدًا','بعد ملايين السنين','المفاجأة','الحكم'],
 src="المصادر: ديفيد ستيفنسون (كالتك) · ناسا · Sumi et al. 2023 · NOAA · المنظمة العالمية للأرصاد الجوية · بروكسيما سنتوري على بعد 4.24 سنة ضوئية.",
 cta="أخبرنا في التعليقات: ماذا ستفعل في آخر ثماني دقائق من ضوء الشمس؟",
 lang="شاهد بلغتك: اضغط ⚙ ← المسار الصوتي. الأصوات مولّدة بالذكاء الاصطناعي.", tags="#ماذا_لو #Simulatium #الفضاء"),
}
TAGS = ["what if the sun disappeared","what if the sun disappeared for 1 second","sun disappeared","what would happen if the sun disappeared","no sun","what if the sun went out","rogue planet","earth without the sun","what if","simulatium","simulatum"]
NAMES = dict(en='English (primary)',es='Español',pt='Português (Brasil)',hi='हिन्दी',fr='Français',de='Deutsch',id='Bahasa Indonesia',ja='日本語',ar='العربية')
def desc(k):
    d=L[k]; sep='\n' if k=='en' else ' · '
    chap = sep.join(f'{t} {n}' for t,n in zip(CH,d['ch']))
    return f"{d['intro']}\n\n{chap}\n\n{d['src']}\n\n{d['cta']}\n\n{d['lang']}\n\n{d['tags']}"
out=['# Simulatium: What If the Sun Disappeared? (upload metadata)\n','Launch slate #4 (Tier A ≈199k searches/month, Gate 2 passed). Playlist: All Simulations + What If… Space.','Settings: Education · Not made for kids · Altered or synthetic content: Yes (AI voices) · Language: English.\n']
for k in L:
    out+= [f'### {NAMES[k]}', f'**Title:** {L[k]["t"]}\n', '**Description:**', desc(k), '']
    if k=='en': out+=['**Tags:** '+', '.join(TAGS),'']
open('/home/claude/bbc/rts/out/final/Simulatium_sun_metadata.md','w').write('\n'.join(out))
json.dump(dict(loc={k:{'title':L[k]['t'],'description':desc(k)} for k in L},tags=TAGS,title=L['en']['t'],desc=desc('en')),open('/home/claude/bbc/meta/sun.json','w'),ensure_ascii=False)
print({k:len(desc(k)) for k in L})
