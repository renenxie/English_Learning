"""Podcast episode page: The Daily — El Niño Is Here, and It's Brutal (3 parts × listening + speaking)."""
import json, re, sys

W = json.load(open('/home/claude/pod/words.json'))
WORDS = [(w[0], w[1], w[2].strip()) for s in W for w in s['w']]
tok = lambda t: re.sub(r"[^a-z0-9' ]", ' ', t.lower().replace('’', "'").replace('ñ', 'n')).split()
WT = [tok(w[2])[0] if tok(w[2]) else '' for w in WORDS]
AUD = 'orig/ep.mp3'


def find(text, after=0.0):
    """time span (s, e) of a sentence in the episode, by best token overlap"""
    T = tok(text)
    n = len(T)
    best, bi = -1, 0
    for i in range(len(WT) - n + 1):
        if WORDS[i][0] < after - 1: continue
        if WT[i] != T[0] and WT[i + 1:i + 2] != T[1:2]: continue
        sc = sum(1 for a, b in zip(WT[i:i + n], T) if a == b)
        if sc > best: best, bi = sc, i
    if best < n * 0.6:
        print('WEAK MATCH', round(best / max(n, 1), 2), text[:60], file=sys.stderr)
    return round(max(0, WORDS[bi][0] - 0.15), 2), round(WORDS[min(bi + n - 1, len(WORDS) - 1)][1] + 0.3, 2)


def clip(text, after=0.0):
    s, e = find(text, after)
    return {'f': AUD, 's': s, 'e': e}


def sentences(t0, t1):
    """whisper sentences between t0 and t1 with clips"""
    out, cur, cs = [], [], None
    for s, e, w in WORDS:
        if s < t0 or s >= t1: continue
        if cs is None: cs = s
        cur.append(w)
        if re.search(r'[.?!]["”]?$', w) and len(cur) > 2:
            out.append({'en': ' '.join(cur).replace('Bavaro', 'Barbaro').replace('Gillis', 'Gelles'), 'orig': {'f': AUD, 's': round(max(0, cs - 0.1), 2), 'e': round(e + 0.25, 2)}})
            cur, cs = [], None
    if cur: out.append({'en': ' '.join(cur), 'orig': {'f': AUD, 's': round(cs - 0.1, 2), 'e': round(t1, 2)}})
    return out


def mmss(t):
    return '%d:%02d' % (t // 60, t % 60)


def gap(items, after):
    out = []
    for t, e in items:
        full = re.sub(r'\[([^\]|]+)[^\]]*\]', r'\1', t)
        out.append({'t': t, 'e': e, 'orig': clip(full, after)})
    return out


def shadow(items, after):
    return [{'en': t, 'zh': z, 'orig': clip(t, after)} for t, z in items]


def mc(qs):
    return [{'stem': q, 'o': o, 'a': a, 'e': e} for q, o, a, e in qs]


PARTS = [(0, 467.5), (467.5, 895.5), (905.0, 1590.0)]

# ================================================================ PART 1
p1 = {
    'title': 'Part 1　The tour begins: Indonesia → California', 'range': PARTS[0],
    'preview': ['harbinger 預兆', 'upwelling 湧升', 'scramble 打亂', 'pummel 猛烈打擊', 'king tide 大潮', 'thermal expansion 熱膨脹', 'atmospheric river 大氣河'],
    'mc': [
        ('How does Michael describe this El Niño in the introduction?', ['The weakest one in decades', 'The hottest one on record, and still getting stronger', 'A normal El Niño that the media has exaggerated', 'One that only affects the Pacific Ocean'], 1,
         '開場新聞片段：<span class="en">This is the hottest El Nino on record, and it is only expected to intensify.</span>'),
        ('Why does David want to start the tour in Indonesia?', ['It is where he was reporting last month.', 'It had the worst floods.', "It is where El Niño's heat starts to come from.", 'It is the only country with fires.'], 2,
         '<span class="en">We should start in Indonesia, because that\'s right where this heat starts to come from.</span> El Niño 的熱從西太平洋開始釋放。'),
        ('What happened in Indonesia?', ['A typhoon destroyed the coast.', 'Drought dried out the vegetation, fires started, and smoke covered Southeast Asia.', 'Heavy rain caused mudslides.', 'The sea level dropped suddenly.'], 1,
         '乾旱 → 植被乾掉 → 幾個火花引發大火 → 數百萬人暴露在有毒煙霧中。'),
        ('According to David, how does El Niño "scramble" weather systems?', ['It stops all wind over the Pacific.', 'Trade winds that usually blow east to west start blowing west to east, and jet streams go off course.', 'It makes every place drier.', 'It only changes ocean temperatures, not the wind.'], 1,
         '信風方向反轉、噴流偏離，水氣跑到別的地方 → 有些地方淹水、有些地方乾旱。'),
        ('Why are the tides and waves in California so high?', ['Because of an earthquake under the ocean', 'Because several things are happening at once: king tides, a Kelvin wave, and warmer water that takes up more space', 'Because of melting glaciers only', 'Because of strong winds from Mexico'], 1,
         'El Niño 是「放大因素」：大潮（king tide）＋凱爾文波（Kelvin wave）＋水溫上升造成熱膨脹（thermal expansion）。'),
        ('What surprising thing did David learn about the water off Malibu?', ['It is full of plastic.', 'It is colder than ever.', 'It is so warm that whale sharks are swimming there.', 'Fishermen have stopped going out.'], 2,
         '<span class="en">The water is so warm that there are whale sharks swimming around.</span> 鯨鯊通常在赤道附近。'),
        ('What does David say about the rain in Los Angeles?', ['It was less than normal.', 'In some areas almost a year\'s worth of rain fell in less than 24 hours.', 'It caused no real damage.', 'It was not related to El Niño.'], 1,
         'Michael 說「一個月的雨量」，David 補充：有些地方幾乎是<b>一年</b>的雨量在不到 24 小時內落下（atmospheric river 大氣河）。'),
    ],
    'gap': [
        ("It's turning the world's weather [upside down] in extraordinarily [disruptive] and destructive ways.", 'upside down 顛倒；disruptive 造成混亂的'),
        ('Takes us on a tour of its impacts, and explains why it could be a [harbinger] of things to come.', 'a harbinger of things to come 未來情況的預兆'),
        ('Forecasters have known for a year or so that an El Nino was [coming].', 'for a year or so 大約一年'),
        ("For those who may have been watching the weather just in the last couple weeks, California has been absolutely [pummeled] with record storms.", 'be pummeled with 被…猛烈打擊'),
        ("It's important here to think of El Nino as sort of an [amplifying] factor on top of other natural systems that are also occurring.", 'amplify 放大'),
        ('When water is warmer, it actually takes up more [volume].', 'take up volume / space 佔體積'),
    ],
    'shadow': [
        ('Well, walk us through now that it is very much here, what this El Nino is actually doing.', 'walk us through 帶我們一步步了解；very much here 的 very much 加重語氣'),
        ('Was our prediction of its calamitousness accurate? Spot on.', 'Spot on 完全正確 — 短答很有力，重音在 ON'),
        ("It's hard to miss because in Northern California, just south of San Francisco, piers have been collapsing.", "hard to miss 很難不注意到；piers have been collapsing 現在完成進行式"),
        ("And there's something I learned in my reporting that just blew me away.", 'blew me away 讓我非常震驚 — blew 和 me 連在一起'),
        ('It creates situations where trade winds that usually blow east to west start blowing west to east.', '注意 east to west / west to east 的對比重音'),
        ('This is what El Nino does.', '短句收尾，重音在 THIS 和 DOES'),
    ],
    'phr': [('walk sb through sth', '一步步向某人說明', 'Could you walk me through the new process?'),
            ('spot on', '完全正確', 'Your guess was spot on.'),
            ('and then some', '甚至還更多', 'It was the strongest El Niño ever, and then some.'),
            ('hard to miss', '很明顯、很難不注意到', "The new building is hard to miss — it's bright red."),
            ('blow sb away', '讓某人非常驚訝／佩服', 'Her presentation blew me away.'),
            ('be pummeled with', '遭受…猛烈打擊', 'The coast was pummeled with storms all week.'),
            ('a harbinger of things to come', '未來情況的預兆', 'The heatwave may be a harbinger of things to come.'),
            ('take up space', '佔空間', 'Warm water takes up more space than cold water.')],
    'retell': ('In 3–4 sentences, explain what El Niño is doing in Indonesia and California.',
               ["In Indonesia, El Niño caused a terrible drought, so the vegetation dried out and huge fires covered Southeast Asia in toxic smoke.",
                "In California, the coast has been hit by record storms and fifty-foot waves, partly because king tides, a Kelvin wave and warmer water are all happening at the same time.",
                'The water is so warm that tropical whale sharks are swimming off Malibu.',
                'And in Los Angeles, an atmospheric river dropped almost a year\'s worth of rain in less than 24 hours.']),
    'disc': [('Has your country had any unusual or extreme weather recently? What happened?',
              "Yes. In Taiwan this year the summer was extremely hot and we had a typhoon later in the season than usual. Some areas had flooding, and a lot of people were talking about climate change."),
             ('Explain "thermal expansion" in your own words.',
              'When water gets warmer, its molecules move around more and take up more space, so the same amount of water has a bigger volume. That pushes sea levels higher.'),
             ('Which impact in Part 1 surprised you the most? Why?',
              "The whale sharks off Malibu surprised me the most, because I always thought they only lived near the equator. It shows how much warmer the water has become.")],
}

# ================================================================ PART 2
p2 = {
    'title': 'Part 2　South America, the US, the UK — and the cost', 'range': PARTS[1],
    'preview': ['anchoveta 秘魯鯷魚', 'fishery 漁場', 'quota 配額', 'decimate 大量摧毀', 'arid 乾燥的', 'super bloom 超級花海', 'wreak havoc 造成嚴重破壞'],
    'mc': [
        ('What has happened to the anchoveta in the waters off Peru?', ['They have grown much bigger.', 'They have disappeared, following the plankton down to cooler, deeper water.', 'They have been killed by pollution.', 'They have moved to California.'], 1,
         '水太溫暖 → 浮游生物往深處找冷水 → 鯷魚跟著下去 → 漁民連配額的 25% 都捕不到。'),
        ('Why is this so serious for Peru?', ['It is a small hobby fishery.', "It's a $3 billion-a-year industry, and up to 120,000 jobs could be lost.", 'Peru imports all its fish.', 'It only affects Caesar salads.'], 1,
         '秘魯央行預測兩年內最多 12 萬個工作消失；這是每年 30 億美元的產業。'),
        ('What is a "super bloom"?', ['A very large storm', 'When a usually bare desert is suddenly covered in wildflowers after rain', 'A type of algae in the sea', 'A record harvest of sugar'], 1,
         '智利阿他加馬沙漠下了異常的雨，荒漠開滿野花。David：<span class="en">Not for me to say. It\'s a strange thing.</span>'),
        ('What is the weather like in New York?', ['It has had record snow.', 'It has not reached freezing yet, and November was full of sixty-degree days.', 'It has had a lot of fog.', 'It is colder than usual.'], 1,
         '12 月還沒到冰點；60°F 約 15.5°C。預測東北部會是暖冬。'),
        ('Why does David mention company earnings calls?', ['CEOs said they were hiring more staff.', 'CEOs blamed El Niño for lower winter coat sales.', 'CEOs denied that El Niño exists.', 'CEOs announced new climate targets.'], 1,
         '天氣暖 → 冬季外套賣不好；財報電話會議逐字稿裡到處都是 "El Niño"。Michael 以前是零售線記者，所以 David 開他玩笑。'),
        ('What is strange about the chestnut trees in England?', ['They are dying.', 'They are blooming in November instead of April.', 'They have no leaves in summer.', 'They are growing in the desert.'], 1,
         '栗樹通常這時候「冬眠」，四月才開花，現在十一月就開了。'),
        ('How much could this El Niño cost the world, according to the Dartmouth study?', ['$1.8 trillion', 'More than $10 trillion', '$3 billion', '$120,000'], 1,
         '全球損失可能超過 10 兆美元，其中 1.8 兆在美國。芝加哥大學估計約 92 萬人可能死於高溫相關原因。'),
    ],
    'gap': [
        ('In a normal year, this is the single largest global commercial [fishery] by weight.', 'fishery 漁場、漁業'),
        ("They couldn't even make 25% of their [quota].", 'quota 配額；make the quota 達到配額'),
        ("So it's basically [decimated] what seems like a [pillar] of the Peruvian economy.", 'decimate 大量摧毀；a pillar of 支柱'),
        ('Typically at this point in the year, it is as [arid] as arid can be.', 'as arid as arid can be 乾得不能再乾'),
        ('Florida is just getting pummeled week after week with [torrential] rainfall.', 'torrential rain 傾盆大雨'),
        ('Overall, it seems to be [wreaking havoc].', 'wreak havoc 造成嚴重破壞'),
    ],
    'shadow': [
        ("I'm reluctant to keep asking you to go on this very very grim tour, but I think we have an obligation to keep going.", 'be reluctant to 不太情願；obligation 義務'),
        ('Now, is that a good thing? Is that a bad thing? Not for me to say.', 'Not for me to say 不是我能評斷的 — 很好用的中立回答'),
        ('It feels like the world is a little upside down right now.', 'upside down 連讀成 upsi-down'),
        ("We haven't taken our winter coats out yet.", "haven't…yet 現在完成式否定"),
        ('And the list goes on and on.', '列舉很多例子後的收尾句'),
        ('Has anyone ventured a guess as to how many lives may be lost because of this El Nino?', 'venture a guess 大膽猜測；as to 關於'),
    ],
    'phr': [('be reluctant to do', '不太情願做', "I'm reluctant to lend him money again."),
            ('not for me to say', '不是我能評斷的', "Whether it's fair or not is not for me to say."),
            ('a pillar of', '…的支柱', 'Tourism is a pillar of the local economy.'),
            ('wreak havoc (on)', '對…造成嚴重破壞', 'The storm wreaked havoc on the power lines.'),
            ('the list goes on (and on)', '例子多到說不完', 'Traffic, noise, pollution — the list goes on.'),
            ('venture a guess', '冒昧猜一下', "If I had to venture a guess, I'd say about fifty people came."),
            ('week after week', '一週又一週', 'It rained week after week.'),
            ('on one\'s way to', '在去…的路上', 'Quickly, on our way to the UK, let\'s stop in Florida.')],
    'retell': ('Choose three stops on the "tour" in Part 2 and explain what El Niño has done there.',
               ['In Peru, the water became so warm that the anchoveta followed the plankton down into deeper water, so the fishing industry — worth three billion dollars a year — has almost disappeared.',
                'In the Atacama Desert in Chile, unusual rain caused a super bloom, so the desert is covered in wildflowers.',
                'In England, it is so warm that chestnut trees are blooming in November instead of April.',
                'Overall, a study says the global losses could be more than ten trillion dollars.']),
    'disc': [('The super bloom is beautiful, but is it a "good thing"? What do you think?',
              "It's beautiful to look at, but I don't think it's really a good thing, because it shows the weather is out of balance. The same rain that makes flowers grow in the desert causes floods somewhere else."),
             ('How could a warm winter affect businesses in your country?',
              'Clothing stores would sell fewer winter jackets, and places that depend on cold weather, like hot pot restaurants, might have fewer customers. But maybe outdoor activities and tourism would do better.'),
             ('Which statistic in Part 2 shocked you the most?',
              'The estimate that around 920,000 people could die from heat related to this El Niño shocked me the most. Economic losses are bad, but that number of deaths is terrible.')],
}

# ================================================================ PART 3
p3 = {
    'title': 'Part 3　Two degrees, climate change, and what comes next', 'range': PARTS[2],
    'preview': ['pre-industrial 工業化前的', 'threshold 門檻', 'pledge 承諾', 'mantra 口號', 'aberration 異常', 'subside 減弱', 'peak 達到高峰'],
    'mc': [
        ('What record does David describe at the start of Part 3?', ['The lowest temperature in 100 years', 'Fourteen days in a row with average global temperatures more than 2°C above pre-industrial levels', 'The longest drought in Europe', 'The highest sea level ever'], 1,
         '連續 14 天全球平均氣溫比工業化前高 2°C 以上 — 幾千年來最熱的一段時間。'),
        ('What did countries promise in the Paris Climate Agreement?', ['To stop using fossil fuels by 2030', 'To keep warming below 2°C, and ideally not more than 1.5°C', 'To plant one billion trees', 'To stop El Niño'], 1,
         '口號是 <span class="en">"keep 1.5 alive"</span>。'),
        ("Why don't these fourteen days mean the 1.5°C or 2°C limit has officially been crossed?", ['Because the data is wrong', 'Because the limits are measured over a longer period, not a few days', 'Because the agreement has ended', 'Because El Niño days are not counted'], 1,
         '<span class="en">It\'s looking at a longer duration.</span> 但聯合國說世界幾乎確定幾年內會超過 1.5°C。'),
        ('Besides El Niño, what else is pushing temperatures up right now?', ['Volcanoes in Indonesia', 'A warm year even before El Niño, plus an unexplained burst of heat in the Arctic', 'More sunshine from the sun', 'Fewer clouds over Europe'], 1,
         '2026 年原本就是最熱的年份之一，加上北極不明原因的熱浪，效應疊加。'),
        ('Is global warming making El Niños stronger?', ['Yes — scientists are 100% certain.', 'No — there is no evidence at all.', 'It is still an open question, but recent studies (coral records, the University of Melbourne) suggest yes.', 'Only in Australia.'], 2,
         '<span class="en">I don\'t think the science is entirely settled, but on balance, there are signs that are starting to point to yes.</span>'),
        ('How are businesses responding, according to David?', ['They are ignoring it.', 'They are preparing for more intense and more frequent El Niños.', 'They are moving to the Arctic.', 'They are waiting for governments to decide.'], 1,
         '<span class="en">Even if the science isn\'t settled, businesses around the world are acting like it is.</span>'),
        ('When is this El Niño expected to peak, and what about 2027?', ['It peaked last summer; 2027 will be cool.', 'In December or January; 2027 is likely to be the hottest year in modern history.', 'In 2030; 2027 will be normal.', 'It will never peak.'], 1,
         '世界氣象組織：12 月或 1 月達到高峰，影響延續到 2027；熱量會讓 2027 很可能成為現代史上最熱的一年。'),
    ],
    'gap': [
        ("And I know that's a [mouthful], but just to [unpack] it, it means that these past two weeks have been literally the warmest stretch of period in the last several thousand years on this planet.", "that's a mouthful 這句很拗口；unpack 拆解說明"),
        ('The world is virtually certain to cross that 1.5 degree [threshold] within the next couple years.', 'threshold 門檻'),
        ('It remains an [open question].', 'open question 尚無定論的問題'),
        ("So yes, I don't think the science is entirely [settled], but on balance, there are signs that are starting to point to yes.", 'settled 有定論的；on balance 整體而言'),
        ('This El Nino is expected to [peak] in December or January.', 'peak 達到高峰'),
        ('At this point, we have to learn how to [get through] it together.', 'get through 度過'),
    ],
    'shadow': [
        ("And I know that's a mouthful, but just to unpack it, it means that these past two weeks have been literally the warmest stretch of period in the last several thousand years on this planet.", "解釋複雜概念的好用開頭：I know that's a mouthful, but just to unpack it, …"),
        ('It remains an open question.', 'remains 和 an 連讀'),
        ("I don't think the science is entirely settled, but on balance, there are signs that are starting to point to yes.", '先讓步再表達看法：I don\'t think … but on balance …'),
        ('Well, on that extremely unhappy note, I just want to end by acknowledging that this El Niño is not over.', 'on that (happy/unhappy) note 用來轉換或結束話題'),
        ("I don't think anyone is prepared for this.", 'prepared 重音在第二音節'),
        ('I think we should all hope so.', '簡短表態'),
    ],
    'phr': [("that's a mouthful", '這話很拗口／很長', "Pre-industrial levels — I know, that's a mouthful."),
            ('unpack (an idea)', '拆解、說明清楚', "Let me unpack that a little."),
            ('on balance', '整體權衡下來', "On balance, I think the plan is a good one."),
            ('be on track to', '照目前情況會…', 'We are on track to finish the project by Friday.'),
            ('kick in', '開始生效', 'The medicine should kick in in about twenty minutes.'),
            ('an aberration (from the norm)', '異常、偏離常態', 'Last year\'s bad results were an aberration.'),
            ('the science is (not) settled', '科學上（尚）無定論', "The science isn't settled yet, but the evidence is growing."),
            ('on that note', '說到這裡（轉換或結束話題）', "On that note, let's take a short break.")],
    'retell': ('Summarize Part 3 in 4 sentences: the 2°C record, the debate, and what comes next.',
               ['For fourteen days in a row, average global temperatures have been more than two degrees Celsius above pre-industrial levels — the limit countries tried to avoid in the Paris Agreement.',
                'El Niño is part of the reason, but the year was already very warm and there is also unexplained heat in the Arctic.',
                "Scientists haven't fully agreed on whether global warming makes El Niños stronger, but recent studies suggest it does, and businesses are already preparing for stronger and more frequent El Niños.",
                'The El Niño should peak in December or January, but its effects will continue into 2027, which could be the hottest year in modern history.']),
    'disc': [('David says there isn\'t really a way to "El Niño-proof" your community. Do you agree?',
              'I mostly agree. You can build better sea walls, drainage systems and warning systems, but you cannot stop the storms or the heat. The best we can do is reduce the damage and help each other recover.'),
             ('Should individuals change their lifestyle because of climate change? What could you do?',
              'I think individual changes help a little, like using public transport, wasting less food and saving electricity. But the biggest changes need to come from governments and companies, for example in energy policy.'),
             ("Michael asks whether the last fourteen days are just an \"aberration\". How would you answer him?",
              "I'd say it's partly an aberration, because El Niño pushed temperatures up. But the long-term trend is clearly upward, so it's also a preview of what normal could look like in the future.")],
}


VOC = [('intensify', 'v.', '加劇、增強', 'It is only expected to intensify.'), ('haze', 'n.', '霧霾', 'Covering the region in a toxic haze.'),
       ('mudslide', 'n.', '土石流', 'Dozens of people have been killed in the flooding and mudslides.'),
       ('harbinger', 'n.', '預兆', 'It could be a harbinger of things to come.'), ('superlative', 'n.', '最高級的形容詞（極致的讚美／形容）', 'We are running out of superlatives.'),
       ('calamitous', 'adj.', '災難性的（calamitousness n.）', 'Was our prediction of its calamitousness accurate?'),
       ('forecast', 'n./v.', '預報、預測（forecaster 預報員）', 'It was quite literally a forecast.'), ('upwelling', 'n.', '湧升（海水上湧）', 'El Nino is this upwelling of heat.'),
       ('cascading', 'adj.', '連鎖的、一連串的', 'This cascading impact of anomalous extreme weather.'), ('anomalous', 'adj.', '異常的', 'anomalous extreme weather'),
       ('drought', 'n.', '乾旱', 'Indonesia was suffering from incredible drought.'), ('confounding', 'adj.', '令人困惑的', "What's always a little bit confounding about El Ninos ..."),
       ('deprive', 'v.', '剝奪（deprive A of B）', 'It will deprive those places of their normal moisture.'), ('scramble', 'v.', '打亂', 'El Nino sort of scrambles weather systems.'),
       ('pummel', 'v.', '猛烈打擊', 'California has been absolutely pummeled with record storms.'), ('pier', 'n.', '碼頭、棧橋', 'Piers have been collapsing.'),
       ('crumble', 'v.', '崩塌、碎裂', 'Homes are literally crumbling into the ocean.'), ('idyllic', 'adj.', '田園詩般的、美好寧靜的', 'these beautiful, idyllic homes'),
       ('amplify', 'v.', '放大、增強', 'an amplifying factor on top of other natural systems'), ('thermal expansion', 'n.', '熱膨脹', "It's something called thermal expansion."),
       ('atmospheric river', 'n.', '大氣河（帶來大量降雨的水氣帶）', 'Los Angeles was hit with this atmospheric river.'), ('infrastructure', 'n.', '基礎建設', 'real catastrophic damage to infrastructure'),
       ('fishery', 'n.', '漁場、漁業', 'the single largest global commercial fishery by weight'), ('sustainable', 'adj.', '可永續的', 'a massive and normally quite sustainable fishery'),
       ('supply chain', 'n.', '供應鏈', 'They are central to all sorts of global supply chains.'), ('quota', 'n.', '配額', 'They couldn\'t even make twenty five percent of their quota.'),
       ('plankton', 'n.', '浮游生物', 'The anchoveta followed the plankton down to the cooler waters.'), ('decimate', 'v.', '大量摧毀', "It's basically decimated a pillar of the Peruvian economy."),
       ('arid', 'adj.', '乾燥的', 'It is as arid as arid can be.'), ('vibrant', 'adj.', '鮮豔的、充滿活力的', 'some of the most vibrant wildflowers you\'ve ever seen'),
       ('torrential', 'adj.', '傾盆的（雨）', 'torrential rainfall'), ('hibernation', 'n.', '冬眠、休眠', 'The chestnut tree is normally in hibernation this time of year.'),
       ('wreak havoc', 'v. phr.', '造成嚴重破壞', 'It seems to be wreaking havoc.'), ('pre-industrial', 'adj.', '工業化前的', 'two degrees Celsius above pre-industrial levels'),
       ('threshold', 'n.', '門檻', 'the 1.5 degree threshold'), ('pledge', 'v./n.', '承諾、保證', 'Countries pledged to keep global temperatures below two degrees.'),
       ('mantra', 'n.', '口號、信條', 'That was the mantra for the last decade.'), ('breach', 'v.', '突破、違反', 'The 2 degrees threshold will officially be breached.'),
       ('aberration', 'n.', '異常、偏離常態', 'an aberration from the norm'), ('subside', 'v.', '減弱、消退', 'When El Nino subsides, temperatures will come down a bit.'),
       ('coincide', 'v.', '同時發生、一致', 'That coincides with these fifty years.'), ('stymie', 'v.', '阻礙', 'stymie the clean energy industry'),
       ('fossil fuel', 'n.', '化石燃料', 'try to promote fossil fuels'), ('precipitation', 'n.', '降水（雨、雪）', 'to create extreme precipitation'),
       ('potent', 'adj.', '強大的、有力的', 'one of the most potent forces on the planet'), ('peak', 'v.', '達到高峰', 'This El Nino is expected to peak in December or January.')]


HARD = {
 1: [("It's confirmed this is the hottest El Nino on record and it is only expected to intensify.",
      '<b>on record</b> 有紀錄以來；<b>be expected to</b> 預計會；<b>only</b> 在這裡不是「只有」，而是強調「只會更加…」。'),
     ("Today, my colleague, Climate Team Reporter David Gelles, takes us on a tour of its impacts and explains why it could be a harbinger of things to come.",
      '主詞 David Gelles 後接兩個動詞 takes … and explains；<b>take sb on a tour of</b> 帶某人巡禮；<b>a harbinger of things to come</b> 未來情況的預兆（正式用字）。'),
     ("Previously on The Daily, we told our listeners in an episode back in August that a history-making, super duper, really strong El Nino was coming.",
      '<b>Previously on …</b> 是影集「前情提要」的說法，主持人故意用預告片口吻；<b>super duper</b> 口語「超級」；<b>was coming</b> 用過去進行式表示「當時說即將到來」。'),
     ("And all the major forecasting groups said this is likely to be the strongest El Nino that has played out and then some.",
      '<b>be likely to</b> 很可能；<b>play out</b> 發生、上演；<b>and then some</b> 放句尾，表示「甚至還不止」。'),
     ("And what's always a little bit confounding about El Ninos is, in some places, it will produce catastrophic levels of rain, water, flooding.",
      '<b>What … is</b>：名詞子句當主詞的強調句型（What\'s confounding is …＝令人困惑的是…）；<b>confounding</b> 令人困惑的；後面一句 <b>deprive A of B</b> 奪走 A 的 B。'),
     ("It's important here to think of El Nino as sort of an amplifying factor on top of other natural systems that are also occurring.",
      '<b>think of A as B</b> 把 A 看作 B；<b>sort of</b> 緩和語氣「有點像」；<b>on top of</b> 在…之外再加上；that 子句修飾 natural systems。'),
     ("Just a week ago, Los Angeles and the Southern California area was hit with this atmospheric river.",
      '<b>be hit with</b> 遭受；<b>atmospheric river</b> 大氣河：一條狹長、帶大量水氣的氣流，常帶來暴雨。')],
 2: [("This is not the anchovy you put on your Caesar salad, Michael.",
      'anchovy 後面省略了關係代名詞 that；幽默地區分「沙拉上的鯷魚」和秘魯的 anchoveta。'),
     ("This is the Peruvian anchoveta, and in a normal year, this is the single largest global commercial fishery by weight.",
      '<b>the single largest</b> 用 single 強調「唯一最大的」；<b>by weight</b> 以重量計算；<b>fishery</b> 漁場、漁業。'),
     ("They couldn't even make 25% of their quota.",
      '<b>make the quota</b> 達到配額（make 在這裡＝達成）；<b>even</b> 強調「連…都不到」。'),
     ("So it's basically decimated what seems like a pillar of the Peruvian economy.",
      "<b>it's decimated</b> ＝ it has decimated（現在完成式縮寫，不是被動）；<b>what seems like</b> 名詞子句當受詞「看起來像…的東西」；<b>a pillar of</b> 支柱。"),
     ("I mean, I'm reluctant to keep asking you to go on this very very grim tour, but I think we have an obligation to keep going.",
      '<b>be reluctant to</b> 不太情願；<b>keep + V-ing</b> 一直；<b>have an obligation to</b> 有義務；<b>grim</b> 令人沮喪的。'),
     ("Now, is that a good thing? Is that a bad thing? Not for me to say.",
      '<b>Not for me to say</b> ＝ It is not for me to say，省略主詞動詞的口語短答：「不是我能評斷的」。'),
     ("I mean, so overall, the portrait you are creating here is of an El Nino that was forecast to be extraordinarily destructive and has very much been a kind of wrecking ball.",
      '<b>the portrait … is of</b> 你描繪的畫面是關於…；<b>was forecast to be</b> 被預測會（forecast 過去分詞不變）；<b>wrecking ball</b> 拆房子的大鐵球，比喻破壞力；後面的 <b>a sprinkling of</b> 少量的。')],
 3: [("Well, we're speaking on Friday, and it is now the fourteenth day in a row that average global temperatures are more than two degrees Celsius above pre-industrial levels.",
      '<b>in a row</b> 連續；<b>above pre-industrial levels</b> 比工業化前的水準高；the fourteenth day … that … 是「第 14 天…」的句型。'),
     ("And I know that's a mouthful, but just to unpack it, it means that these past two weeks have been literally the warmest stretch of period in the last several thousand years on this planet.",
      "<b>that's a mouthful</b> 這句話很拗口；<b>unpack</b> 拆開來解釋；<b>stretch</b> 一段（時間）；<b>literally</b> 名副其實地。"),
     ("Aren't the last fourteen days definitionally an aberration from the norm, and therefore not something we should think of as representing a climate catastrophe of heat?",
      '<b>Aren\'t …?</b> 否定問句，表示質疑「難道不是…嗎」；<b>definitionally</b> 照定義來說；<b>an aberration from the norm</b> 偏離常態的異常；<b>think of A as B</b>。'),
     ("Even before El Nino kicked in, 2026 was on track to be one of the warmest years in history.",
      '<b>kick in</b> 開始生效、開始發揮作用；<b>be on track to</b> 照這樣下去會…'),
     ("So even if the science isn't settled, businesses around the world are acting like it is.",
      '<b>settled</b> 有定論的；句尾 <b>like it is</b> ＝ like it is settled，省略重複的字。'),
     ("Well, on that extremely unhappy note, I just want to end by acknowledging that this El Nino is not over.",
      '<b>on that … note</b> 以這個（…的）話題為結尾；<b>end by + V-ing</b> 以…作結；<b>acknowledge</b> 承認。'),
     ("And so even our best laid plans, I think, are not going to entirely prepare us for what comes next.",
      '<b>best laid plans</b> 出自諺語 the best-laid plans of mice and men often go awry（計畫再周全也常出錯）；<b>what comes next</b> 接下來發生的事。')]}

import difflib, html as H_
GLOSS = {w: (p_ + ' ' + z) for w, p_, z, e in VOC}
for part in (p1, p2, p3):
    for a, b, c in part['phr']: GLOSS.setdefault(a, b)
GLOSS.update({'super duper': '口語：超級', 'calamitousness': 'n. 災難性（calamitous adj.）', 'superlatives': '最高級的形容；running out of superlatives 好話／形容詞都用完了',
              'king tides': '大潮（一年中最高的潮汐）', 'Kelvin wave': '凱爾文波：海洋中緩慢移動、讓海平面上升的長波', 'whale sharks': '鯨鯊（熱帶的大型魚）',
              'super bloom': '超級花海：沙漠下雨後大量野花同時開', 'earnings calls': '財報電話會議', 'wrecking ball': '拆屋用的大鐵球，比喻破壞力',
              'anchoveta': '秘魯鯷魚', 'spot on': '完全正確', 'and then some': '甚至還更多', 'blew me away': '讓我非常震驚', 'kicked in': '開始發揮作用',
              'on balance': '整體權衡下來', 'mouthful': "that's a mouthful 這話很拗口", 'unpack': '拆解說明', 'havoc': 'wreak havoc 造成嚴重破壞',
              'pummeled': '被猛烈打擊', 'upside down': '顛倒', 'fire hose': '消防水管（比喻大量的水）', 'on record': '有紀錄以來', 'in a row': '連續',
              'off course': '偏離路線', 'trade winds': '信風（赤道附近固定方向的風）', 'jet streams': '噴流（高空強風帶）', 'retail': '零售業',
              'Paris Climate Agreement': '巴黎氣候協定（2015）', 'firing squad': '行刑隊', 'pass the baton': '交棒'})
KEYS = sorted([k for k in GLOSS if len(k) > 3], key=len, reverse=True)


def mark_terms(t, used):
    """wrap glossary terms; use placeholders so later (shorter) terms never match inside earlier tips"""
    slots = []
    for k in KEYS:
        if k.lower() in used: continue
        base = k.replace('sb ', '').replace(' sth', '').replace('(an idea)', '').replace("one's ", '').replace(' (on)', '').replace(' (and on)', '').replace(' (from the norm)', '').strip()
        pat = re.escape(base) if ' ' in base else re.escape(base) + r'\w*'
        m = re.search(r'(?<![\w\x00])(' + pat + r')(?![\w\x00]*\x01)', t, re.I)
        if m and '\x00' not in m.group(1) and '\x01' not in m.group(1):
            used.add(k.lower())
            tip = '<b>' + H_.escape(k) + '</b>　' + H_.escape(GLOSS[k])
            slots.append('<span class="tp" data-tip="' + tip.replace('"', '&quot;') + '">' + m.group(1) + '</span>')
            t = t[:m.start()] + '\x00%d\x01' % (len(slots) - 1) + t[m.end():]
    return re.sub(r'\x00(\d+)\x01', lambda m: slots[int(m.group(1))], t)


def paras(t0, t1, n):
    sents, cur, cs = [], [], None
    for s_, e_, w in WORDS:
        if s_ < t0 or s_ >= t1: continue
        if cs is None: cs = s_
        cur.append(w)
        if re.search(r'[.?!]["”]?$', w):
            sents.append([' '.join(cur), cs, e_]); cur, cs = [], None
    if cur: sents.append([' '.join(cur), cs, t1])
    hard = {i: None for i in range(len(HARD[n]))}
    spans = [find(q, t0) for q, ex in HARD[n]]
    out, para, used, last = [], [], set(), None
    for txt, a, b in sents:
        txt = txt.replace('Bavaro', 'Barbaro').replace('Gillis', 'Gelles')
        if para and (a - last > 1.0 or len(para) >= 5):
            out.append((para, pstart, last)); para = []
        if not para: pstart = a
        e = H_.escape(txt, quote=False)
        e = mark_terms(e, used)
        for i, (q, ex) in enumerate(HARD[n]):
            hs_, he_ = spans[i]
            ov = min(b, he_) - max(a, hs_)
            if ov > 0.4 * min(b - a, he_ - hs_):
                hard[i] = 1
                tip = ('<b>句型解析</b>　' + ex).replace('"', '&quot;')
                e = '<span class="hs" data-tip="' + tip + '">' + e + '</span>'
        para.append(e); last = b
    if para: out.append((para, pstart, last))
    miss = [HARD[n][i][0][:40] for i, v in hard.items() if v is None]
    if miss: print('HARD NOT FOUND', n, miss, file=sys.stderr)
    # three chunks of roughly equal length, cut at paragraph boundaries
    tot = t1 - t0; html = []; k = 0
    bounds = [t0 + tot / 3, t0 + 2 * tot / 3, 1e9]
    groups = [[], [], []]
    for para_, ps, pe in out:
        while k < 2 and ps >= bounds[k]: k += 1
        groups[k].append((para_, ps, pe))
    for gi, g in enumerate(groups):
        if not g: continue
        gs, ge = g[0][1], g[-1][2]
        o = {'f': AUD, 's': round(max(0, gs - 0.3), 2), 'e': round(ge + 0.4, 2)}
        html.append('<div class="chunk"><button class="ob" type="button" data-o=\'' + json.dumps(o) + '\'>▶ 第 %d / 3 小段　%s–%s</button></div>' % (gi + 1, mmss(gs), mmss(ge)))
        html += ['<p>' + ' '.join(p_) + '</p>' for p_, ps, pe in g]
    return ''.join(html)


def build_part(n, p):
    t0, t1 = p['range']
    after = t0
    lsec = {'id': 'p%dl' % n, 'title': ['①', '③', '⑤'][n - 1] + ' ' + p['title'].split('　')[0] + ' 聽力　' + p['title'].split('　')[1],
            'intro': '<p>%s–%s（約 %d 分鐘）。建議順序：先看預習單字 → 不看字幕聽一次 → 做理解題 → 再聽一次做聽寫 → 最後對照逐字稿。</p>' % (mmss(t0), mmss(t1), round((t1 - t0) / 60)),
            'blocks': [
                {'h': '預習單字', 'type': 'text', 'html': '<p class="small">' + '　｜　'.join(p['preview']) + '</p>'},
                {'h': '🎧 播放這一段', 'type': 'script', 'open': True, 'title': '原版音檔 %s–%s' % (mmss(t0), mmss(t1)), 'orig': {'f': AUD, 's': t0, 'e': t1}, 'lines': []},
                {'h': '理解題', 'type': 'mc', 'qs': mc(p['mc'])},
                {'h': '聽寫填空　每句旁邊的 🎧 只播那一句', 'type': 'gap', 'items': gap(p['gap'], after)},
                {'h': '逐字稿', 'fold': '展開逐字稿', 'type': 'text', 'html': '<p class="small" style="margin-top:0">點 <span class="tp">黃色的字</span> 看單字／片語解釋，點 <span class="hs">畫底線的句子</span> 看句型解析，每一小段上方的按鈕播放那一段原聲。</p><div class="passage">' + paras(t0, t1, n) + '</div>'},
            ]}
    ssec = {'id': 'p%ds' % n, 'title': ['②', '④', '⑥'][n - 1] + ' ' + p['title'].split('　')[0] + ' 口說',
            'cont': '連續播放跟讀句',
            'blocks': [
                {'h': '跟讀（Shadowing）　先聽 🎧 原聲，再按 🔊 慢速比對，最後自己跟著說', 'type': 'list', 'items': shadow(p['shadow'], after)},
                {'h': '實用說法', 'type': 'text', 'html': '<p class="small">' + '　｜　'.join('<b>%s</b> %s' % (a, b) for a, b, c in p['phr']) + '</p>'},
                {'type': 'list', 'items': [{'en': c, 'hl': a.split(' (')[0].replace('sb ', '').replace('sth', '').strip(), 'zh': b} for a, b, c in p['phr']]},
                {'h': '重述（Retell）　先自己說一次（可以錄音），再看範例', 'type': 'qa', 'hide': True, 'hideLabel': '看範例',
                 'items': [{'q': p['retell'][0], 'as': [{'en': x} for x in p['retell'][1]]}]},
                {'h': '討論題　用 2–3 句回答', 'type': 'qa', 'hide': True, 'num': True, 'hideLabel': '看示範回答', 'note': '示範回答是我寫的，只是其中一種說法。',
                 'items': [{'q': q, 'as': [{'en': a}]} for q, a in p['disc']]},
            ]}
    return [lsec, ssec]


secs = []
for i, p in enumerate([p1, p2, p3]):
    secs += build_part(i + 1, p)
E = {'id': 'E01', 'store': 'eng:podcast:E01', 'label': 'The Daily', 'week': 1, 'prefix': 'Podcast', 'tag': 'Podcast．The Daily（NYT）',
     'file': 'E01 El Nino.html', 'title': 'El Niño Is Here, and It’s Brutal',
     'course': 'The Daily — The New York Times（Michael Barbaro with David Gelles）', 'pages': 'Episode, Dec 7, 2026 · 29 min · 3 parts',
     'sections': secs, 'vocabTitle': '⑦ 單字', 'vocab': [{'group': '本集單字（%d 個）' % len(VOC), 'words': [{'w': w, 'pos': p, 'zh': z, 'ex': e, 'exzh': ''} for w, p, z, e in VOC]}],
     'quizzes': []}
json.dump(E, open('/home/claude/pod/E01.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', [len(s['blocks']) for s in secs])
