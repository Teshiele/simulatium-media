import json
M = json.load(open('/home/claude/an5/ep4/meta/ep4.json'))['loc']
LINKW = {'en': 'Full simulation', 'es': 'Simulación completa', 'pt': 'Simulação completa', 'hi': 'पूरा सिमुलेशन', 'fr': 'Simulation complète',
         'de': 'Ganze Simulation', 'id': 'Simulasi lengkap', 'ja': 'フル版', 'ar': 'المحاكاة الكاملة'}
LINK = {l: (f"{LINKW[l]} : « {M[l]['title']} » — Simulatium." if l == 'fr' else f"{LINKW[l]}: „{M[l]['title']}“ — Simulatium." if l == 'de' else f"{LINKW[l]}: «{M[l]['title']}» — Simulatium.") if l not in ('en', 'ja') else (f"Full simulation: '{M['en']['title']}' on Simulatium." if l == 'en' else f"フル版：「{M['ja']['title']}」はシミュラティウムで。") for l in LINKW}
TAGL = {'en': '#whatif #shorts', 'es': '#quépasaríasi #shorts', 'pt': '#ese #shorts', 'hi': '#क्याहोगाअगर #shorts', 'fr': '#etsi #shorts',
        'de': '#waswärewenn #shorts', 'id': '#bagaimanajika #shorts', 'ja': '#もしも #shorts', 'ar': '#ماذا_لو #shorts'}
S = {
 'pangaea': ('hGAC9-7tSBQ', {
  'en': ("Out Here, You Have Hours. 250 Million Years From Now. #whatif", "250 million years from now, every continent has crashed back together into Pangaea Ultima. The air gets so hot and humid that sweat can't cool you anymore. How long would you last?", '#pangaeaultima #futureearth'),
  'es': ("Aquí te quedan horas. Dentro de 250 millones de años. #quépasaríasi", "Dentro de 250 millones de años, todos los continentes vuelven a chocar y forman Pangea Última. El aire es tan caliente y húmedo que el sudor ya no te enfría. ¿Cuánto durarías?", '#pangeaultima #futurodelatierra'),
  'pt': ("Aqui você tem horas. Daqui a 250 milhões de anos. #ese", "Daqui a 250 milhões de anos, todos os continentes voltam a se juntar na Pangeia Última. O ar fica tão quente e úmido que o suor não te resfria mais. Quanto tempo você duraria?", '#pangeiaultima #futurodaterra'),
  'hi': ("यहाँ आपके पास कुछ घंटे हैं। 25 करोड़ साल बाद। #क्याहोगाअगर", "25 करोड़ साल बाद सारे महाद्वीप फिर से टकराकर पैंजिया अल्टिमा बना लेते हैं। हवा इतनी गर्म और नम है कि पसीना भी आपको ठंडा नहीं कर पाता। आप कितनी देर टिकेंगे?", '#पैंजियाअल्टिमा #धरतीकाभविष्य'),
  'fr': ("Ici, il te reste quelques heures. Dans 250 millions d'années. #etsi", "Dans 250 millions d'années, tous les continents se sont à nouveau soudés en Pangée Ultime. L'air est si chaud et humide que la sueur ne te refroidit plus. Combien de temps tiendrais-tu ?", '#pangéeultime #futurdelaterre'),
  'de': ("Hier hast du nur Stunden. In 250 Millionen Jahren. #waswärewenn", "In 250 Millionen Jahren sind alle Kontinente wieder zu Pangaea Ultima verschmolzen. Die Luft ist so heiß und feucht, dass Schweiß dich nicht mehr kühlt. Wie lange würdest du durchhalten?", '#pangaeaultima #zukunftdererde'),
  'id': ("Di Sini, Waktumu Hanya Beberapa Jam. 250 Juta Tahun Lagi. #bagaimanajika", "250 juta tahun lagi, semua benua bertabrakan lagi menjadi Pangaea Ultima. Udaranya begitu panas dan lembap sampai keringat tak bisa lagi mendinginkanmu. Berapa lama kamu bertahan?", '#pangaeaultima #masadepanbumi'),
  'ja': ("ここでは数時間しかもたない。2億5000万年後。#もしも", "2億5000万年後、すべての大陸が再びぶつかり合い、パンゲア・ウルティマになる。空気は暑く湿りすぎて、汗をかいても体が冷えない。あなたはどれだけ生き延びられる？", '#パンゲアウルティマ #地球の未来'),
  'ar': ("هنا أمامك ساعات فقط. بعد 250 مليون سنة. #ماذا_لو", "بعد 250 مليون سنة تلتحم كل القارات من جديد في بانجيا ألتيما. الهواء حار ورطب إلى حد أن العرق لم يعد يبرّدك. كم ستصمد؟", '#بانجيا_ألتيما #مستقبل_الأرض')},
  ['what if', 'pangaea ultima', 'supercontinent', 'future earth', 'wet bulb temperature', 'extreme heat', 'survival', 'simulation', 'simulatium', 'shorts']),
 'oxygen': ('WEVKEdCNePQ', {
  'en': ("Take a Breath. It's Your Last Good One. #whatif", "About a billion years from now, the brightening Sun is expected to starve plants of carbon dioxide, and the plants make the oxygen. When they go, the air goes with them.", '#oxygen #futureearth'),
  'es': ("Respira hondo. Es tu último buen aliento. #quépasaríasi", "Dentro de unos mil millones de años, el Sol, cada vez más brillante, dejaría a las plantas sin dióxido de carbono, y las plantas fabrican el oxígeno. Cuando ellas se van, el aire se va con ellas.", '#oxígeno #futurodelatierra'),
  'pt': ("Respire fundo. É o seu último bom fôlego. #ese", "Daqui a cerca de um bilhão de anos, o Sol cada vez mais forte deve deixar as plantas sem dióxido de carbono, e são as plantas que fazem o oxigênio. Quando elas se vão, o ar vai junto.", '#oxigênio #futurodaterra'),
  'hi': ("गहरी साँस लीजिए। यही आपकी आख़िरी अच्छी साँस है। #क्याहोगाअगर", "लगभग एक अरब साल बाद, तेज़ होता सूरज पौधों से कार्बन डाइऑक्साइड छीन लेगा, और ऑक्सीजन पौधे ही बनाते हैं। जब वे जाते हैं, तो हवा भी साथ चली जाती है।", '#ऑक्सीजन #धरतीकाभविष्य'),
  'fr': ("Respire. C'est ta dernière bonne bouffée d'air. #etsi", "Dans environ un milliard d'années, le Soleil de plus en plus brillant devrait priver les plantes de dioxyde de carbone, et ce sont les plantes qui fabriquent l'oxygène. Quand elles disparaissent, l'air part avec elles.", '#oxygène #futurdelaterre'),
  'de': ("Atme tief ein. Es ist dein letzter guter Atemzug. #waswärewenn", "In etwa einer Milliarde Jahren dürfte die immer hellere Sonne den Pflanzen das Kohlendioxid entziehen, und Pflanzen machen den Sauerstoff. Wenn sie verschwinden, verschwindet die Luft mit ihnen.", '#sauerstoff #zukunftdererde'),
  'id': ("Tarik Napas. Itu Napas Bagus Terakhirmu. #bagaimanajika", "Sekitar satu miliar tahun lagi, Matahari yang makin terang diperkirakan membuat tumbuhan kehabisan karbon dioksida, padahal tumbuhanlah yang membuat oksigen. Saat mereka hilang, udara ikut hilang.", '#oksigen #masadepanbumi'),
  'ja': ("深呼吸して。それが最後のまともな一息。#もしも", "約10億年後、明るさを増す太陽が植物から二酸化炭素を奪うと考えられている。そして酸素を作っているのは植物だ。植物が消えれば、空気も消える。", '#酸素 #地球の未来'),
  'ar': ("خذ نفسًا عميقًا. إنه آخر نفس جيد لك. #ماذا_لو", "بعد نحو مليار سنة، يُتوقع أن تحرم الشمس المتزايدة السطوع النباتات من ثاني أكسيد الكربون، والنباتات هي التي تصنع الأكسجين. وحين تختفي، يختفي الهواء معها.", '#الأكسجين #مستقبل_الأرض')},
  ['what if', 'oxygen', 'future earth', 'sun getting brighter', 'end of plants', 'one billion years', 'survival', 'simulation', 'simulatium', 'shorts']),
 'family': ('ucUg1U-mJ6A', {
  'en': ("The Last Living Thing on Earth Is Family #whatif", "2.8 billion years from now, the oceans are gone. But deep underground, in one warm pool, the last life on Earth is still reading the same DNA code as you.", '#lastlife #futureearth'),
  'es': ("El último ser vivo de la Tierra es de tu familia #quépasaríasi", "Dentro de 2.800 millones de años, los océanos ya no existen. Pero bajo tierra, en un último charco cálido, la última vida de la Tierra sigue leyendo el mismo código de ADN que tú.", '#últimavida #futurodelatierra'),
  'pt': ("O último ser vivo da Terra é da família #ese", "Daqui a 2,8 bilhões de anos, os oceanos acabaram. Mas no fundo da terra, numa última poça quente, a última vida do planeta ainda lê o mesmo código de DNA que você.", '#últimavida #futurodaterra'),
  'hi': ("धरती का आख़िरी जीव आपका ही परिवार है #क्याहोगाअगर", "2.8 अरब साल बाद महासागर ख़त्म हो चुके हैं। लेकिन ज़मीन के बहुत नीचे, एक गर्म तालाब में, धरती का आख़िरी जीवन अब भी वही DNA कोड पढ़ रहा है जो आप पढ़ते हैं।", '#आख़िरीजीवन #धरतीकाभविष्य'),
  'fr': ("Le dernier être vivant sur Terre fait partie de la famille #etsi", "Dans 2,8 milliards d'années, les océans ont disparu. Mais sous terre, dans une dernière mare chaude, la dernière vie sur Terre lit toujours le même code ADN que toi.", '#dernièrevie #futurdelaterre'),
  'de': ("Das letzte Lebewesen der Erde gehört zur Familie #waswärewenn", "In 2,8 Milliarden Jahren sind die Ozeane verschwunden. Doch tief unter der Erde, in einem letzten warmen Tümpel, liest das letzte Leben der Erde noch denselben DNA-Code wie du.", '#letztesleben #zukunftdererde'),
  'id': ("Makhluk Hidup Terakhir di Bumi Adalah Keluarga #bagaimanajika", "2,8 miliar tahun lagi, lautan sudah lenyap. Tapi jauh di bawah tanah, di satu kolam hangat terakhir, kehidupan terakhir di Bumi masih membaca kode DNA yang sama denganmu.", '#kehidupanterakhir #masadepanbumi'),
  'ja': ("地球で最後の生き物は、あなたの家族 #もしも", "28億年後、海は消えている。それでも地下深くの温かい水たまりで、地球最後の生命は今もあなたと同じDNAの暗号を読んでいる。", '#最後の生命 #地球の未来'),
  'ar': ("آخر كائن حي على الأرض من عائلتك #ماذا_لو", "بعد 2.8 مليار سنة تختفي المحيطات. لكن في أعماق الأرض، في بركة دافئة أخيرة، ما زالت آخر حياة على الأرض تقرأ شفرة الحمض النووي نفسها التي تقرؤها أنت.", '#آخر_حياة #مستقبل_الأرض')},
  ['what if', 'last life on earth', 'microbes', 'dna', 'future earth', 'end of the oceans', 'astrobiology', 'simulation', 'simulatium', 'shorts']),
 'redgiant': ('LwHUc7Fq7Aw', {
  'en': ("The Sun Isn't a Coin Flip #whatif", "7.6 billion years from now, the Sun swells into a red giant thousands of times brighter than today. Andromeda might miss us. The Sun won't.", '#redgiant #sun'),
  'es': ("El Sol no es cara o cruz #quépasaríasi", "Dentro de 7.600 millones de años, el Sol se hincha hasta ser una gigante roja miles de veces más brillante que hoy. Andrómeda podría no alcanzarnos. El Sol, sí.", '#gigantroja #sol'),
  'pt': ("O Sol não é cara ou coroa #ese", "Daqui a 7,6 bilhões de anos, o Sol incha até virar uma gigante vermelha milhares de vezes mais brilhante que hoje. Andrômeda pode passar longe. O Sol, não.", '#gigantevermelha #sol'),
  'hi': ("सूरज सिक्का उछालना नहीं है #क्याहोगाअगर", "7.6 अरब साल बाद सूरज फूलकर एक लाल दानव बन जाता है, आज से हज़ारों गुना ज़्यादा चमकीला। एंड्रोमेडा शायद हमसे चूक जाए। सूरज नहीं चूकेगा।", '#लालदानवतारा #सूरज'),
  'fr': ("Le Soleil, ce n'est pas pile ou face #etsi", "Dans 7,6 milliards d'années, le Soleil enfle en géante rouge, des milliers de fois plus brillante qu'aujourd'hui. Andromède pourrait nous rater. Le Soleil, non.", '#géanterouge #soleil'),
  'de': ("Die Sonne ist kein Münzwurf #waswärewenn", "In 7,6 Milliarden Jahren bläht sich die Sonne zu einem Roten Riesen auf, tausendfach heller als heute. Andromeda verfehlt uns vielleicht. Die Sonne nicht.", '#roterriese #sonne'),
  'id': ("Matahari Bukan Lempar Koin #bagaimanajika", "7,6 miliar tahun lagi, Matahari membengkak menjadi raksasa merah ribuan kali lebih terang dari sekarang. Andromeda mungkin meleset dari kita. Matahari tidak.", '#raksasamerah #matahari'),
  'ja': ("太陽はコイントスじゃない #もしも", "76億年後、太陽は今の何千倍も明るい赤色巨星へと膨らむ。アンドロメダは外れるかもしれない。でも太陽は外れない。", '#赤色巨星 #太陽'),
  'ar': ("الشمس ليست رمية عملة #ماذا_لو", "بعد 7.6 مليار سنة تنتفخ الشمس لتصبح عملاقًا أحمر أسطع من اليوم بآلاف المرات. قد تخطئنا أندروميدا. أما الشمس فلن تخطئنا.", '#العملاق_الأحمر #الشمس')},
  ['what if', 'red giant', 'sun', 'end of the earth', 'andromeda collision', 'future of the sun', 'space', 'simulation', 'simulatium', 'shorts']),
}
LANG = {'pt': 'pt-BR'}
out = {}
for k, (vid, d, tags) in S.items():
    loc = {LANG.get(l, l): {'title': t, 'description': f"{ds}\n\n{LINK[l]}\n\n{TAGL[l]} {h}"} for l, (t, ds, h) in d.items()}
    for l, v in loc.items(): assert len(v['title']) <= 100, (k, l)
    assert len(', '.join(tags)) <= 480
    out[k] = {'id': vid, 'snippet': {'title': loc['en']['title'], 'description': loc['en']['description'], 'categoryId': '27',
              'defaultLanguage': 'en', 'defaultAudioLanguage': 'en', 'tags': tags}, 'localizations': loc,
              'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True, 'embeddable': True, 'license': 'youtube', 'publicStatsViewable': True}}
json.dump(out, open('/home/claude/bbc/meta/ep4_shorts.json', 'w'), ensure_ascii=False, indent=1)
print({k: (v['id'], len(v['localizations'])) for k, v in out.items()}); print(out['pangaea']['snippet']['description'])
