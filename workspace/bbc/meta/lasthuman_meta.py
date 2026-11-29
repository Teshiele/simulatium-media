import json
CH = ['00:00','00:30','01:03','02:00','02:43','03:38','04:20','05:14','06:03','06:51','07:39']
L = {
'en': dict(t="What If You Were the Last Human on Earth?",
 intro="What if you blinked, and every other human on Earth was gone? 8.2 billion people, minus one. We ran the numbers on what happens next, hour by hour and year by year.\n\nThe power grid collapses into a blackout within about a day. New York's subway floods within about 36 hours once the pumps stop. Phone towers die on day three. Then we work out how long one supermarket can feed you (over 20 years), why petrol goes off within a year, what really kills the last human, and what the planet looks like 50 and 10,000 years later. The twist: you're the last human, but not the last human message.",
 ch=['Cold open','The rules','The first hours','Days 2–7','Food','Fuel and power','What actually kills you','Alone','Nature takes over','The twist','Verdict'],
 src="Sources: Alan Weisman, The World Without Us (2007), on the subway pumps, Lexington Avenue and city decay · grid operators on blackout timelines · US EIA and fuel-industry guidance on petrol and ethanol shelf life · USDA on canned-food quality · Addiss et al. (1990), lifetime risk of appendicitis · NASA/JPL on Voyager 1 and the Golden Record. Supermarket food maths comes from our own simple model.",
 cta="Tell us in the comments: what would you do first as the last human on Earth?",
 lang="Watch in your language: tap ⚙ → Audio track. Available in English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 and العربية.",
 tags="#WhatIf #Simulatium #LastHuman"),
'es': dict(t="¿Y si fueras el último humano de la Tierra?",
 intro="¿Y si parpadearas y todos los demás humanos hubieran desaparecido? 8.200 millones de personas, menos una. Hicimos los cálculos hora a hora y año a año.\n\nLa red eléctrica cae en un día, el metro de Nueva York se inunda en unas 36 horas, las antenas mueren el día tres. Luego: cuánto te alimenta un supermercado (más de 20 años), por qué la gasolina caduca en un año, qué mata de verdad al último humano y cómo se ve el planeta 50 y 10.000 años después.",
 ch=['Introducción','Las reglas','Las primeras horas','Días 2–7','Comida','Combustible y energía','Qué te mata de verdad','Solo','La naturaleza vuelve','El giro','Veredicto'],
 src="Fuentes: Alan Weisman, El mundo sin nosotros · operadores de red · EIA (EE. UU.) · USDA · Addiss et al. 1990 · NASA/JPL.",
 cta="Cuéntanos en los comentarios: ¿qué harías primero como el último humano de la Tierra?",
 lang="Escúchalo en tu idioma: toca ⚙ → Pista de audio. Voces generadas por IA.", tags="#QuéPasaríaSi #Simulatium #ÚltimoHumano"),
'pt': dict(t="E se você fosse o último humano da Terra?",
 intro="E se você piscasse e todos os outros humanos tivessem sumido? 8,2 bilhões de pessoas, menos uma. Fizemos as contas, hora a hora e ano a ano.\n\nA rede elétrica cai em cerca de um dia, o metrô de Nova York inunda em cerca de 36 horas, as torres de celular morrem no terceiro dia. Depois: quanto tempo um supermercado te alimenta (mais de 20 anos), por que a gasolina estraga em um ano, o que realmente mata o último humano e como o planeta fica 50 e 10.000 anos depois.",
 ch=['Abertura','As regras','As primeiras horas','Dias 2–7','Comida','Combustível e energia','O que realmente mata','Sozinho','A natureza volta','A virada','Veredito'],
 src="Fontes: Alan Weisman, O Mundo Sem Nós · operadores de rede · EIA (EUA) · USDA · Addiss et al. 1990 · NASA/JPL.",
 cta="Conta pra gente nos comentários: o que você faria primeiro como o último humano da Terra?",
 lang="Assista no seu idioma: toque em ⚙ → Faixa de áudio. Vozes geradas por IA.", tags="#ESe #Simulatium #ÚltimoHumano"),
'hi': dict(t="अगर आप धरती पर आखिरी इंसान हों तो?",
 intro="अगर आप पलक झपकाएँ और धरती के बाकी सारे इंसान गायब हो जाएँ? 8.2 अरब लोग, माइनस एक। हमने घंटे-दर-घंटे और साल-दर-साल हिसाब लगाया।\n\nबिजली ग्रिड करीब एक दिन में ठप, न्यूयॉर्क का सबवे करीब 36 घंटों में डूबा, तीसरे दिन मोबाइल टावर बंद। फिर: एक सुपरमार्केट आपको कितने साल खिला सकता है (20+ साल), पेट्रोल एक साल में क्यों खराब होता है, आखिरी इंसान को असल में क्या मारता है, और 50 व 10,000 साल बाद धरती कैसी दिखेगी।",
 ch=['शुरुआत','नियम','पहले घंटे','दिन 2–7','खाना','ईंधन और बिजली','असल ख़तरा','अकेलापन','प्रकृति की वापसी','ट्विस्ट','फ़ैसला'],
 src="स्रोत: Alan Weisman, The World Without Us · ग्रिड ऑपरेटर · US EIA · USDA · Addiss et al. 1990 · NASA/JPL.",
 cta="कमेंट्स में बताइए: धरती के आखिरी इंसान के तौर पर आप सबसे पहले क्या करेंगे?",
 lang="अपनी भाषा में देखें: ⚙ → ऑडियो ट्रैक। आवाज़ें AI से बनी हैं।", tags="#क्याहोगाअगर #Simulatium #आखिरीइंसान"),
'fr': dict(t="Et si tu étais le dernier humain sur Terre ?",
 intro="Et si tu clignais des yeux et que tous les autres humains avaient disparu ? 8,2 milliards de personnes, moins une. On a fait les calculs, heure par heure et année par année.\n\nLe réseau électrique s'effondre en une journée environ, le métro de New York est inondé en 36 heures, les antennes meurent au troisième jour. Ensuite : combien de temps un supermarché peut te nourrir (plus de 20 ans), pourquoi l'essence se périme en un an, ce qui tue vraiment le dernier humain, et la planète 50 puis 10 000 ans plus tard.",
 ch=['Introduction','Les règles','Les premières heures','Jours 2 à 7','La nourriture','Carburant et énergie','Ce qui te tue vraiment','Seul','La nature reprend','Le rebondissement','Verdict'],
 src="Sources : Alan Weisman, Homo disparitus · gestionnaires de réseau · EIA (États-Unis) · USDA · Addiss et al. 1990 · NASA/JPL.",
 cta="Dis-nous en commentaire : que ferais-tu en premier en tant que dernier humain sur Terre ?",
 lang="Regarde dans ta langue : ⚙ → Piste audio. Voix générées par IA.", tags="#EtSi #Simulatium #DernierHumain"),
'de': dict(t="Was wäre, wenn du der letzte Mensch auf der Erde wärst?",
 intro="Was wäre, wenn du blinzelst und alle anderen Menschen weg sind? 8,2 Milliarden Menschen, minus einer. Wir haben nachgerechnet, Stunde für Stunde und Jahr für Jahr.\n\nDas Stromnetz bricht in etwa einem Tag zusammen, die New Yorker U-Bahn läuft in rund 36 Stunden voll, an Tag drei sterben die Funkmasten. Dann: Wie lange dich ein Supermarkt ernährt (über 20 Jahre), warum Benzin nach einem Jahr hinüber ist, was den letzten Menschen wirklich tötet und wie die Erde nach 50 und 10.000 Jahren aussieht.",
 ch=['Intro','Die Regeln','Die ersten Stunden','Tag 2 bis 7','Essen','Treibstoff und Strom','Was dich wirklich tötet','Allein','Die Natur kehrt zurück','Die Wendung','Urteil'],
 src="Quellen: Alan Weisman, Die Welt ohne uns · Netzbetreiber · US EIA · USDA · Addiss et al. 1990 · NASA/JPL.",
 cta="Schreib in die Kommentare: Was würdest du als letzter Mensch auf der Erde zuerst tun?",
 lang="In deiner Sprache: ⚙ → Audiospur. KI-generierte Stimmen.", tags="#WasWäreWenn #Simulatium #LetzterMensch"),
'id': dict(t="Bagaimana Jika Kamu Manusia Terakhir di Bumi?",
 intro="Bagaimana jika kamu berkedip dan semua manusia lain lenyap? 8,2 miliar orang, dikurangi satu. Kami menghitungnya jam demi jam dan tahun demi tahun.\n\nJaringan listrik padam total dalam sekitar sehari, kereta bawah tanah New York terendam dalam sekitar 36 jam, menara seluler mati di hari ketiga. Lalu: berapa lama satu supermarket bisa memberimu makan (lebih dari 20 tahun), kenapa bensin rusak dalam setahun, apa yang benar-benar membunuh manusia terakhir, dan seperti apa Bumi 50 dan 10.000 tahun kemudian.",
 ch=['Pembuka','Aturan','Jam-jam pertama','Hari 2–7','Makanan','BBM dan listrik','Yang benar-benar membunuh','Sendirian','Alam kembali','Kejutan','Putusan'],
 src="Sumber: Alan Weisman, The World Without Us · operator jaringan listrik · US EIA · USDA · Addiss et al. 1990 · NASA/JPL.",
 cta="Tulis di komentar: apa yang pertama kali kamu lakukan sebagai manusia terakhir di Bumi?",
 lang="Tonton dalam bahasamu: ketuk ⚙ → Trek audio. Suara dibuat dengan AI.", tags="#BagaimanaJika #Simulatium #ManusiaTerakhir"),
'ja': dict(t="もしも君が地球最後の人間だったら？",
 intro="まばたきをしたら、ほかの人類がみんな消えていたら？ 82億人マイナス1。1時間ごと、1年ごとに計算してみた。\n\n電力網は約1日でブラックアウト、ニューヨークの地下鉄は約36時間で水没、3日目に携帯の基地局が止まる。さらに、スーパー1軒で何年生きられるか（20年以上）、ガソリンが1年でだめになる理由、最後の人間を本当に死なせるもの、そして50年後と1万年後の地球。",
 ch=['オープニング','ルール','最初の数時間','2日目〜7日目','食べ物','燃料と電気','本当の死因','ひとりぼっち','自然が戻る','どんでん返し','最終判定'],
 src="出典：アラン・ワイズマン『人類が消えた世界』・電力系統運用者・米国EIA・USDA・Addiss et al. 1990・NASA/JPL",
 cta="コメントで教えて：地球最後の人間になったら、まず何をする？",
 lang="自分の言語で見る：⚙ → 音声トラック。音声はAIで生成しています。", tags="#もしも #Simulatium #最後の人類"),
'ar': dict(t="ماذا لو كنت آخر إنسان على الأرض؟",
 intro="ماذا لو رمشت بعينيك فاختفى كل البشر الآخرين؟ 8.2 مليار إنسان، ناقص واحد. حسبنا ما يحدث ساعة بساعة وسنة بسنة.\n\nتنهار شبكة الكهرباء خلال يوم تقريبًا، ويغرق مترو نيويورك خلال نحو 36 ساعة، وتموت أبراج الجوال في اليوم الثالث. ثم: كم يطعمك سوبرماركت واحد (أكثر من 20 سنة)، ولماذا يفسد البنزين خلال سنة، وما الذي يقتل آخر إنسان فعلًا، وكيف تبدو الأرض بعد 50 و10,000 سنة.",
 ch=['البداية','القواعد','الساعات الأولى','الأيام 2–7','الطعام','الوقود والكهرباء','ما الذي يقتلك فعلًا','وحيدًا','الطبيعة تعود','المفاجأة','الحكم'],
 src="المصادر: آلان وايزمان، العالم من دوننا · مشغلو الشبكات · إدارة معلومات الطاقة الأمريكية · وزارة الزراعة الأمريكية · Addiss et al. 1990 · NASA/JPL.",
 cta="أخبرنا في التعليقات: ماذا ستفعل أولًا كآخر إنسان على الأرض؟",
 lang="شاهد بلغتك: اضغط ⚙ ← المسار الصوتي. الأصوات مولّدة بالذكاء الاصطناعي.", tags="#ماذا_لو #Simulatium #آخر_إنسان"),
}
TAGS = ["what if you were the last human on earth","last human on earth","last person on earth","what if everyone disappeared","what if humans disappeared","world without humans","the world without us","alone on earth","what if","simulatium","simulatum"]
NAMES = dict(en='English (primary)',es='Español',pt='Português (Brasil)',hi='हिन्दी',fr='Français',de='Deutsch',id='Bahasa Indonesia',ja='日本語',ar='العربية')
def desc(k):
    d=L[k]; sep='\n' if k=='en' else ' · '
    chap = sep.join(f'{t} {n}' for t,n in zip(CH,d['ch']))
    return f"{d['intro']}\n\n{chap}\n\n{d['src']}\n\n{d['cta']}\n\n{d['lang']}\n\n{d['tags']}"
if __name__=='__main__':
    out=['# Simulatium: What If You Were the Last Human on Earth? (upload metadata)\n','Launch slate #2 (Tier A, Gate 2 passed). Playlist: All Simulations + What If… Humanity.','Settings: Education · Not made for kids · Altered or synthetic content: Yes (AI voices) · Language: English.\n']
    for k in L:
        out+= [f'### {NAMES[k]}', f'**Title:** {L[k]["t"]}\n', '**Description:**', desc(k), '']
        if k=='en': out+=['**Tags:** '+', '.join(TAGS),'']
    open('/home/claude/bbc/rts/out/final/Simulatium_lasthuman_metadata.md','w').write('\n'.join(out))
    loc={k:{'title':L[k]['t'],'description':desc(k)} for k in L}
    json.dump(dict(loc=loc,tags=TAGS,title=L['en']['t'],desc=desc('en')),open('/home/claude/bbc/meta/lasthuman.json','w'),ensure_ascii=False)
    print({k:(len(L[k]['t']),len(desc(k))) for k in L})
