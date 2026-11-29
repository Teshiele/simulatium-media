import json
LINK = {'en': "Full simulation: 'What If You Woke Up 20,000 Years Ago?' on Simulatium.",
        'es': "Simulación completa: «¿Y si despertaras hace 20.000 años?» en Simulatium.",
        'pt': "Simulação completa: \"E se você acordasse 20.000 anos atrás?\" no Simulatium.",
        'hi': "पूरा सिमुलेशन: 'अगर आप 20,000 साल पहले जाग जाएँ तो?' Simulatium पर।",
        'fr': "Simulation complète : « Et si tu te réveillais il y a 20 000 ans ? » sur Simulatium.",
        'de': "Ganze Simulation: „Was wäre, wenn du vor 20.000 Jahren aufwachst?“ auf Simulatium.",
        'id': "Simulasi lengkap: \"Bagaimana Jika Kamu Bangun 20.000 Tahun yang Lalu?\" di Simulatium.",
        'ja': "フル版：「もしも2万年前に目覚めたら？」はシミュラティウムで。",
        'ar': "المحاكاة الكاملة: «ماذا لو استيقظت قبل 20,000 عام؟» على سيميولاتيوم."}
HASH = {'en': '#whatif #iceage #survival #shorts', 'es': '#quépasaríasi #edaddehielo #shorts', 'pt': '#ese #eradogelo #shorts',
        'hi': '#क्याहोगाअगर #हिमयुग #shorts', 'fr': '#etsi #èreglaciaire #shorts', 'de': '#waswärewenn #eiszeit #shorts',
        'id': '#bagaimanajika #zamanes #shorts', 'ja': '#もしも #氷河期 #shorts', 'ar': '#ماذا_لو #العصر_الجليدي #shorts'}
S = {
 'lion': {
  'en': ("A Cave Lion Is Staring at You. Don't Run. #whatif", "You're in your pyjamas, 20,000 years ago, and the biggest lion that ever lived is staring at you. Every instinct says run. Would you?"),
  'es': ("Un león de las cavernas te mira. No corras. #quépasaríasi", "Estás en pijama, hace 20.000 años, y el león más grande que ha existido te mira fijamente. Tu instinto dice: corre. ¿Lo harías?"),
  'pt': ("Um leão-das-cavernas está te encarando. Não corra. #ese", "Você está de pijama, 20.000 anos atrás, e o maior leão que já existiu está te encarando. O instinto manda correr. Você correria?"),
  'hi': ("एक गुफा शेर आपको घूर रहा है। भागना मत। #क्याहोगाअगर", "आप पजामे में हैं, 20,000 साल पहले, और अब तक का सबसे बड़ा शेर आपको घूर रहा है। दिमाग़ कहता है भागो। आप क्या करेंगे?"),
  'fr': ("Un lion des cavernes te fixe. Ne cours pas. #etsi", "Tu es en pyjama, il y a 20 000 ans, et le plus grand lion ayant jamais existé te fixe. Ton instinct dit : cours. Tu le ferais ?"),
  'de': ("Ein Höhlenlöwe starrt dich an. Lauf nicht weg. #waswärewenn", "Du stehst im Schlafanzug da, vor 20.000 Jahren, und der größte Löwe, den es je gab, starrt dich an. Dein Instinkt sagt: Lauf. Würdest du?"),
  'id': ("Singa Gua Menatapmu. Jangan Lari. #bagaimanajika", "Kamu memakai piyama, 20.000 tahun yang lalu, dan singa terbesar yang pernah ada menatapmu. Nalurimu bilang lari. Apa kamu akan lari?"),
  'ja': ("ホラアナライオンがあなたを見ている。逃げるな。#もしも", "2万年前、パジャマ姿のあなたを史上最大のライオンが見つめている。本能は「逃げろ」と叫ぶ。あなたならどうする？"),
  'ar': ("أسد الكهوف يحدّق فيك. لا تهرب. #ماذا_لو", "أنت بملابس النوم قبل 20,000 عام، وأكبر أسد عاش على الإطلاق يحدّق فيك. غريزتك تقول: اهرب. هل ستفعل؟")},
 'wake': {
  'en': ("You Fall Asleep… and Wake Up 20,000 Years Ago #whatif", "−20 °C, in your pyjamas, at the peak of the Ice Age. Minute three, and your body has already made a decision without you."),
  'es': ("Te duermes… y despiertas hace 20.000 años #quépasaríasi", "−20 °C, en pijama, en plena Edad de Hielo. Minuto tres, y tu cuerpo ya ha decidido sin ti."),
  'pt': ("Você dorme… e acorda 20.000 anos atrás #ese", "−20 °C, de pijama, no auge da Era do Gelo. Minuto três, e seu corpo já decidiu sem você."),
  'hi': ("आप सोते हैं… और 20,000 साल पहले जाग जाते हैं #क्याहोगाअगर", "−20 °C, पजामे में, हिमयुग के चरम पर। तीसरा मिनट, और आपके शरीर ने आपके बिना फ़ैसला कर लिया है।"),
  'fr': ("Tu t'endors… et tu te réveilles il y a 20 000 ans #etsi", "−20 °C, en pyjama, au cœur de l'ère glaciaire. Minute trois, et ton corps a déjà décidé sans toi."),
  'de': ("Du schläfst ein… und wachst vor 20.000 Jahren auf #waswärewenn", "−20 °C, im Schlafanzug, mitten in der Eiszeit. Minute drei, und dein Körper hat schon ohne dich entschieden."),
  'id': ("Kamu Tertidur… dan Bangun 20.000 Tahun yang Lalu #bagaimanajika", "−20 °C, memakai piyama, di puncak Zaman Es. Menit ketiga, dan tubuhmu sudah memutuskan sesuatu tanpamu."),
  'ja': ("眠りに落ちて…目覚めたら2万年前 #もしも", "−20 °C、パジャマ姿、氷河期の真っただ中。3分経過、体はもうあなた抜きで決断した。"),
  'ar': ("تغفو… وتستيقظ قبل 20,000 عام #ماذا_لو", "−20 درجة، بملابس النوم، في ذروة العصر الجليدي. الدقيقة الثالثة، وجسمك اتخذ قرارًا من دونك.")},
 'ancestor': {
  'en': ("Survive 20,000 Years Ago and You Become Everyone's Ancestor #whatif", "In 2004, scientists did the maths: go back far enough and every human then is the ancestor of nobody alive today, or of everybody. Including you."),
  'es': ("Sobrevive hace 20.000 años y serás antepasado de todos #quépasaríasi", "En 2004, unos científicos hicieron los cálculos: si retrocedes lo suficiente, cada humano de entonces es antepasado de nadie vivo hoy… o de todos. Incluido tú."),
  'pt': ("Sobreviva há 20.000 anos e vire ancestral de todo mundo #ese", "Em 2004, cientistas fizeram as contas: volte o suficiente e cada humano da época é ancestral de ninguém vivo hoje… ou de todo mundo. Inclusive você."),
  'hi': ("20,000 साल पहले बच गए तो आप सबके पूर्वज बन जाएँगे #क्याहोगाअगर", "2004 में वैज्ञानिकों ने हिसाब लगाया: काफ़ी पीछे जाएँ तो उस समय का हर इंसान या तो आज किसी का पूर्वज नहीं… या सबका। आपका भी।"),
  'fr': ("Survis il y a 20 000 ans et deviens l'ancêtre de tout le monde #etsi", "En 2004, des scientifiques ont fait le calcul : remonte assez loin et chaque humain de l'époque est l'ancêtre de personne aujourd'hui… ou de tout le monde. Y compris toi."),
  'de': ("Überlebe vor 20.000 Jahren und werde zum Vorfahren aller #waswärewenn", "2004 haben Forscher es berechnet: Geh weit genug zurück, und jeder Mensch damals ist Vorfahre von niemandem heute… oder von allen. Auch von dir."),
  'id': ("Bertahan 20.000 Tahun Lalu dan Jadi Leluhur Semua Orang #bagaimanajika", "Pada 2004, ilmuwan menghitungnya: mundur cukup jauh dan setiap manusia saat itu adalah leluhur dari tak seorang pun hari ini… atau dari semua orang. Termasuk kamu."),
  'ja': ("2万年前を生き延びれば、全人類の祖先になる #もしも", "2004年、科学者たちが計算した。十分に遡れば、当時の人は誰の祖先でもないか…全員の祖先か。あなた自身も含めて。"),
  'ar': ("انجُ قبل 20,000 عام وستصبح جدًّا للجميع #ماذا_لو", "في 2004 حسبها العلماء: ارجع بما يكفي وكل إنسان آنذاك إما ليس جدًّا لأحد اليوم… أو جدٌّ للجميع. بما فيهم أنت.")},
 'night': {
  'en': ("Could You Survive Your First Ice Age Night? #whatif", "No fire. −30 °C. In your pyjamas. An hour of spinning a stick, two blisters, one thread of smoke… and nothing. Here's what actually keeps you alive."),
  'es': ("¿Sobrevivirías tu primera noche en la Edad de Hielo? #quépasaríasi", "Sin fuego. −30 °C. En pijama. Una hora girando un palo, dos ampollas, un hilo de humo… y nada. Esto es lo que de verdad te mantiene vivo."),
  'pt': ("Você sobreviveria à primeira noite na Era do Gelo? #ese", "Sem fogo. −30 °C. De pijama. Uma hora girando um graveto, duas bolhas, um fio de fumaça… e nada. Veja o que realmente te mantém vivo."),
  'hi': ("क्या आप हिमयुग की पहली रात बच पाते? #क्याहोगाअगर", "न आग। −30 °C। पजामे में। एक घंटा छड़ी घुमाना, दो छाले, धुएँ की एक लकीर… और कुछ नहीं। असल में आपको ज़िंदा क्या रखता है, देखिए।"),
  'fr': ("Survivrais-tu à ta première nuit à l'ère glaciaire ? #etsi", "Pas de feu. −30 °C. En pyjama. Une heure à faire tourner un bâton, deux ampoules, un filet de fumée… et rien. Voici ce qui te garde vraiment en vie."),
  'de': ("Würdest du deine erste Eiszeitnacht überleben? #waswärewenn", "Kein Feuer. −30 °C. Im Schlafanzug. Eine Stunde Quirlen, zwei Blasen, ein Rauchfaden… und nichts. So bleibst du wirklich am Leben."),
  'id': ("Bisakah Kamu Bertahan di Malam Pertama Zaman Es? #bagaimanajika", "Tanpa api. −30 °C. Memakai piyama. Sejam memutar tongkat, dua lecet, seutas asap… dan tak ada apa-apa. Ini yang benar-benar membuatmu bertahan."),
  'ja': ("氷河期の最初の夜を越えられる？ #もしも", "火はない。−30 °C。パジャマ姿。棒を1時間回して、水ぶくれ二つ、細い煙ひとすじ…そして何もなし。本当にあなたを生かすものとは。"),
  'ar': ("هل ستنجو من ليلتك الأولى في العصر الجليدي؟ #ماذا_لو", "بلا نار. −30 درجة. بملابس النوم. ساعة من تدوير عود، وفقاعتان، وخيط دخان… ثم لا شيء. إليك ما يبقيك حيًا فعلًا.")},
}
out = {}
for k, d in S.items():
    out[k] = {'file': f'/home/claude/an5/shorts/out/Simulatium_Short_{k}.mp4',
              'loc': {l: {'title': t, 'description': f"{ds}\n\n{LINK[l]}\n\n{HASH[l]}"} for l, (t, ds) in d.items()},
              'tags': ['what if', 'ice age', 'survival', '20000 years ago', 'cave lion', 'prehistoric', 'simulation', 'simulatium', 'shorts']}
    for l, (t, _) in d.items(): assert len(t) <= 100, (k, l, len(t))
json.dump(out, open('/home/claude/bbc/meta/ep1_shorts.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['loc']) for k, v in out.items()})
