import json
NAMES = dict(en='English (primary)',es='Español',pt='Português (Brasil)',hi='हिन्दी',fr='Français',de='Deutsch',id='Bahasa Indonesia',ja='日本語',ar='العربية')
LANG = {
 'en': "Watch in your language: tap ⚙ → Audio track. Available in English, Español, Português, हिन्दी, Français, Deutsch, Bahasa Indonesia, 日本語 and العربية.",
 'es': "Escúchalo en tu idioma: toca ⚙ → Pista de audio. Voces generadas por IA.",
 'pt': "Assista no seu idioma: toque em ⚙ → Faixa de áudio. Vozes geradas por IA.",
 'hi': "अपनी भाषा में देखें: ⚙ → ऑडियो ट्रैक। आवाज़ें AI से बनी हैं।",
 'fr': "Regarde dans ta langue : ⚙ → Piste audio. Voix générées par IA.",
 'de': "In deiner Sprache: ⚙ → Audiospur. KI-generierte Stimmen.",
 'id': "Tonton dalam bahasamu: ketuk ⚙ → Trek audio. Suara dibuat dengan AI.",
 'ja': "自分の言語で見る：⚙ → 音声トラック。音声はAIで生成しています。",
 'ar': "شاهد بلغتك: اضغط ⚙ ← المسار الصوتي. الأصوات مولّدة بالذكاء الاصطناعي.",
}
HASH = dict(en='#WhatIf #Simulatium', es='#QuéPasaríaSi #Simulatium', pt='#ESe #Simulatium', hi='#क्याहोगाअगर #Simulatium', fr='#EtSi #Simulatium', de='#WasWäreWenn #Simulatium', id='#BagaimanaJika #Simulatium', ja='#もしも #Simulatium', ar='#ماذا_لو #Simulatium')
def build(key, header, CH, L, TAGS):
    def desc(k):
        d = L[k]; sep = '\n' if k == 'en' else ' · '
        chap = sep.join(f'{t} {n}' for t, n in zip(CH, d['ch']))
        return f"{d['intro']}\n\n{chap}\n\n{d['src']}\n\n{d['cta']}\n\n{LANG[k]}\n\n{HASH[k]} {d['tag']}"
    out = [f'# Simulatium: {L["en"]["t"]} (upload metadata)\n'] + header + ['Settings: Education · Not made for kids · Altered or synthetic content: Yes (AI voices) · Language: English.\n']
    for k in L:
        out += [f'### {NAMES[k]}', f'**Title:** {L[k]["t"]}\n', '**Description:**', desc(k), '']
        if k == 'en': out += ['**Tags:** ' + ', '.join(TAGS), '']
    open(f'/home/claude/bbc/rts/out/final/Simulatium_{key}_metadata.md', 'w').write('\n'.join(out))
    json.dump(dict(loc={k: {'title': L[k]['t'], 'description': desc(k)} for k in L}, tags=TAGS, title=L['en']['t'], desc=desc('en')), open(f'/home/claude/bbc/meta/{key}.json', 'w'), ensure_ascii=False)
    print(key, {k: (len(L[k]['t']), len(desc(k))) for k in L})
