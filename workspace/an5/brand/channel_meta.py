import json
D={
'en':"""What if it happened to you?

Simulatium makes cinematic "what if" films where the story happens to you. Wake up 20,000 years in the past. Stop time. Watch Earth stop spinning. Every film drops you into the impossible, and the clock on your wrist counts how long you'd really last.

Every film is built on real science, with sources in each description, and brought to life with original animation, music and sound. Narrated by Isla.

Watch in your language: English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 and العربية (tap ⚙ → Audio track).

New films regularly. Tell us in the comments: what should happen to you next?""",
'es':"""¿Y si te pasara a ti?

Simulatium crea películas cinematográficas de "¿qué pasaría si…?" en las que la historia te ocurre a ti. Despierta hace 20.000 años. Detén el tiempo. Mira cómo la Tierra deja de girar. Cada película te lanza a lo imposible, y el reloj de tu muñeca cuenta cuánto aguantarías de verdad.

Cada película se basa en ciencia real, con fuentes en cada descripción, y cobra vida con animación, música y sonido originales. Narrado por Isla.

Míralo en tu idioma: English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 y العربية (toca ⚙ → Pista de audio).

Nuevas películas con regularidad. Cuéntanos en los comentarios: ¿qué debería pasarte ahora?""",
'pt':"""E se acontecesse com você?

O Simulatium faz filmes cinematográficos de "e se…?" em que a história acontece com você. Acorde há 20 mil anos. Pare o tempo. Veja a Terra parar de girar. Cada filme te joga no impossível, e o relógio no seu pulso conta quanto tempo você aguentaria de verdade.

Cada filme se baseia em ciência real, com fontes em cada descrição, e ganha vida com animação, música e som originais. Narração de Isla.

Assista no seu idioma: English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 e العربية (toque em ⚙ → Faixa de áudio).

Novos filmes com frequência. Conta pra gente nos comentários: o que deveria acontecer com você agora?""",
'hi':"""क्या होगा अगर यह आपके साथ हो?

Simulatium "क्या होगा अगर…" वाली सिनेमाई फ़िल्में बनाता है, जिनमें कहानी आपके साथ घटती है। 20,000 साल पहले जागिए। समय रोक दीजिए। धरती को घूमना बंद करते देखिए। हर फ़िल्म आपको नामुमकिन हालात में ले जाती है, और आपकी कलाई की घड़ी गिनती है कि आप सच में कितनी देर टिक पाते।

हर फ़िल्म असली विज्ञान पर बनी है, हर विवरण में स्रोत दिए गए हैं, और मौलिक एनिमेशन, संगीत और ध्वनि से जीवंत की गई है। कथावाचक: Isla।

अपनी भाषा में देखें: English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 और العربية (⚙ → ऑडियो ट्रैक दबाएँ)।

नई फ़िल्में नियमित रूप से। कमेंट में बताइए: अब आपके साथ क्या होना चाहिए?""",
'fr':"""Et si ça vous arrivait ?

Simulatium réalise des films « et si… ? » cinématographiques où l'histoire vous arrive à vous. Réveillez-vous il y a 20 000 ans. Arrêtez le temps. Regardez la Terre cesser de tourner. Chaque film vous plonge dans l'impossible, et la montre à votre poignet compte combien de temps vous tiendriez vraiment.

Chaque film repose sur de la vraie science, avec les sources dans chaque description, et prend vie grâce à une animation, une musique et un son originaux. Narration : Isla.

Regardez dans votre langue : English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 et العربية (touchez ⚙ → Piste audio).

De nouveaux films régulièrement. Dites-nous en commentaire : que devrait-il vous arriver ensuite ?""",
'de':"""Was wäre, wenn es dir passiert?

Simulatium macht filmische „Was wäre, wenn…?“-Filme, in denen die Geschichte dir passiert. Wach 20.000 Jahre in der Vergangenheit auf. Halte die Zeit an. Sieh zu, wie die Erde aufhört, sich zu drehen. Jeder Film wirft dich ins Unmögliche, und die Uhr an deinem Handgelenk zählt, wie lange du wirklich durchhalten würdest.

Jeder Film beruht auf echter Wissenschaft, mit Quellen in jeder Beschreibung, und wird mit eigener Animation, Musik und Sounddesign zum Leben erweckt. Erzählt von Isla.

Schau in deiner Sprache: English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 und العربية (tippe auf ⚙ → Audiospur).

Regelmäßig neue Filme. Schreib's in die Kommentare: Was soll dir als Nächstes passieren?""",
'id':"""Bagaimana jika itu terjadi padamu?

Simulatium membuat film sinematik "bagaimana jika" yang ceritanya terjadi padamu. Bangun 20.000 tahun di masa lalu. Hentikan waktu. Saksikan Bumi berhenti berputar. Setiap film membawamu ke hal yang mustahil, dan jam di pergelangan tanganmu menghitung berapa lama kamu benar-benar bisa bertahan.

Setiap film dibangun di atas sains nyata, dengan sumber di setiap deskripsi, dan dihidupkan dengan animasi, musik, dan suara orisinal. Dinarasikan oleh Isla.

Tonton dalam bahasamu: English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語, dan العربية (ketuk ⚙ → Trek audio).

Film baru secara rutin. Tulis di kolom komentar: apa yang harus terjadi padamu selanjutnya?""",
'ja':"""もしも、それがあなたに起きたら？

Simulatium は、物語があなた自身に起きる、映画のような「もしも」の作品をつくっています。2万年前に目覚める。時間を止める。地球が自転をやめるのを見届ける。どの作品もあなたを不可能な世界へ連れていき、手首の時計が、本当にどれだけ生き延びられるかを刻みます。

すべての作品は本物の科学に基づき、出典は各説明欄に記載。オリジナルのアニメーション、音楽、サウンドで描きます。ナレーションは Isla。

あなたの言語で：English、Español、Português、हिन्दी、Français、Deutsch、Bahasa Indonesia、日本語、العربية（⚙ → 音声トラック）。

新作を定期的に公開。次はあなたに何が起きるべき？コメントで教えてください。""",
'ar':"""ماذا لو حدث ذلك لك أنت؟

يصنع Simulatium أفلامًا سينمائية من نوع "ماذا لو" تحدث فيها القصة لك أنت. استيقظ قبل 20 ألف عام. أوقف الزمن. شاهد الأرض تتوقف عن الدوران. كل فيلم يأخذك إلى المستحيل، وساعة معصمك تحسب كم ستصمد حقًا.

كل فيلم مبني على علم حقيقي، مع المصادر في كل وصف، ويُقدَّم برسوم متحركة وموسيقى وصوت أصلية. بصوت الراوية Isla.

شاهد بلغتك: English وEspañol وPortuguês وहिन्दी وFrançais وDeutsch وBahasa Indonesia و日本語 والعربية (اضغط ⚙ ← المسار الصوتي).

أفلام جديدة باستمرار. أخبرنا في التعليقات: ماذا يجب أن يحدث لك بعد ذلك؟""",
}
KEYMAP={'en':'en_US','es':'es_ES','pt':'pt_BR','hi':'hi_IN','fr':'fr_FR','de':'de_DE','id':'id_ID','ja':'ja_JP','ar':'ar_EG'}
kw='"what if" "what if you" "what if scenarios" simulation "science documentary" "animated documentary" "ice age" "stop time" "what if you could stop time" survival "science explained" physics "nature documentary" prehistoric "real science" animation simulatium "hypothetical questions" "survival simulation" "cinematic animation"'
for k,v in D.items(): assert len(v)<=1000,(k,len(v))
body={"id":"UCQt3QAtXAI78UsF8o2HtvJw",
 "brandingSettings":{"channel":{"title":"Simulatium","description":D['en'],"keywords":kw,"defaultLanguage":"en","country":"AE"}},
 "localizations":{KEYMAP[k]:{"title":"Simulatium","description":v} for k,v in D.items()}}
print(len(kw))
json.dump(body,open('channel_body.json','w'),ensure_ascii=False)
