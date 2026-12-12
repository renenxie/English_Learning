import json, os, re

ORIG = '/home/claude/hw/u3/orig'
HAVE = {int(f[-6:-4]) for f in os.listdir(ORIG) if f.endswith('.mp3')}


def T(n, s=0, e=999):
    return {'f': 'orig/hw4e_int_sbu03-%02d.mp3' % n, 's': s, 'e': e} if n in HAVE else None


def clips(n, starts, end):
    return [T(n, a, (starts[i + 1] - 0.1) if i + 1 < len(starts) else end) for i, a in enumerate(starts)]


def P(*paras):
    return ''.join('<p>' + p + '</p>' for p in paras)


def strip(t):
    return re.sub(r'\[([^\]|]+)[^\]]*\]', r'\1', t)


NOAUDIO = '（這段原版錄音 Drive 上沒有，只有錄音稿）'
C3 = [T(3, a, b) for a, b in [(5.4, 8.0), (9.2, 11.7), (12.9, 15.4), (16.3, 18.9), (19.8, 22.6), (24.1, 25.8)]]
C5 = [T(5, a, b) for a, b in [(5.0, 15.8), (15.9, 28.1), (28.2, 41.9), (42.0, 57.8)]]
C12 = clips(12, [5.0, 6.7, 9.0, 10.6, 12.7, 14.6, 16.8, 18.5, 20.4], 21.9)
C13 = clips(13, [2.7, 8.8, 14.0, 19.0, 24.2, 29.7], 36.0)
C17 = clips(17, [2.8, 7.8, 12.7, 18.2, 23.0, 29.0, 34.6], 38.8)
C18 = clips(18, [2.5, 8.2, 15.2, 21.5, 27.9, 34.4, 41.4], 50.0)

# ------------------------------------------------------------------ Starter
starter = {'id': 's0', 'title': '① Starter　Fortunately, Unfortunately', 'blocks': [
    {'type': 'text', 'html': P('全班輪流接龍：一個人用 <b>Fortunately, …</b> 接好事，下一個人用 <b>Unfortunately, …</b> 接壞事，故事一直接下去。全部用過去式。')},
    {'h': '課本示範', 'type': 'list', 'items': [
        {'en': 'I woke up very early this morning.', 'zh': 'Start'},
        {'en': 'Fortunately, it was a lovely day.', 'zh': 'Student A'},
        {'en': 'Unfortunately, I had to go to school.', 'zh': 'Student B'}]},
    {'h': '接下去的例子（我補充的，可以自己再接）', 'type': 'list', 'items': [
        {'en': 'Fortunately, my best friend was waiting for me at the bus stop.'},
        {'en': 'Unfortunately, the bus was so full that it didn\'t stop.'},
        {'en': 'Fortunately, a kind neighbour offered us a lift.'},
        {'en': 'Unfortunately, his car broke down on the way.'},
        {'en': 'Fortunately, the school was closed because of a power cut!'}]},
]}

# ------------------------------------------------------------------ Van Gogh
vq = [('Where ... ?', 'Where was he born?', 'In Brabant in the Netherlands.'),
      ('What ... job?', 'What was his job?', 'He worked as an art dealer.'),
      ('Why ... ?', 'Why was he dismissed?', "Because he'd had an argument with customers."),
      ('Why ... ?', 'Why did he try to commit suicide?', "Because he'd fallen in love with his cousin and she'd rejected him."),
      ('Which ... ?', 'Which artists did he meet?', 'Degas, Pissarro, Seurat, Toulouse-Lautrec, Monet, and Renoir.'),
      ('What ... when he met them?', 'What was he doing when he met them?', 'He was studying art.'),
      ('Who ... ?', 'Who came to live with him?', 'Gauguin.'),
      ('Where ... first meet?', 'Where did they first meet?', 'In Paris.'),
      ('What ... ?', 'What was he carrying?', 'A razor blade.'),
      ('Why ... ?', 'Why did he cut off part of his ear?', "Because he'd been drinking, and he'd had an argument with Gauguin."),
      ('Which ...', 'Which paintings were completed there?', 'Starry Night, Irises and Self-Portrait without a Beard.'),
      ('What ... doing ... ?', 'What was he doing when he shot himself?', 'He was painting outside.'),
      ('Why ... ?', 'Why did he shoot himself?', 'Because he was depressed.'),
      ('Where ... ?', 'Where was he buried?', 'In Auvers.'),
      ("Why didn't ... ?", "Why didn't he have any money?", "Because he'd sold only one of his paintings.")]
vg = ['Vincent Van Gogh was born in Brabant in the Netherlands in 1853. As a young man he worked as an art dealer in London and Paris. He was dismissed from this job because he had argued with customers about art.',
      'In 1881 he tried to commit suicide. He was depressed because he had fallen in love with his cousin, but she had rejected him.',
      'In 1886 he went to Paris to study art, and it was while he was studying that he met Degas, Pissarro, Seurat, Toulouse-Lautrec, Monet, and Renoir.',
      'After two years in Paris, Van Gogh went to live in Arles in the south of France. His friend and fellow painter, Gauguin, who he had met in Paris, came to join him. The two men settled down in Arles, but there was a lot of tension between them. Vincent used to drink heavily, and they quarrelled fiercely, mainly about the nature of art.',
      "One evening in December 1888, Van Gogh left the house carrying a razor blade. He'd been drinking, and he'd had an argument with Gauguin. He cut off part of his ear.",
      'After this, he moved voluntarily into an asylum for the insane at St-Rémy-de-Provence. He used to wake up at six in the morning and go out to paint. It was here, in the last two years of his life, that many of his most famous paintings were completed. These included <i>Starry Night</i>, <i>Irises</i>, and <i>Self-Portrait without a Beard</i>.',
      'In 1890 he left the warm south and moved to Auvers-sur-Oise. Here he continued working despite his growing depression. It was while he was painting outside that Vincent shot himself in the chest. Two days later, he died. He was buried in the cemetery in Auvers.',
      "When Van Gogh died, he had no money because he'd only sold one of his paintings, <i>The Red Vineyard</i>, in his entire life. His sister-in-law took his collection to Holland, where his work was published. He was instantly recognized as a genius."]
weak = [("What was he doing?", '/wəz/'), ('He was studying.', '/wəz/'), ('They were working ...', '/wə/'),
        ("He'd had an argument.", '/hɪd/'), ("They'd met in Paris.", '/ðeɪd/'), ("He'd been drinking.", '/hɪd bɪn/')]
edv = ['dismissed', 'tried', 'rejected', 'quarrelled', 'moved', 'completed', 'continued', 'died', 'published', 'recognized']
eda = [0, 1, 2, 1, 1, 2, 1, 1, 0, 1]
van = {'id': 's1', 'title': '② Vincent Van Gogh　Past tenses and used to', 'blocks': [
    {'h': '1. What do you know about him? Was he happy? Was he successful?', 'type': 'text',
     'html': P('課本旁邊的三幅畫和圖說：<i>The Red Vineyard</i> was sold for 400 francs in 1890. ／ <i>Self-Portrait without a Beard</i> was sold for $71.5 million in 1998. ／ <i>Irises</i> was sold for $53.9 million in 1987.',
               '生前只賣出一幅畫（400 法郎），死後的畫一幅賣幾千萬美元——這就是這課的主題 good times, bad times。')},
    {'h': '2. Read the notes. Complete the questions about his life.', 'type': 'img', 'src': 'img/notes.jpg', 'caption': '筆記上被墨水蓋住的地方就是要問的內容'},
    {'type': 'qa', 'hide': True, 'num': True, 'note': 'T3.1 原版錄音 Drive 上沒有；答案是課本錄音稿 p120 的問句。',
     'items': [{'q': a, 'as': [{'en': b}]} for a, b, c in vq]},
    {'h': '3. Read the full text. Ask and answer the questions. (T3.2)', 'type': 'text',
     'html': '<h4>Vincent Van Gogh, the genius unrecognized in his own lifetime</h4>' + P(*vg)},
    {'type': 'qa', 'hide': True, 'num': True, 'note': 'T3.2 原版錄音 Drive 上沒有；答案來自錄音稿。',
     'items': [{'q': b, 'as': [{'en': c}]} for a, b, c in vq]},
    {'h': 'Grammar Spot', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'Which verb form is ...? He worked as an art dealer. / He was dismissed. / He was studying art.',
         'as': [{'en': 'worked = Past Simple; was dismissed = Past Simple passive; was studying = Past Continuous.'},
                {'en': 'More in the text — Past Simple: was born, went, met, left, cut off, moved, died. Passive: was buried, were completed, was published, was recognized. Continuous: was painting.'}]},
        {'q': 'He was dismissed because he had argued with customers. What happened first?',
         'as': [{'en': 'He argued with customers first, then he was dismissed.', 'zh': 'had argued = 過去完成式，表示「更早」發生'},
                {'en': "Form: had + past participle. More examples: had fallen in love, had rejected, had met, he'd been drinking, he'd had an argument, he'd only sold."}]},
        {'q': 'Vincent used to drink heavily. Once or many times?',
         'as': [{'en': 'Many times — a past habit that is now finished.', 'zh': 'used to = 以前常常（現在不再）'},
                {'en': 'Another example: He used to wake up at six in the morning and go out to paint.'}]}]},
    {'h': '4. Pronunciation　T3.3 weak forms and contracted forms', 'type': 'list',
     'items': [{'en': s, 'zh': p, 'orig': C3[i]} for i, (s, p) in enumerate(weak)]},
    {'h': '5. Write the verbs in the chart according to the pronunciation of -ed　(T3.4)', 'type': 'match',
     'left': edv, 'right': ['/t/', '/d/', '/ɪd/'], 'ans': eda, 'spkRight': False,
     'e': ['/s/ 無聲 → /t/', '母音結尾（有聲）→ /d/', '/t/ 結尾 → /ɪd/', '/l/ 有聲 → /d/', '/v/ 有聲 → /d/', '/t/ 結尾 → /ɪd/', '母音 → /d/', '母音 → /d/', '/ʃ/ 無聲 → /t/', '/z/ 有聲 → /d/']},
    {'type': 'script', 'title': 'T3.4 錄音稿', 'orig': T(4), 'lines': ['/t/ worked, dismissed, published', '/d/ tried, quarrelled, moved, continued, died, recognized', '/ɪd/ rejected, completed']},
    {'type': 'text', 'html': P('規則：動詞原形最後是無聲子音（p, k, s, ʃ, tʃ, f）→ /t/；有聲音（母音、b, g, v, z, l, m, n…）→ /d/；最後是 t 或 d → /ɪd/（多一個音節）。')},
]}

# ------------------------------------------------------------------ Practice
t35 = [["I didn't do much. I just had something to eat, watched telly for a while, and then had an early night. I was in bed by ten."],
       ['I went to my yoga class, then went for a drink with a couple of friends. I got home about nine and did a bit of housework, and that was it.'],
       ["I went out with some people from work, so I didn't get home till about midnight. Well, after midnight, actually. Quite a late night for me!"],
       ['I met some friends in town for a coffee, and we talked for a bit. Then I went home and did some stuff on the computer, you know, Facebook, then went to bed about eleven thirty.']]
who = [('I went for a drink with a couple of friends.', 1), ('We talked for a bit.', 3), ("I didn't do much.", 0), ('I got home about nine.', 1),
       ('I had an early night.', 0), ("I didn't get home till about midnight.", 2), ('I did some stuff on the computer.', 3), ('Quite a late night for me!', 2)]
dg = [('It rained all day yesterday. / It was raining when I woke up.',
       'rained = Past Simple，一整天的完整事實；was raining = Past Continuous，我醒來那一刻雨正在下（背景）。'),
      ('I wore a suit for my interview. / She looked great. She was wearing a black top and tight jeans.',
       'wore = 完整的過去事實；was wearing = 用來描述（description）當時的樣子。'),
      ("'What were you doing when you lost your phone?' 'Shopping.' / 'What did you do when you lost your phone?' 'Bought a new one.'",
       'were you doing 問「丟手機之前／當時正在做什麼」；did you do 問「丟了之後做了什麼」。'),
      ('When Bill arrived, we were having lunch. / we had lunch. / we\'d had lunch.',
       'were having：他到的時候我們正在吃；had lunch：他到了以後我們才吃；\'d had lunch：他到之前我們已經吃完了。'),
      ('I got to the cinema. The film started. / The film had started.',
       'started：我到了，然後電影開始；had started：我到的時候電影已經開始了（錯過開頭）。'),
      ('When I was a kid I used to play football with my dad. / I played football with my kids last Saturday.',
       'used to：小時候反覆的習慣、現在不再；played：上週六一次的事件。')]
dge = ['The first is a complete fact; the second is an activity in progress at that moment.',
       'The first is a complete fact; the second is used for description.',
       'The first asks about the activity before; the second asks about what happened after.',
       'They were in the middle of lunch / they had lunch after he arrived / they finished lunch before he arrived.',
       'The film started after I got there / the film started before I got there.',
       'A repeated habit in the past that is now finished / one finished action last Saturday.']
smash = [('The three vases, which [were produced] (produce) during the Qing dynasty in the 17th century,', '被製造 → 過去簡單被動'),
         ('[had stood] (stand) on the windowsill at the Fitzwilliam Museum in Cambridge for forty years.', '在打破之前已經放了四十年 → 過去完成式'),
         ('Last Thursday they [were smashed] (smash) into a million pieces.', '被打碎 → 過去簡單被動'),
         ('The vases, which [had been donated] (donate) in 1948,', '在事件之前就被捐贈 → 過去完成被動'),
         ("[were] (be) the museum's best-known pieces.", '過去簡單式'),
         ('The Fitzwilliam [decided] (decide) not to identify the man', '過去簡單式'),
         ('who [had caused] (cause) the disaster.', '他先造成災難，博物館才決定 → 過去完成式'),
         ("'... but we are glad that the visitor [wasn't seriously injured|was not seriously injured] (not injure).'", '沒有受重傷 → 過去簡單被動否定，seriously 放中間'),
         ('The photograph of the accident [was taken] (take) by another visitor, Steve Baxter.', '被拍 → 過去簡單被動'),
         ("'We [watched] (watch) the man fall as if in slow motion.", '過去簡單式'),
         ('He [was flying] (fly) through the air.', '描述當時正在進行 → 過去進行式'),
         ('The vases [exploded] (explode)', '過去簡單式'),
         ("as though they [had been hit|'d been hit] (hit) by a bomb.", '「好像已經被炸彈擊中」→ 過去完成被動'),
         ('The man [was sitting] (sit) there stunned in the middle of a pile of porcelain', '背景動作 → 過去進行式'),
         ("when the staff [arrived] (arrive).'", '打斷背景的事件 → 過去簡單式')]
smash_s = ['Smash! Clumsy visitor destroys priceless vases, by Tom Ball',
           'A clumsy visitor to a British museum has destroyed a set of priceless 300-year-old Chinese vases after slipping on the stairs.',
           'The three vases, which were produced during the Qing dynasty in the 17th century, had stood on a windowsill at the Fitzwilliam Museum in Cambridge for forty years. Last Thursday they were smashed into a million pieces. The vases, which had been donated in 1948, were the museum\'s best-known pieces.',
           "The Fitzwilliam decided not to identify the man who had caused the disaster. 'It was a most unfortunate and regrettable accident,' museum director Duncan Robinson said, 'but we are glad that the visitor wasn't seriously injured.'",
           "The photograph of the accident was taken by another visitor, Steve Baxter. 'We watched the man fall as if in slow motion. He was flying through the air. The vases exploded as though they'd been hit by a bomb. The man was sitting there stunned in the middle of a pile of porcelain when the staff arrived.'",
           'The museum declined to say what the vases were worth.']
t37 = ["I: It's 7.45, and you're listening to the Today programme. The man who broke Chinese vases worth £100,000 when he fell downstairs at a museum has been named by a daily newspaper. He's Nick Flynn, and he's with us now. Are you all right, Mr Flynn? You didn't hurt yourself falling downstairs, did you?",
       'NF: I\'m on the mend, which is more than I can say for the vases!', 'I: Too true! How did it happen?',
       'NF: I was coming down the stairs, looking at the pictures, and I slipped. The stairs are very shiny, and it had been raining, so I guess my shoes were a bit wet. And I just went head over heels.',
       'I: It must have been a strange feeling, lying in the middle of all that priceless porcelain?',
       "NF: I was surprised that these incredibly valuable vases were left just standing on a windowsill. I'd seen them lots of times before, but I hadn't really paid them any attention.",
       "I: And I hear you've been banned from the museum? Is that right?",
       "NF: Yes, I got a letter from the director of the museum asking me not to go back. It's a shame, because I used to go twice a week. So now I've got to find somewhere else to go.",
       'I: Well, thank you, Mr Flynn, and good luck.']
dict_s = ['The man who broke Chinese vases worth £100,000 when he fell downstairs at a museum has been named as Nick Flynn.',
          'He was coming down the stairs, looking at the pictures on the wall, when he slipped. The stairs were shiny, and it had been raining.',
          "He'd seen the vases lots of times before, but hadn't paid them any attention.",
          "The museum has asked him not to go back. He's disappointed because he used to go there twice a week."]
prac = {'id': 's2', 'title': '③ Practice　I didn\'t do much ／ SMASH!', 'blocks': [
    {'h': '1. T3.5 Who said these lines? Write a number 1–4.', 'type': 'mc', 'qs': [
        {'stem': s, 'o': ['1', '2', '3', '4'], 'a': a, 'e': '說話者 %d：%s' % (a + 1, t35[a][0])} for s, a in who]},
    {'type': 'script', 'title': 'T3.5 錄音稿（分 4 人，每人一段原音）', 'orig': T(5), 'lines': ['%d  %s' % (i + 1, l[0]) for i, l in enumerate(t35)]},
    {'type': 'list', 'items': [{'en': l[0], 'zh': '說話者 %d' % (i + 1), 'orig': C5[i]} for i, l in enumerate(t35)]},
    {'h': '2. What did you do last night?', 'type': 'text', 'html': P('用上面的句型說說你昨晚做了什麼：I didn\'t do much. ／ I had an early night. ／ I didn\'t get home till … ／ I did some stuff on the computer.')},
    {'h': '3. Discussing grammar　Which tense is used and why?', 'type': 'qa', 'hide': True, 'num': True,
     'items': [{'q': q, 'as': [{'en': ae, 'zh': a}]} for (q, a), ae in zip(dg, dge)]},
    {'h': '4. A newspaper story　Put the verbs in the correct past tense, active or passive.', 'type': 'gap',
     'items': [{'t': t, 'e': e} for t, e in smash]},
    {'type': 'script', 'title': 'T3.6 錄音稿　SMASH!', 'orig': T(6), 'lines': smash_s},
    {'h': '5. T3.7 Radio news. What do you learn that wasn\'t in the newspaper article?', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'New information in the interview', 'as': [
            {'en': 'The man is called Nick Flynn, and the vases were worth £100,000.'},
            {'en': 'He was coming down the stairs looking at the pictures when he slipped. The stairs are very shiny, it had been raining, and his shoes were a bit wet.'},
            {'en': "He'd seen the vases lots of times before but hadn't really paid them any attention."},
            {'en': "He's been banned from the museum — the director sent him a letter. He used to go twice a week."}]}]},
    {'type': 'script', 'title': 'T3.7 錄音稿', 'orig': T(7), 'lines': t37},
    {'h': '6. Dictation　T3.8', 'type': 'text', 'html': P('T3.8 原版錄音 Drive 上沒有。下面是 TTS 版：先不要看字，只按 🔊 聽一句寫一句，寫完再展開對答案。')},
    {'type': 'list', 'fold': '聽寫原文（4 句）', 'items': [{'en': s} for s in dict_s]},
]}

# ------------------------------------------------------------------ Vocabulary: spelling and pronunciation
hom = [('male', 'mail'), ('blew', 'blue'), ('piece', 'peace'), ('where', 'wear|ware'), ('caught', 'court'),
       ('week', 'weak'), ('hole', 'whole'), ('pair', 'pear|pare'), ('allowed', 'aloud'), ('weight', 'wait')]
phon = [('/piːs/ [Peace|peace] is the opposite of /wɔː/ [war].', ''), ("I'm not /əlaʊd/ [allowed] to /weə/ [wear] make-up.", ''),
        ("I'd like a /peə/ [pair] of /bluː/ [blue] jeans, please.", ''), ('I /wɔː/ [wore] the same socks for a /həʊl/ [whole] /wiːk/ [week].', ''),
        ('I had to /weɪt/ [wait] in the rain and I /kɔːt/ [caught] the /fluː/ [flu].', '')]
rhyme = [('love / move / glove', 'move', 'love, glove /ʌv/；move /uːv/'), ('some / home / come', 'home', 'some, come /ʌm/；home /əʊm/'),
         ('dear / fear / pear', 'pear', 'dear, fear /ɪə/；pear /eə/'), ('lost / most / post', 'lost', 'most, post /əʊst/；lost /ɒst/'),
         ('meat / cheat / great', 'great', 'meat, cheat /iːt/；great /eɪt/'), ('boot / shoot / foot', 'foot', 'boot, shoot /uːt/；foot /ʊt/'),
         ('eight / weight / height', 'height', 'eight, weight /eɪt/；height /aɪt/'), ('blood / wood / flood', 'wood', 'blood, flood /ʌd/；wood /ʊd/'),
         ('flower / power / lower', 'lower', 'flower, power /aʊə/；lower /əʊə/')]
vow = [('/uː/　t[oo]th　tr[u]th　j[ui]ce　thr[ough|ew]', 'thr___ 可以是 through 或 threw'),
       ('/ɔː/　c[augh]t　d[aw]n　w[ar|ore]　fl[oor]', 'w___ 可以是 war 或 wore'),
       ('/ɜː/　[ear]th　w[or]ld　b[ur]n　f[ur|ir]', 'f___ 可以是 fur 或 fir'),
       ('/eə/　t[ear]　f[air|are]　squ[are]　th[ere|eir]', 'tear（撕破）、fair/fare、square、there/their')]
lost = [('different', '/ˈdɪfrənt/', 'e'), ('several', '/ˈsevrəl/', 'e'), ('business', '/ˈbɪznəs/', 'i'), ('restaurant', '/ˈrestrɒnt/', 'au'),
        ('marriage', '/ˈmærɪdʒ/', 'a（-iage 只唸 /ɪdʒ/）'), ('interesting', '/ˈɪntrəstɪŋ/', 'e'), ('vegetable', '/ˈvedʒtəbl/', 'e'),
        ('temperature', '/ˈtemprətʃə/', 'e'), ('secretary', '/ˈsekrətri/', 'a')]
silent = [('foreign　sign', 'g：forei(g)n, si(g)n'), ('climb　bomb', 'b：clim(b), bom(b)'), ('neighbour　weigh', 'gh：nei(gh)bour, wei(gh)'),
          ('honest　hour', 'h：(h)onest, (h)our'), ('knee　knock', 'k：(k)nee, (k)nock'), ('psychology　psychiatrist', 'p：(p)sychology, (p)sychiatrist')]
voc = {'id': 's3', 'title': '④ Vocabulary　Spelling and pronunciation', 'blocks': [
    {'h': '1. T3.9 What do these words tell you about English spelling and pronunciation?', 'type': 'list', 'items': [
        {'en': 'good, food, blood', 'zh': '/gʊd/ /fuːd/ /blʌd/　同樣拼 oo，三種唸法'},
        {'en': 'road, rode, rowed', 'zh': '/rəʊd/　三種拼法，同一個音'}]},
    {'type': 'text', 'html': P('結論：英文的拼字和發音不一定對應——同樣的字母可以有不同的音，同樣的音也可以有不同的拼法。T3.9 原版錄音 Drive 上沒有，這裡用 TTS。')},
    {'h': '2. T3.10 Words that sound the same', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'Write the words you hear. What do they have in common?', 'as': [
            {'en': 'knew / new, read / red, wore / war, threw / through, flew / flu'},
            {'en': 'They are homophones: different spelling and meaning, same pronunciation.', 'zh': '同音異義字'}]}]},
    {'type': 'script', 'title': 'T3.10 錄音（課本錄音稿只列出答案）', 'orig': T(10), 'lines': ['knew / new', 'read / red', 'wore / war', 'threw / through', 'flew / flu']},
    {'h': '3. Write another word with the same pronunciation.', 'type': 'gap',
     'items': [{'t': '%s → [%s]' % (a, b), 'e': '課本示範' if i == 0 else ''} for i, (a, b) in enumerate(hom)]},
    {'type': 'text', 'html': P('課本插圖的標題 <i>The postman brought the male.</i> 就是在玩 mail／male 同音的笑話。')},
    {'h': '4. Write the correct spelling of the words in phonemic script.', 'type': 'gap',
     'items': [{'t': t} for t, e in phon]},
    {'h': '5. Spelling　Which word does NOT rhyme?（課本問哪兩個押韻）', 'type': 'mc', 'note': 'T3.11 原版錄音是整段（9 組依序唸）。',
     'qs': [{'stem': '%d  %s' % (i + 1, s), 'o': s.split(' / '), 'a': s.split(' / ').index(x), 'e': e} for i, (s, x, e) in enumerate(rhyme)]},
    {'type': 'script', 'title': 'T3.11 錄音', 'orig': T(11), 'lines': ['%d  %s' % (i + 1, s) for i, (s, x, e) in enumerate(rhyme)]},
    {'h': '6. Same vowel sound, different spellings. Spell the words.', 'type': 'gap',
     'noFull': True, 'items': [{'t': t, 'e': e} for t, e in vow], 'note': '第一列是課本示範（tooth, truth）。'},
    {'h': '7. Lost sounds　Cross out the lost sounds.　(T3.12)', 'type': 'list',
     'items': [{'en': w, 'zh': '%s　不唸的字母：%s' % (p, l), 'orig': C12[i]} for i, (w, p, l) in enumerate(lost)]},
    {'type': 'text', 'html': P('課本例子：choc(o)late /ˈtʃɒklət/ 兩個音節，不是三個；comf(or)table /ˈkʌmftəbl/ 三個音節，不是四個。')},
    {'h': '8. Silent letters　(T3.13)', 'type': 'list',
     'items': [{'en': w.replace('　', ', '), 'zh': '不發音：' + e, 'orig': C13[i]} for i, (w, e) in enumerate(silent)]},
]}

# ------------------------------------------------------------------ Reading: Romeo and Juliet
rj = [('Many years ago, in the ancient Italian city of Verona, there were two very rich but warring families, the Montagues and the Capulets. They had hated each other for so long that no one could remember how the feud had started. Fights often used to break out in the streets.',
       [('Tybalt', 'Peace! I hate the word, as I hate hell, all Montagues, and thee!', 'Peace? I hate the word peace like I hate hell, all Montagues, and you.')]),
      ("Lord Capulet was planning a celebration for his daughter, Juliet. Romeo, Lord Montague's son, went to the party uninvited. He saw Juliet and fell instantly in love! They touched hands. They talked. They kissed. Only then did they discover their families were enemies!",
       [('Romeo', "Did my heart love till now? For I ne'er saw true beauty till this night.", 'Did my heart ever love before now? Because I never saw true beauty before tonight.'),
        ('Juliet', 'My only love sprung from my only hate, ...', 'The only man I love is the son of the only man I hate!')]),
      ('That night Juliet stood on her balcony and declared her love for Romeo. Romeo had climbed up a wall and was listening. They swore eternal love to each other, and promised to marry in secret the next day.',
       [('Juliet', "O Romeo, Romeo, wherefore art thou Romeo? Deny thy father, and refuse thy name ... What's Montague? ... A rose by any other word would smell as sweet.",
         "Oh, Romeo, Romeo, why are you a Montague? Forget your father and give up your name. ... What's a Montague anyway? ... A rose would smell just as sweet if it was called any other name.")]),
      ('As dawn broke, Romeo raced to Friar Laurence and begged him to marry them. The Friar agreed, hoping this would unite the families. That afternoon, Juliet joined Romeo, and the lovers were wed. They parted, but planned to spend that night together.',
       [('Romeo', "My heart's dear love is set on the fair daughter of rich Capulet.", 'I have fallen in love with the beautiful daughter of rich Capulet.'),
        ('Friar Laurence', "... This alliance may so happy prove, to turn your households' rancour to pure love.", 'This marriage may be lucky enough to turn the hatred between your families into pure love.')]),
      ("Returning to Verona, Romeo found his friends, Benvolio and Mercutio, being attacked by Tybalt, Juliet's cousin. Romeo tried to stop the fight. He failed, and Mercutio was killed. Romeo had to take revenge! He fought Tybalt and killed him.",
       [('Romeo', "Now, Tybalt, ... Mercutio's soul is ... above our heads, either thou or I, or both, must go with him.", "Now, Tybalt, ... Mercutio's soul is above our heads. Either you, or I, or both of us have to join him."),
        ('Tybalt', 'Thou wretched boy ... shalt with him hence.', 'You, wretched boy, are going with him now.')]),
      ('The Prince, hearing of the deaths, banished Romeo from Verona. Poor Juliet! Her husband had killed her cousin, and now he was exiled. She was desperate. Her nurse brought Romeo to Juliet so they could be together one last time.',
       [('Nurse', "I'll find Romeo to comfort you ...", "I'll find Romeo to comfort you."),
        ('Juliet', 'O find him ... and bid him come to take his last farewell.', 'Oh, find him! ... And tell him to come and say his last goodbye.')]),
      ('Next morning the lovers could hardly bear to part. When would they meet again? More disaster was to come. Juliet learned that her father had agreed to give her in marriage to a nobleman, Paris. How could she tell her father she had already married Romeo?',
       [('Juliet', "O, think'st thou we shall ever meet again?", "Oh, do you think we'll ever meet again?"),
        ('Romeo', 'I doubt it not; and all these woes shall serve for sweet discourses in our times to come.', 'I have no doubt. All these troubles will give us stories to tell in our future life together.')]),
      ("Juliet ran to Friar Laurence for help. The Friar gave her a sleeping potion to make her appear dead for forty-two hours, so she couldn't marry Paris. The Friar would tell Romeo the plan, and he would arrive as she was waking up. They could then escape together.",
       [('Friar Laurence', 'Take thou this vial, ... and this liquor drink ... no pulse ... no breath shall testify thou livest ... two and forty hours ...', 'Take this small bottle and drink the liquid. No pulse or breath will show you are alive for forty-two hours.'),
        ('Juliet', 'Give me! ... Love give me strength.', 'Give it to me! Love will give me strength.')]),
      ("Juliet returned home and pretended to agree to the marriage. She took the drug. The next day, everyone thought she was dead. She was carried to the family tomb, from where, according to the Friar's plan, Romeo would rescue her.",
       [('Juliet', "Romeo, Romeo, Romeo! Here's drink — I drink to thee.", "Romeo, Romeo, Romeo! Here's a drink. I drink to you."),
        ('Nurse', 'O hateful day! Never was seen so black a day as this. O woeful day! ...', 'Oh hateful day! There has never been so black a day as today. Oh painful day!')]),
      ("But Romeo never received the Friar's letter. Thinking that his beloved Juliet had died, he bought poison and went to the tomb. He saw his beautiful, lifeless Juliet. He would never leave her side. He kissed her, and drank the poison.",
       [('Romeo', "Eyes, look your last. Arms, take your last embrace ... Here's to my love! O true Apothecary, thy drugs are quick. Thus with a kiss I die.",
         "Eyes, look for the last time! Arms, make your last embrace! ... Here's to my love! Oh, honest pharmacist! Your drugs work quickly. So I die with a kiss.")]),
      ("Juliet woke up to see Romeo lying dead beside her. She wept and kissed him again and again, hoping that the poison on his lips would kill her too. Finally she took his dagger and, stabbing herself, fell dead upon her husband's body.",
       [('Juliet', "What's here? A cup closed in my true love's hand? Poison, I see ... I will kiss thy lips ... some poison doth hang on them to make me die ... Thy lips are warm! Oh happy dagger! Let me die!",
         "What's this here? A cup, closed in my true love's hand? Poison, I see ... I will kiss your lips. Some poison is still on your lips. Your lips are warm. Oh happy dagger! Let me die!")]),
      ("The families of the Montagues and the Capulets arrived at the tragic scene. They were overwhelmed with grief, and horrified at the pain that their families' hatred had caused. Thus they buried their feud, along with their precious children, Romeo and his sweet Juliet.",
       [('Prince', 'For never was a story of more woe than this of Juliet and her Romeo.', 'There never was a more tragic story than the story of Juliet and her Romeo.')])]
rq1 = [('Why did the Montagues and the Capulets hate each other?', "Nobody knew — they had hated each other for so long that no one could remember how the feud had started."),
       ("Why wasn't it a good idea for Romeo to go to the Capulets' party?", "Because the Capulets were his family's enemies, and he went uninvited."),
       ('What happened when Romeo and Juliet first met?', 'They fell instantly in love. They touched hands, talked and kissed — and only then discovered their families were enemies.'),
       ("Why was Juliet upset about Romeo's name?", 'Because he was a Montague, the son of her family\'s enemy.'),
       ('How long had they known each other when they decided to get married?', 'Only a few hours — they met at the party and promised to marry the next day.'),
       ('Why did Friar Laurence agree to marry them?', 'He hoped the marriage would unite the two families.'),
       ('Why did Romeo try to stop the fight?', "His friends were being attacked, and Tybalt was now his wife's cousin, so he didn't want to fight him."),
       ('Why was Juliet desperate?', 'Her husband had killed her cousin, and now he was exiled from Verona.')]
rq2 = [("What couldn't Juliet tell her father?", 'That she had already married Romeo.'),
       ("What was the Friar's plan?", "Juliet would drink a sleeping potion and appear dead for forty-two hours, so she couldn't marry Paris. The Friar would tell Romeo, and Romeo would arrive as she was waking up so they could escape together."),
       ('Which part of the plan worked?', 'The potion worked: everyone thought she was dead, and she was carried to the family tomb.'),
       ('What went wrong with the plan?', "Romeo never received the Friar's letter."),
       ('Why did Romeo kill himself?', 'He thought Juliet had really died.'),
       ('Why did Juliet kill herself?', 'She woke up and found Romeo lying dead beside her.'),
       ('How did their families feel at the end?', "They were overwhelmed with grief and horrified at the pain their hatred had caused, so they ended the feud.")]
panels = []
for i, (story, lines) in enumerate(rj):
    panels.append({'type': 'img', 'src': 'img/rj%02d.jpg' % (i + 1), 'caption': 'Part %d' % (i + 1)})
    panels.append({'type': 'list', 'items': [{'en': story, 'zh': '故事 %d' % (i + 1)}] +
                   [{'en': who_ + ': ' + old, 'zh': '現代英文：' + new} for who_, old, new in lines]})
read = {'id': 's4', 'title': '⑤ Reading　A Shakespearean tragedy — Romeo and Juliet', 'blocks': [
    {'h': '1–2. What do you know about Shakespeare and the story?', 'type': 'img', 'src': 'img/montagues.jpg', 'caption': 'The Montagues：Lord Montague, Romeo (son of Montague), Mercutio (Romeo\'s best friend)'},
    {'type': 'img', 'src': 'img/capulets.jpg', 'caption': "Benvolio (Romeo's cousin), Friar Laurence (a priest), The Prince, Paris (a nobleman, suitor of Juliet), Juliet's nurse, Tybalt (Juliet's cousin), Juliet (daughter of Capulet), Lord Capulet"},
    {'type': 'text', 'html': P('How did people at that time decide who to marry? Who made the decision?',
                               '參考：在莎士比亞的時代（16 世紀末），貴族的婚事通常由父母、尤其是父親決定，看的是家族利益與財富，不太看當事人是否相愛——所以 Lord Capulet 可以直接把 Juliet 許配給 Paris。（我補充的）')},
    {'h': '故事 1–12（每格：圖、故事文字、莎士比亞原句＋現代英文）', 'type': 'text',
     'html': P('T3.14（演員唸莎士比亞台詞）原版錄音 Drive 上沒有，這裡用 TTS。灰色小字是課本 p148 的現代英文版本。')},
] + panels + [
    {'h': '3. Read 1–6. Answer the questions.', 'type': 'qa', 'hide': True, 'num': True, 'note': '答案是我依課文寫的。',
     'items': [{'q': q, 'as': [{'en': a}]} for q, a in rq1]},
    {'h': '4. Read 7–12. Answer the questions.', 'type': 'qa', 'hide': True, 'num': True,
     'items': [{'q': q, 'as': [{'en': a}]} for q, a in rq2]},
    {'h': '6. Retell the story using the pictures.', 'type': 'text',
     'html': P('看上面 12 張圖、蓋住文字，用過去式把故事講一遍。可以用到的句型：<i>They had hated each other for so long that …</i>（過去完成）／ <i>Romeo had climbed up a wall and was listening.</i>（過去完成＋過去進行）／ <i>Fights often used to break out …</i>（used to）')},
    {'h': 'What do you think?', 'type': 'list', 'noTts': False, 'items': [
        {'en': 'Whose fault was the tragedy?'},
        {'en': 'In the play, Juliet was just thirteen. Do you think this is too young to fall in love?'},
        {'en': 'Shakespeare wrote comedies, tragedies, and history plays. What titles do you know? Do you know any of the stories?',
         'zh': '例：喜劇 A Midsummer Night\'s Dream, Twelfth Night；悲劇 Hamlet, Macbeth, Othello, King Lear；歷史劇 Henry V, Richard III'}]},
]}

# ------------------------------------------------------------------ Listening: first time I fell in love
quotes = ["People ask what love is. If you have to ask, you don't know.", 'Love is a kind of madness.', 'Love is blind.',
          "When you're in love, 1 + 1 = everything, and 2 − 1 = nothing.", 'Love is what is left when being in love has burned away.',
          'Love is the most beautiful of dreams and the worst of nightmares.']
sarah = ["The first time I fell in love was when I was 13. It was with a boy called Max. We were on a school trip, a geography trip, so a whole group of us were living together for a week.",
         "I'd never really noticed this boy before, because we used to go around with different people, but I suddenly started looking at him, and I remember thinking, 'Hmm! You're nice!', and I couldn't understand why I hadn't looked at him before.",
         'He was very quiet, and he had dark eyes that seemed to see everything, and he made me go all weak at the knees. We kind of started going out. When we held hands, it was electric!',
         "And the first time we kissed, I'd never felt anything like it in my life! Wow! I don't think he felt the same passion as me. He was very cool about everything. It only lasted a few months. Then he went back to his friends, and I went back to mine."]
tommy = ["T: Well, I fell in love with a girl called Emma, but it didn't last very long.", 'I: How long did it last?', "T: Well ... about two weeks. It all ended last Friday.",
         'I: Oh, dear! What happened last Friday?', "T: I decided that I'd had enough of being in love. I didn't like the feeling.", 'I: Was Emma upset?',
         "T: Not really. She didn't know anything about it.", 'I: What?', "T: No. I hadn't told her that I was in love with her, so she didn't know that it had ended.",
         'I: Was it so bad?', "T: Oh, yes. I couldn't sleep, I used to get this funny feeling here in my tummy when I saw her coming, and my heart went bang, bang, bang. It was horrible!",
         'I: So how did you manage to stop loving her?', "T: Well, I'm only 9, and I figured that I'm too young to only love one person for the rest of my life.",
         "I: Fair enough. I'm glad you didn't hurt her feelings.", "T: I'm glad it's all over."]
james = ["Well, I've only been in love once in my life, and that was when I was 22. I'd had other girlfriends, of course, but it was never more than that. Just a girlfriend.",
         "And then I met this other girl, Ruth, and my whole life just turned upside down. I remember thinking at the time that I'd never felt anything like it. Nothing looked the same, felt the same, life had never been so amazing, so colourful.",
         "I wanted to do everything — climb mountains, fly like a bird, stay up all night — life was far too amazing to sleep. It's funny, I never used to care what I looked like, but suddenly I started to care. I wanted to look good for this girl in my life.",
         "I felt that I hadn't really lived until that moment, until I'd met her and fallen in love. Thank goodness she felt the same! We're still together. Thirty years and four kids later. Amazing, huh?"]
chart = [('How old was he/she?', '13', '9', '22'),
         ('Who did he/she fall in love with?', 'Max, a boy at her school (on a geography trip)', 'Emma, a girl', 'Ruth'),
         ('Was it a pleasurable experience?', 'Yes — holding hands was electric; she\'d never felt anything like it.', "No — he couldn't sleep, had a funny feeling in his tummy, his heart went bang, bang, bang. It was horrible!", 'Yes — life had never been so amazing, so colourful.'),
         ('Was the love reciprocated?', "Not really — he didn't feel the same passion; he was very cool about everything.", "No — she didn't even know about it.", 'Yes — she felt the same.'),
         ('How did it end?', 'After a few months he went back to his friends and she went back to hers.', "After two weeks he decided he'd had enough — he's too young to love one person for the rest of his life.", "It didn't end — they're still together after thirty years and four kids.")]
lis = {'id': 's5', 'title': '⑥ Listening and speaking　The first time I fell in love', 'blocks': [
    {'h': '1. What do you understand by these quotations?', 'type': 'list', 'items': [{'en': q} for q in quotes]},
    {'h': '2–3. T3.15 Three people. Complete the chart.', 'type': 'qa', 'hide': True, 'num': True, 'note': 'T3.15 原版錄音 Drive 上沒有；答案依錄音稿整理。',
     'items': [{'q': q, 'as': [{'en': 'Sarah: ' + s}, {'en': 'Tommy: ' + t}, {'en': 'James: ' + j}]} for q, s, t, j in chart]},
    {'type': 'script', 'title': 'T3.15 錄音稿　Sarah' + NOAUDIO, 'lines': sarah},
    {'type': 'script', 'title': 'T3.15 錄音稿　Tommy（T = Tommy, I = Interviewer）', 'lines': tommy},
    {'type': 'script', 'title': 'T3.15 錄音稿　James', 'lines': james},
    {'h': '4. What are some of the effects of being in love that the people describe?', 'type': 'list', 'items': [
        {'en': 'He made me go all weak at the knees.', 'zh': 'Sarah（課本示範）腿軟'},
        {'en': 'When we held hands, it was electric!', 'zh': 'Sarah 像觸電'},
        {'en': "I couldn't sleep.", 'zh': 'Tommy 睡不著'},
        {'en': 'I used to get this funny feeling here in my tummy when I saw her coming.', 'zh': 'Tommy 肚子怪怪的'},
        {'en': 'My heart went bang, bang, bang.', 'zh': 'Tommy 心跳很快'},
        {'en': 'My whole life just turned upside down.', 'zh': 'James 整個人生翻轉'},
        {'en': 'Life was far too amazing to sleep.', 'zh': 'James 興奮到不想睡'},
        {'en': 'I never used to care what I looked like, but suddenly I started to care.', 'zh': 'James 開始在意外表'}]},
    {'h': 'What do you think?', 'type': 'list', 'items': [
        {'en': 'Psychologists say we fall in love with a person with whom we can form a whole, like yin and yang in Chinese philosophy. Do you agree?'},
        {'en': 'Who do we fall in love with? Someone like ourselves, or someone different? Do opposites attract?'},
        {'en': "'The course of true love never did run smooth.' (Shakespeare — A Midsummer Night's Dream) Think of couples who didn't have an easy romance. What happened to them?"},
        {'en': 'What couples do you know who are well-suited? Why do they go well together?'}]},
]}

# ------------------------------------------------------------------ Everyday English
t316 = [('A', "So, what do you think of Meg's new boyfriend? He's really great, isn't he?"), ('B', "Definitely! I think he's absolutely fantastic!"),
        ('A', 'Mmm. Me too. I just love the stories he tells.'), ('B', "So do I. He's very funny. I really like his sense of humour."),
        ('A', "They get on so well together, don't they?"), ('C', "Well, maybe. He's quite nice, but I don't think that he's the one for her."),
        ('B', "That's rubbish! They absolutely adore each other!"), ('C', "Mmm. I'm not so sure."), ('B', "Come on! You're just jealous. You've always fancied her."),
        ('C', "Actually, that's not true at all. But I quite like her sister.")]
tags = [("We had a great time in Paris, [didn't we]?", '課本示範'), ("The weather was lovely, [wasn't it]?", 'was → wasn\'t'),
        ("The French really love their food, [don't they]?", '一般動詞現在式 → don\'t'), ("It's a lovely day today, [isn't it]?", "It's = It is → isn't"),
        ("Alice and Tom are a really lovely couple, [aren't they]?", "are → aren't"), ("Tom earns so much money, [doesn't he]?", "earns → doesn't"),
        ("They want to get married, [don't they]?", "want → don't")]
strong = [("She's quite nice.", "She's absolutely wonderful!"), ('The film was good.', 'The film was just brilliant!'), ("The hotel's all right.", "The hotel's really fabulous!"),
          ('I like dark chocolate.', 'I absolutely adore dark chocolate.'), ('I quite like Peter.', 'I really love Peter.'), ("The book wasn't very good.", 'The book was absolutely awful!'),
          ("I don't like noisy bars.", "I just can't stand noisy bars!")]
ee = {'id': 's6', 'title': '⑦ Everyday English　Giving opinions', 'cont': '連續播放 T3.17', 'blocks': [
    {'h': '1. T3.16 What is it about? Which two people agree with each other?', 'type': 'script', 'open': True, 'title': 'T3.16 Giving opinions', 'orig': T(16),
     'lines': ['%s: %s' % x for x in t316]},
    {'type': 'qa', 'hide': True, 'items': [
        {'q': 'What is it about?', 'as': [{'en': "Meg's new boyfriend — what the three friends think of him."}]},
        {'q': 'Which two people agree with each other?', 'as': [{'en': 'A and B. C doesn\'t agree — he doesn\'t think the boyfriend is the one for Meg.'}]}]},
    {'h': '2. Listen again. Answer the questions.', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'A and B agree with each other. What are their actual words?', 'as': [{'en': 'Definitely! / Me too. / So do I.'}]},
        {'q': "He's really great, isn't he? / They get on so well together, don't they? Is A really asking for information?",
         'as': [{'en': 'No. She just wants the others to agree with her, so the intonation falls.', 'zh': '附加問句語調下降 = 希望對方同意；上揚才是真的在問'}]}]},
    {'h': '3. Complete these question tags.　(T3.17)', 'type': 'gap',
     'items': [{'t': t, 'e': e, 'orig': C17[i]} for i, (t, e) in enumerate(tags)]},
    {'h': 'Spoken English　Making an opinion stronger', 'type': 'list', 'items': [
        {'en': "It's good. → It's very good. → It's really good.", 'zh': 'very, really, just, absolutely 讓意見更強烈'},
        {'en': "It's bad! → It's just awful! → It's absolutely awful!"},
        {'en': "He's really great, isn't he?", 'zh': '副詞修飾形容詞'},
        {'en': "I really don't like his sense of humour.", 'zh': '副詞修飾動詞'}]},
    {'type': 'text', 'html': P('對話裡的其他例子：absolutely fantastic、just love、very funny、really like、absolutely adore、quite nice（quite 反而是把語氣變弱）、just jealous、not true at all。注意 absolutely 通常配「極端」形容詞（fantastic, wonderful, awful），不說 absolutely good。')},
    {'h': '4. Make these opinions stronger.　(T3.18)', 'type': 'qa', 'hide': True, 'num': True, 'note': '用很寬的音域、聽起來很熱情；第 1 題是課本示範。',
     'items': [{'q': a, 'as': [{'en': b}], 'orig': C18[i]} for i, (a, b) in enumerate(strong)]},
    {'h': '5–6. Write down some opinions, then ask for and give opinions in pairs.', 'type': 'list', 'items': [
        {'en': 'I saw that new film last week.'}, {'en': 'Oh! What did you think of it?'}, {'en': 'Great! I really enjoyed it. The acting was just amazing!'}]},
    {'type': 'text', 'html': P('題目：the last film you saw ／ something in today\'s news ／ the weather ／ the clothes that someone is wearing today ／ what a celebrity is doing at the moment ／ a programme on TV。寫好可以貼給我幫你改。')},
]}

# ------------------------------------------------------------------ Writing
farmer = P('There was once an old, dying farmer (1) ______. Before he died he wanted to teach his three sons how to be good farmers. So he called them to his bedside and said, \'My boys, I have an important secret to tell you: there is a great treasure buried in the vineyard. Promise me that you will look for it when I am dead.\'',
           'The sons gave their promise and (2) ______ they began looking for the treasure. They worked very hard in the hot sun (3) ______. They pictured boxes of gold coins, diamond necklaces, and other such things. (4) ______ but they found not a single penny. They were very upset (5) ______. However, a few months later the grapes started to appear on the vines. Their grapes were the biggest and best in the neighbourhood and they sold them for a lot of money. Now the sons understood (6) ______ and they lived happily ever after.')
clauses = ['a  as soon as their father had died', 'b  who had worked hard in his vineyard all his life', 'c  what their father had meant by the great treasure',
           'd  and while they were working they thought about what their father had said', 'e  because they felt that all their hard work had been for nothing',
           'f  Soon they had dug up every inch of the vineyard']
emp = [('There was once an emperor [who] lived in a palace.', ''), ('He had three daughters [but] no sons.', ''), ('He wanted his daughters to marry [before] he died.', ''),
       ("He found three princes. [However,|However] his daughters didn't like them.", ''), ('They refused to marry the princes, [so] the emperor became very angry.', ''),
       ('He said they must get married [as soon as] they were sixteen years old.', ''), ('The three daughters ran away [during] the night and found work on a farm.', ''),
       ("They fell in love with the farmer's sons [while] they were working there.", ''), ('They married the sons [when] they were sixteen.', '')]
wr = {'id': 's7', 'title': '⑧ Writing　Telling a story (1) — Linking ideas', 'blocks': [
    {'h': '1. Read the story. Look at the picture. Who are the people?', 'type': 'img', 'src': 'img/farmer.jpg', 'caption': 'The Farmer and his Sons'},
    {'type': 'text', 'html': '<h4>The Farmer and his Sons</h4>' + farmer},
    {'h': '2. Where do clauses a–f go in the story?', 'type': 'match', 'left': ['(%d)' % i for i in range(1, 7)], 'right': clauses, 'ans': [1, 0, 3, 5, 4, 2], 'spkLeft': False},
    {'type': 'list', 'fold': '完整故事（填好之後）', 'items': [{'en': x} for x in [
        'There was once an old, dying farmer who had worked hard in his vineyard all his life.',
        'The sons gave their promise and as soon as their father had died they began looking for the treasure.',
        'They worked very hard in the hot sun and while they were working they thought about what their father had said.',
        'Soon they had dug up every inch of the vineyard but they found not a single penny.',
        'They were very upset because they felt that all their hard work had been for nothing.',
        'Now the sons understood what their father had meant by the great treasure and they lived happily ever after.']]},
    {'h': '3–4. The Emperor and his Daughters　Complete the lines using a linking word.', 'type': 'img', 'src': 'img/emperor.jpg', 'caption': 'The Emperor and his Daughters'},
    {'type': 'gap', 'bank': ['before', 'as soon as', 'while', 'during', 'when', 'but', 'However,', 'so', 'who'], 'items': [{'t': t} for t, e in emp],
     'note': '每個字只用一次。during + 名詞（the night）；while + 句子（they were working）。'},
    {'h': '5. In what ways are the lines below different from the ones in exercise 3?', 'type': 'list', 'items': [
        {'en': 'There was once an old emperor who lived in an enormous, golden palace in the middle of the city Ping Chong. He had three beautiful daughters, but unfortunately no sons ...'}]},
    {'type': 'text', 'html': P('差別：加了形容詞（old, enormous, golden, beautiful）、地點細節（in the middle of the city Ping Chong）、副詞（unfortunately），句子連在一起不再是一行一句。照這個方式把整個故事改寫得更生動。')},
    {'h': '6. Write a folk tale or fairy story that you know (about 200 words).', 'type': 'text',
     'html': P('開頭：<i>There was/were once …</i>　結尾：<i>… and they lived happily ever after.</i>', '可以寫中文民間故事（例如牛郎織女、白蛇傳）。寫好貼給我幫你改，特別注意過去式、過去完成式和連接詞。')},
]}

# ------------------------------------------------------------------ Grammar reference
gr = {'id': 's8', 'title': '⑨ Grammar Reference 3.1–3.7', 'blocks': [
    {'h': '3.1 Past tenses', 'type': 'list', 'items': [
        {'en': 'When Andrea arrived at work at 9.00 ...', 'zh': '以 9:00 為基準點'},
        {'en': '... her secretary had opened the post.', 'zh': '過去完成：9:00 之前已經開完信'},
        {'en': '... her secretary was opening the post.', 'zh': '過去進行：9:00 那時正在開信'},
        {'en': '... her secretary opened the post.', 'zh': '過去簡單：她到了以後秘書才開信'}]},
    {'h': '3.2 Past Simple', 'type': 'table', 'head': ['用法', '例句'], 'rows': [
        ['過去已完成的動作', 'We met in 2000.<br>I went to Manchester last week.<br>John left two minutes ago.'],
        ['故事中一個接一個的動作', 'Mary walked into the room and stopped. She listened carefully. She heard a noise coming from behind the curtain. She threw the curtain open, and then she saw ...'],
        ['過去的狀態或習慣（常可換成 used to）', 'When I was a child, we lived in a small house by the sea. Every day I walked for miles on the beach with my dog.']]},
    {'type': 'text', 'html': P('-ed 拼法：一般加 -ed（worked）；e 結尾加 -d（liked）；單音節「一母音＋一子音」重複子音（stopped, planned）；-y／-w 不重複（played, showed）；雙音節重音在後要重複（preˈferred, adˈmitted），重音在前不重複（ˈentered, ˈvisited）；子音＋y 改 -ied（carried），母音＋y 直接加（enjoyed）。',
                              '常搭配的時間：last night, two days ago, yesterday morning, in 2001, in summer, when I was young。')},
    {'h': '3.3 Past Continuous（was/were + -ing）', 'type': 'table', 'head': ['用法', '例句'], 'rows': [
        ['過去某一時間點前後正在進行', 'At seven o\'clock this morning I was having my breakfast.<br>You made a lot of noise last night. What were you doing?'],
        ['描述（場景、穿著）', 'Jan looked beautiful. She was wearing a green cotton dress. Her eyes were shining in the light of the candles that were burning nearby.'],
        ['被打斷的動作', 'When the phone rang, I was having a shower.<br>While we were playing tennis, it started to rain.'],
        ['沒做完的動作', 'I was reading a book during the flight. (I didn\'t finish it.)<br>I watched a film during the flight. (the whole film)']]},
    {'h': '3.4 Past Simple or Past Continuous?', 'type': 'list', 'items': [
        {'en': 'No. I stayed at home and watched the football.', 'zh': '過去簡單：完整的事實'},
        {'en': 'No, I was watching the football at home.', 'zh': '過去進行：強調那段時間在做'},
        {'en': 'What were you doing when the accident happened? — I was shopping.', 'zh': '問事件「之前／當時」'},
        {'en': 'What did you do when you saw the accident? — I phoned the police.', 'zh': '問事件「之後」'}]},
    {'h': '3.5 used to', 'type': 'list', 'items': [
        {'en': 'I used to read comics when I was a kid.', 'zh': '過去的習慣或狀態，現在已經沒有'},
        {'en': 'My dad and I used to play football together.'},
        {'en': 'Did you use to read comics when you were a child?', 'zh': '疑問、否定用 use to（沒有 d）'},
        {'en': "This town didn't use to be a nice place to live, but then it changed."}]},
    {'h': '3.6 Past Perfect（had + p.p.）', 'type': 'table', 'head': ['用法', '例句'], 'rows': [
        ['表示一件事發生在另一件過去的事之前', 'When I got home, I found that someone had broken into my apartment and had stolen my DVD player.<br>I didn\'t go to the cinema because I\'d seen the film before.'],
        ['不照時間順序說故事', 'Sue met Pete at university. They were together for six years. They divorced last month.（照順序）<br>Sue and Pete divorced last month. They\'d met at university, and had been together for six years.'],
        ['比較', 'When I got to the party, Peter went home. (= First I arrived, then Peter left.)<br>When I got to the party, Peter had gone home. (= First Peter left, then I arrived.)'],
        ['Past Perfect Continuous：較長或反覆的動作', "We were exhausted because we'd been driving all day."]]},
    {'type': 'text', 'html': P('疑問：Where had you been before?　簡答：Had he already left? — Yes, he had. / No, he hadn\'t.')},
    {'h': '3.7 Past tenses in the passive', 'type': 'table', 'head': ['形式', '例句'], 'rows': [
        ['Past Simple passive：was/were + p.p.', 'The museum was opened in 1987.<br>We were burgled last night.<br>The bridge was built in 1876.（完成的過去動作）'],
        ['Past Continuous passive：was/were being + p.p.', 'The vase was being restored.<br>The bomb was being defused when it exploded.（被打斷的動作）'],
        ['Past Perfect passive：had been + p.p.', "The house had been redecorated.<br>The letter didn't arrive because it had been sent to my old address.（先發生的動作）"]]},
]}

# ------------------------------------------------------------------ Word list
WL = [('according to', 'prep', '根據'), ('alliance', 'n', '聯盟、結合'), ('apothecary', 'n', '藥劑師（古）'), ('art dealer', 'n', '藝術品商人'), ('asylum', 'n', '精神病院；庇護'),
      ('ban', 'v', '禁止'), ('banish', 'v', '放逐'), ('beg', 'v', '懇求'), ('beloved', 'adj', '心愛的'), ('blind', 'adj', '盲目的、瞎的'),
      ('bury', 'v', '埋葬'), ('cemetery', 'n', '墓地'), ('clumsy', 'adj', '笨手笨腳的'), ('collection', 'n', '收藏品'), ('comfort', 'v', '安慰'),
      ('commit', 'v', '犯（罪）；commit suicide 自殺'), ('dagger', 'n', '匕首'), ('dawn', 'n', '黎明'), ('declare', 'v', '宣告、表白'), ('decline', 'v', '婉拒'),
      ('depression', 'n', '憂鬱、沮喪'), ('despite', 'prep', '儘管'), ('dismiss', 'v', '解僱'), ('donate', 'v', '捐贈'), ('dynasty', 'n', '朝代'),
      ('electric', 'adj', '令人觸電般興奮的；電的'), ('embrace', 'n', '擁抱'), ('enemy', 'n', '敵人'), ('entire', 'adj', '整個的'), ('eternal', 'adj', '永恆的'),
      ('exile', 'v', '流放'), ('explode', 'v', '爆炸'), ('fair', 'adj', '美麗的（古）；公平的'), ('fair enough', '', '說得也是、有道理'), ('fall in love', 'v', '愛上'),
      ('fancy', 'v', '喜歡、對…有好感（英式口語）'), ('farewell', 'n', '告別'), ('fellow', 'adj', '同行的、同伴的'), ('feud', 'n', '世仇、長期不和'), ('fiercely', 'adv', '激烈地'),
      ('friar', 'n', '修士'), ('funny', 'adj', '奇怪的；好笑的'), ('genius', 'n', '天才'), ('glad', 'adj', '高興的'), ('go out', 'v', '（和某人）交往'),
      ('go weak at the knees', '', '（因緊張、愛慕）腿軟'), ('grief', 'n', '悲痛'), ('hateful', 'adj', '可恨的'), ('hatred', 'n', '仇恨'), ('head over heels', '', '（摔得）倒栽蔥；（愛得）神魂顛倒'),
      ('heavily', 'adv', '大量地（喝酒）'), ('horrible', 'adj', '可怕的、糟糕的'), ('horrified', 'adj', '驚恐的'), ('identify', 'v', '確認身分；指認'), ('insane', 'adj', '精神失常的'),
      ('lifeless', 'adj', '沒有生命的'), ('liquor', 'n', '液體（古）；烈酒'), ('madness', 'n', '瘋狂'), ('move', 'v', '搬家；感動'), ('nature', 'n', '本質；自然'),
      ('nightmare', 'n', '惡夢'), ('nobleman', 'n', '貴族'), ('on the mend', '', '正在康復'), ('overwhelmed', 'adj', '（情緒）難以承受的'), ('pay attention', 'v', '注意'),
      ('peace', 'n', '和平'), ('pleasurable', 'adj', '令人愉快的'), ('poison', 'n', '毒藥'), ('porcelain', 'n', '瓷器'), ('precious', 'adj', '珍貴的'),
      ('pretend', 'v', '假裝'), ('priceless', 'adj', '無價的'), ('psychiatrist', 'n', '精神科醫師'), ('psychology', 'n', '心理學'), ('publish', 'v', '出版、發表'),
      ('pulse', 'n', '脈搏'), ('quarrel', 'v', '爭吵'), ('rancour', 'n', '深仇、怨恨'), ('razor blade', 'n', '刮鬍刀片'), ('reciprocated', 'adj', '（愛）得到回應的'),
      ('recognize', 'v', '認可、認出'), ('regrettable', 'adj', '令人遺憾的'), ('reject', 'v', '拒絕'), ('rescue', 'v', '救出'), ('sense of humour', 'n', '幽默感'),
      ('a shame', '', '可惜的事'), ('shiny', 'adj', '光亮的、滑亮的'), ('slip', 'v', '滑倒'), ('slow motion', 'n', '慢動作'), ('soul', 'n', '靈魂'),
      ('stab', 'v', '刺'), ('stuff', 'n', '東西、事情（口語）'), ('stunned', 'adj', '驚呆的'), ('suicide', 'n', '自殺'), ('swear', 'v', '發誓'),
      ('tension', 'n', '緊張關係'), ('testify', 'v', '證明、作證'), ('tight', 'adj', '緊身的'), ('tomb', 'n', '墳墓、墓穴'), ('tragedy', 'n', '悲劇'),
      ('tragic', 'adj', '悲慘的'), ('treasure', 'n', '寶藏'), ('unfortunate', 'adj', '不幸的'), ('uninvited', 'adj', '未受邀的'), ('unite', 'v', '使團結、聯合'),
      ('unrecognized', 'adj', '未被認可的'), ('upside down', 'adj', '顛倒的'), ('valuable', 'adj', '貴重的'), ('vase', 'n', '花瓶'), ('vial', 'n', '小藥瓶'),
      ('vineyard', 'n', '葡萄園'), ('voluntarily', 'adv', '自願地'), ('warring', 'adj', '交戰的、敵對的'), ('wed', 'v', '結婚'), ('weep', 'v', '哭泣'),
      ('windowsill', 'n', '窗台'), ('woe', 'n', '悲痛、苦難'), ('wretched', 'adj', '可惡的；悲慘的'), ('yoga', 'n', '瑜伽')]

corpus = []
for src in vg + smash_s + dict_s + [l[0] for l in t35] + sarah + james + quotes + [strip(t) for t, e in smash] + [strip(t) for t, e in emp] + \
        [re.sub(r'<[^>]+>', ' ', farmer)] + [c[3:] for c in clauses] + [b for a, b in t316] + [re.sub(r'^\w+: ', '', l) for l in t37 + tommy] + \
        [s for s, l in rj] + [x for s, l in rj for w, o, n in l for x in (o, n)] + [a for q, a in rq1 + rq2] + [q for q, a in rq1 + rq2] + [b for a, b, c in vq] + [c for a, b, c in vq]:
    corpus += re.split(r'(?<=[.!?])\s+', re.sub(r'<[^>]+>', '', src))
corpus = [re.sub(r'\s+', ' ', c).strip().strip("'‘’") for c in corpus if c.strip()]
stems = {'art dealer': 'art dealer', 'ban': 'banned', 'banish': 'banished', 'beg': 'begged', 'bury': 'buried', 'commit': 'commit', 'comfort': 'comfort',
         'declare': 'declared', 'decline': 'declined', 'dismiss': 'dismissed', 'donate': 'donated', 'exile': 'exiled', 'explode': 'exploded', 'fall in love': 'fell in love',
         'fancy': 'fancied', 'go out': 'going out', 'go weak at the knees': 'weak at the knees', 'identify': 'identify', 'move': 'moved', 'pay attention': 'paid them any attention',
         'pretend': 'pretended', 'publish': 'published', 'quarrel': 'quarrelled', 'recognize': 'recognized', 'reject': 'rejected', 'rescue': 'rescue', 'slip': 'slipp',
         'stab': 'stabbing', 'swear': 'swore', 'testify': 'testify', 'unite': 'unite', 'wed': 'wed', 'weep': 'wept', 'enemy': 'enemies', 'a shame': 'a shame',
         'stuff': 'stuff', 'funny': 'funny feeling', 'fair': 'fair daughter', 'nature': 'nature of art', 'peace': 'Peace', 'blind': 'blind'}
extra = {'alliance': "This alliance may so happy prove, to turn your households' rancour to pure love.",
         'rancour': "This alliance may so happy prove, to turn your households' rancour to pure love.",
         'apothecary': 'O true Apothecary, thy drugs are quick.', 'liquor': 'Take thou this vial, and this liquor drink.', 'vial': 'Take thou this vial, and this liquor drink.',
         'pulse': 'No pulse or breath will show you are alive for forty-two hours.', 'embrace': 'Arms, take your last embrace!', 'farewell': 'Bid him come to take his last farewell.',
         'hateful': 'O hateful day! Never was seen so black a day as this.', 'woe': 'For never was a story of more woe than this of Juliet and her Romeo.',
         'wretched': 'Thou wretched boy ... shalt with him hence.', 'soul': "Mercutio's soul is above our heads.", 'testify': 'No breath shall testify thou livest.',
         'electric': 'When we held hands, it was electric!', 'reciprocated': 'Was the love reciprocated?', 'pleasurable': 'Was it a pleasurable experience?',
         'tight': 'She was wearing a black top and tight jeans.', 'fair enough': "Fair enough. I'm glad you didn't hurt her feelings.",
         'head over heels': 'And I just went head over heels.', 'on the mend': "I'm on the mend, which is more than I can say for the vases!",
         'psychiatrist': 'Some words have silent letters: psychology, psychiatrist.', 'vineyard': 'There is a great treasure buried in the vineyard.', 'treasure': 'There is a great treasure buried in the vineyard.', 'vase': 'The three vases had stood on a windowsill for forty years.', 'psychology': 'Psychologists say we fall in love with a person with whom we can form a whole.',
         'nightmare': 'Love is the most beautiful of dreams and the worst of nightmares.', 'madness': 'Love is a kind of madness.',
         'tragedy': 'Whose fault was the tragedy?', 'sense of humour': 'I really like his sense of humour.', 'fancy': "You're just jealous. You've always fancied her.",
         'yoga': 'I went to my yoga class, then went for a drink with a couple of friends.', 'peace': 'Peace is the opposite of war.',
         'beloved': 'Thinking that his beloved Juliet had died, he bought poison and went to the tomb.', 'insane': 'He moved voluntarily into an asylum for the insane.',
         'asylum': 'He moved voluntarily into an asylum for the insane.', 'voluntarily': 'He moved voluntarily into an asylum for the insane.',
         'move': 'In 1888 he moved to Arles in the south of France.', 'collection': 'His sister-in-law took his collection to Holland.',
         'fellow': 'His friend and fellow painter, Gauguin, came to join him.', 'go out': 'We kind of started going out.', 'stuff': 'I did some stuff on the computer.',
         'glad': "I'm glad it's all over.", 'horrible': 'It was horrible!', 'blind': 'Love is blind.', 'upside down': 'My whole life just turned upside down.', 'unrecognized': 'Vincent Van Gogh, the genius unrecognized in his own lifetime.'}


def ex_for(w):
    if w in extra: return extra[w]
    key = stems.get(w, w)
    for c in corpus:
        if re.search(r'\b' + re.escape(key), c, re.I) and len(c) < 300:
            return c
    return ''


words = [{'w': w, 'pos': pos + '.' if pos else '', 'zh': zh, 'ex': ex_for(w) or w, 'exzh': ''} for w, pos, zh in WL]
MINE = {}
missing = [w['w'] for w in words if w['ex'] == w['w']]

U = {'id': 'U03', 'store': 'eng:headway:U03', 'label': 'Unit 3', 'week': 3, 'prefix': 'Headway', 'tag': 'New Headway Intermediate．Unit 3',
     'file': 'U03 Headway Unit 3.html', 'title': 'Good times, bad times',
     'course': 'New Headway Intermediate 4th edition（Liz and John Soars, Oxford）',
     'pages': "Student's Book pp. 22–29 ＋ Writing p105 ＋ Tapescripts pp. 121–122 ＋ Grammar Reference pp. 135–137 ＋ p148 ＋ Word list p153",
     'sections': [starter, van, prac, voc, read, lis, ee, wr, gr],
     'vocabTitle': '⑩ Word list　Unit 3（課本單字表）', 'vocab': [{'group': 'Unit 3 Word list（%d 個）' % len(words), 'words': words}], 'quizzes': []}
json.dump(U, open('/home/claude/hw/u3/U03.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(words), 'missing ex:', missing, 'audio:', sorted(HAVE))
