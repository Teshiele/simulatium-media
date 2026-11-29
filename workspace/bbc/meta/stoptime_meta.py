import json
CH = ['00:00','00:26','01:03','02:13','03:12','04:12','05:19','06:19','07:15']
L = {
'en': dict(t="What If You Could Stop Time?",
 intro="What if you snapped your fingers and the whole world stopped, except you? We ran the numbers on the greatest superpower in history.\n\nWith real physics, it goes wrong fast: frozen light means you're blind, frozen air means no sound and no air pressure, and you'd pass out in about 10 to 15 seconds. So we cheat like the films do, and work out what you'd actually do with it: never be late, walk around the equator in 'zero seconds' (about 8,000 hours), and what happens to a bullet you move. Then the catch: stop time for 4 hours a day and in 50 years you're 8 years older than your twin. The twist: time already runs at different speeds, and your phone's map depends on it.",
 ch=['Cold open','The rules','Real physics','Movie rules','What you would do','When time restarts','What it costs your body','The twist','Verdict'],
 src="Sources: NASA and FAA guidance on time of useful consciousness in vacuum (about 9–15 s) · NASA Twins Study and reporting on Scott Kelly's year on the ISS · GPS relativity correction (about 38 microseconds a day), as described by GPS.gov and physics education sources · speed of light 299,792 km/s · Earth's equator 40,075 km. Ageing and walking maths come from our own simple model.",
 cta="Tell us in the comments: what would you do first if you could stop time?",
 lang="Watch in your language: tap ⚙ → Audio track. Available in English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 and العربية.",
 tags="#WhatIf #Simulatium #StopTime"),
'es': dict(t="¿Y si pudieras detener el tiempo?",
 intro="¿Y si chasquearas los dedos y el mundo entero se detuviera, menos tú? Hicimos los cálculos del mayor superpoder de la historia.\n\nCon física real sale mal: luz congelada significa ceguera, aire congelado significa silencio y cero presión, y te desmayarías en unos 10 a 15 segundos. Así que hacemos trampa como el cine y calculamos qué harías de verdad: no llegar tarde nunca, rodear el ecuador en «cero segundos» (unas 8.000 horas) y qué pasa con una bala que mueves. El precio: detén el tiempo 4 horas al día y en 50 años tendrás 8 años más que tu gemelo.",
 ch=['Introducción','Las reglas','Física real','Reglas de película','Qué harías','Cuando el tiempo vuelve','Lo que le cuesta a tu cuerpo','El giro','Veredicto'],
 src="Fuentes: NASA y FAA (conciencia útil en vacío) · Estudio de gemelos de la NASA (Scott Kelly) · corrección relativista del GPS (≈38 µs/día) · velocidad de la luz · ecuador terrestre.",
 cta="Cuéntanos en los comentarios: ¿qué harías primero si pudieras detener el tiempo?",
 lang="Escúchalo en tu idioma: toca ⚙ → Pista de audio. Voces generadas por IA.", tags="#QuéPasaríaSi #Simulatium #DetenerElTiempo"),
'pt': dict(t="E se você pudesse parar o tempo?",
 intro="E se você estalasse os dedos e o mundo inteiro parasse, menos você? Fizemos as contas do maior superpoder da história.\n\nCom física de verdade dá errado rápido: luz congelada é cegueira, ar congelado é silêncio e pressão zero, e você desmaiaria em cerca de 10 a 15 segundos. Então trapaceamos como os filmes e calculamos o que você faria de verdade: nunca se atrasar, dar a volta no equador em \"zero segundos\" (cerca de 8.000 horas) e o que acontece com uma bala que você move. O preço: pare o tempo 4 horas por dia e em 50 anos você estará 8 anos mais velho que seu gêmeo.",
 ch=['Abertura','As regras','Física de verdade','Regras de filme','O que você faria','Quando o tempo volta','O custo para o corpo','A virada','Veredito'],
 src="Fontes: NASA e FAA (consciência útil no vácuo) · Estudo dos Gêmeos da NASA (Scott Kelly) · correção relativística do GPS (≈38 µs/dia) · velocidade da luz · equador terrestre.",
 cta="Conta pra gente nos comentários: o que você faria primeiro se pudesse parar o tempo?",
 lang="Assista no seu idioma: toque em ⚙ → Faixa de áudio. Vozes geradas por IA.", tags="#ESe #Simulatium #PararOTempo"),
'hi': dict(t="अगर आप समय रोक सकें तो?",
 intro="अगर आप चुटकी बजाएँ और आपके सिवा पूरी दुनिया रुक जाए? हमने इतिहास की सबसे बड़ी सुपरपावर का हिसाब लगाया।\n\nअसली फ़िज़िक्स में मामला जल्दी बिगड़ता है: जमी रोशनी यानी अंधापन, जमी हवा यानी सन्नाटा और ज़ीरो दबाव, और आप करीब 10 से 15 सेकंड में बेहोश। तो हम फ़िल्मों की तरह चीटिंग करते हैं और हिसाब लगाते हैं कि आप असल में क्या करेंगे: कभी लेट नहीं, 'शून्य सेकंड' में भूमध्य रेखा का चक्कर (करीब 8,000 घंटे), और हटाई गई गोली का क्या होता है। कीमत: रोज़ 4 घंटे समय रोकिए, और 50 साल में आप अपने जुड़वाँ से 8 साल बड़े होंगे।",
 ch=['शुरुआत','नियम','असली फ़िज़िक्स','फ़िल्मी नियम','आप क्या करेंगे','जब समय फिर चले','शरीर की कीमत','ट्विस्ट','फ़ैसला'],
 src="स्रोत: NASA और FAA (वैक्यूम में होश का समय) · NASA ट्विन्स स्टडी (स्कॉट केली) · GPS रिलेटिविटी करेक्शन (≈38 µs/दिन) · प्रकाश की गति · भूमध्य रेखा।",
 cta="कमेंट्स में बताइए: अगर आप समय रोक सकें तो सबसे पहले क्या करेंगे?",
 lang="अपनी भाषा में देखें: ⚙ → ऑडियो ट्रैक। आवाज़ें AI से बनी हैं।", tags="#क्याहोगाअगर #Simulatium #समयरोको"),
'fr': dict(t="Et si tu pouvais arrêter le temps ?",
 intro="Et si tu claquais des doigts et que le monde entier s'arrêtait, sauf toi ? On a fait les calculs du plus grand superpouvoir de l'histoire.\n\nAvec la vraie physique, ça tourne mal : lumière figée, tu es aveugle ; air figé, plus de son ni de pression, et tu t'évanouis en 10 à 15 secondes. Alors on triche comme au cinéma et on calcule ce que tu ferais vraiment : ne jamais être en retard, faire le tour de l'équateur en « zéro seconde » (environ 8 000 heures), et ce qui arrive à une balle que tu déplaces. Le prix : arrête le temps 4 heures par jour et dans 50 ans tu auras 8 ans de plus que ton jumeau.",
 ch=['Introduction','Les règles','La vraie physique','Les règles du cinéma','Ce que tu ferais','Quand le temps repart','Ce que ça coûte à ton corps','Le rebondissement','Verdict'],
 src="Sources : NASA et FAA (temps de conscience utile dans le vide) · étude des jumeaux de la NASA (Scott Kelly) · correction relativiste du GPS (≈38 µs/jour) · vitesse de la lumière · équateur terrestre.",
 cta="Dis-nous en commentaire : que ferais-tu en premier si tu pouvais arrêter le temps ?",
 lang="Regarde dans ta langue : ⚙ → Piste audio. Voix générées par IA.", tags="#EtSi #Simulatium #ArrêterLeTemps"),
'de': dict(t="Was wäre, wenn du die Zeit anhalten könntest?",
 intro="Was wäre, wenn du schnippst und die ganze Welt stehen bleibt, außer dir? Wir haben die größte Superkraft der Geschichte durchgerechnet.\n\nMit echter Physik geht es schnell schief: eingefrorenes Licht heißt blind, eingefrorene Luft heißt kein Schall und kein Luftdruck, und nach etwa 10 bis 15 Sekunden bist du bewusstlos. Also schummeln wir wie im Film und rechnen aus, was du wirklich tun würdest: nie mehr zu spät, in „null Sekunden“ um den Äquator (etwa 8.000 Stunden) und was mit einer verschobenen Kugel passiert. Der Haken: 4 Stunden am Tag, und nach 50 Jahren bist du 8 Jahre älter als dein Zwilling.",
 ch=['Intro','Die Regeln','Echte Physik','Filmregeln','Was du tun würdest','Wenn die Zeit weiterläuft','Was es deinen Körper kostet','Die Wendung','Urteil'],
 src="Quellen: NASA und FAA (Zeit nutzbaren Bewusstseins im Vakuum) · NASA-Zwillingsstudie (Scott Kelly) · relativistische GPS-Korrektur (≈38 µs/Tag) · Lichtgeschwindigkeit · Erdäquator.",
 cta="Schreib in die Kommentare: Was würdest du zuerst tun, wenn du die Zeit anhalten könntest?",
 lang="In deiner Sprache: ⚙ → Audiospur. KI-generierte Stimmen.", tags="#WasWäreWenn #Simulatium #ZeitAnhalten"),
'id': dict(t="Bagaimana Jika Kamu Bisa Menghentikan Waktu?",
 intro="Bagaimana jika kamu menjentikkan jari dan seluruh dunia berhenti, kecuali kamu? Kami menghitung kekuatan super terhebat dalam sejarah.\n\nDengan fisika sungguhan, semuanya cepat berantakan: cahaya beku berarti buta, udara beku berarti hening dan tanpa tekanan, dan kamu pingsan dalam sekitar 10 sampai 15 detik. Jadi kami curang seperti film dan menghitung apa yang benar-benar kamu lakukan: tidak pernah telat, keliling khatulistiwa dalam \"nol detik\" (sekitar 8.000 jam), dan apa yang terjadi pada peluru yang kamu pindahkan. Harganya: hentikan waktu 4 jam sehari dan dalam 50 tahun kamu 8 tahun lebih tua dari kembaranmu.",
 ch=['Pembuka','Aturan','Fisika sungguhan','Aturan film','Yang akan kamu lakukan','Saat waktu berjalan lagi','Harga bagi tubuhmu','Kejutan','Putusan'],
 src="Sumber: NASA dan FAA (waktu kesadaran di ruang hampa) · Studi Kembar NASA (Scott Kelly) · koreksi relativitas GPS (≈38 µs/hari) · kecepatan cahaya · khatulistiwa Bumi.",
 cta="Tulis di komentar: apa yang pertama kali kamu lakukan kalau bisa menghentikan waktu?",
 lang="Tonton dalam bahasamu: ketuk ⚙ → Trek audio. Suara dibuat dengan AI.", tags="#BagaimanaJika #Simulatium #HentikanWaktu"),
'ja': dict(t="もしも時間を止められたら？",
 intro="指を鳴らしたら、自分以外の世界がまるごと止まったら？ 史上最強の超能力を計算してみた。\n\n本物の物理ではすぐにピンチ：光が止まれば何も見えず、空気が止まれば音も気圧もなくなり、約10〜15秒で気を失う。そこで映画みたいにズルをして、実際に何ができるかを計算：もう遅刻しない、赤道一周を「0秒」で（約8000時間）、動かした銃弾はどうなる？ そして代償：毎日4時間止めれば、50年後には双子より8歳年上に。",
 ch=['オープニング','ルール','本物の物理','映画のルール','何をする？','時間が戻るとき','体への代償','どんでん返し','最終判定'],
 src="出典：NASA・FAA（真空での有効意識時間）・NASA双子研究（スコット・ケリー）・GPSの相対論補正（1日約38マイクロ秒）・光速・地球の赤道",
 cta="コメントで教えて：時間を止められたら、まず何をする？",
 lang="自分の言語で見る：⚙ → 音声トラック。音声はAIで生成しています。", tags="#もしも #Simulatium #時間停止"),
'ar': dict(t="ماذا لو استطعت إيقاف الزمن؟",
 intro="ماذا لو طقطقت بأصابعك فتوقف العالم كله، إلا أنت؟ حسبنا أعظم قوة خارقة في التاريخ.\n\nمع الفيزياء الحقيقية تسوء الأمور بسرعة: الضوء المتجمد يعني العمى، والهواء المتجمد يعني لا صوت ولا ضغط، وستفقد وعيك خلال نحو 10 إلى 15 ثانية. لذا نغش كما تفعل الأفلام ونحسب ما ستفعله فعلًا: لن تتأخر أبدًا، ستدور حول خط الاستواء في \"صفر ثانية\" (نحو 8,000 ساعة)، وماذا يحدث لرصاصة تحركها. والثمن: أوقف الزمن 4 ساعات يوميًا، وبعد 50 سنة ستكون أكبر من توأمك بـ8 سنوات.",
 ch=['البداية','القواعد','الفيزياء الحقيقية','قواعد الأفلام','ماذا ستفعل','عندما يعود الزمن','الثمن على جسدك','المفاجأة','الحكم'],
 src="المصادر: ناسا وإدارة الطيران الفيدرالية (زمن الوعي في الفراغ) · دراسة التوأم في ناسا (سكوت كيلي) · تصحيح النسبية في GPS (نحو 38 ميكروثانية يوميًا) · سرعة الضوء · خط الاستواء.",
 cta="أخبرنا في التعليقات: ماذا ستفعل أولًا لو استطعت إيقاف الزمن؟",
 lang="شاهد بلغتك: اضغط ⚙ ← المسار الصوتي. الأصوات مولّدة بالذكاء الاصطناعي.", tags="#ماذا_لو #Simulatium #إيقاف_الزمن"),
}
TAGS = ["what if you could stop time","stop time","what if time stopped","if time stopped","time stop","what happens if time stops","freeze time","time dilation","what if","simulatium","simulatum"]
NAMES = dict(en='English (primary)',es='Español',pt='Português (Brasil)',hi='हिन्दी',fr='Français',de='Deutsch',id='Bahasa Indonesia',ja='日本語',ar='العربية')
def desc(k):
    d=L[k]; sep='\n' if k=='en' else ' · '
    chap = sep.join(f'{t} {n}' for t,n in zip(CH,d['ch']))
    return f"{d['intro']}\n\n{chap}\n\n{d['src']}\n\n{d['cta']}\n\n{d['lang']}\n\n{d['tags']}"
if __name__=='__main__':
    out=['# Simulatium: What If You Could Stop Time? (upload metadata)\n','Launch slate #3 (Tier A ≈396k searches/month, Gate 2 passed). Playlist: All Simulations + What If… Your Body.','Settings: Education · Not made for kids · Altered or synthetic content: Yes (AI voices) · Language: English.\n']
    for k in L:
        out+= [f'### {NAMES[k]}', f'**Title:** {L[k]["t"]}\n', '**Description:**', desc(k), '']
        if k=='en': out+=['**Tags:** '+', '.join(TAGS),'']
    open('/home/claude/bbc/rts/out/final/Simulatium_stoptime_metadata.md','w').write('\n'.join(out))
    loc={k:{'title':L[k]['t'],'description':desc(k)} for k in L}
    json.dump(dict(loc=loc,tags=TAGS,title=L['en']['t'],desc=desc('en')),open('/home/claude/bbc/meta/stoptime.json','w'),ensure_ascii=False)
    print({k:(len(L[k]['t']),len(desc(k))) for k in L})
