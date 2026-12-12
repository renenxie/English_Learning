"""Headway Unit 3 — audio-centred version (v2). Every track T3.1–T3.18 from the full CD audio,
transcript lines aligned to the audio, textbook content only where it helps the listening."""
import json, os, re, subprocess, difflib, html

HERE = '/home/claude/hw/u3n'
W = json.load(open(HERE + '/words.json'))
old = {}
exec(open('/home/claude/hw/u3/build_u03.py').read().replace("json.dump(U, open('/home/claude/hw/u3/U03.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)", ''), old)
g = old.get


def dur(k):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', HERE + '/orig/%s.mp3' % k],
                                capture_output=True, text=True).stdout)


def toks(s):
    s = s.lower().replace('£100,000', '100000').replace('’', "'")
    return re.findall(r"[a-z0-9']+", s)


NUM = {'1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten',
       '11': 'eleven', '12': 'twelve', '13': 'thirteen', '14': 'fourteen', '15': 'fifteen'}


def norm_tok(t):
    return NUM.get(t, t)


def align(k, refs):
    """refs: list of dicts with 'say' (text spoken) ; returns s,e per ref from whisper word times."""
    words = W[k]
    wt = []
    for s, e, w in words:
        for t in toks(w):
            wt.append((norm_tok(t), s, e))
    rt, owner = [], []
    for i, r in enumerate(refs):
        for t in toks(r['say']):
            rt.append(norm_tok(t)); owner.append(i)
    sm = difflib.SequenceMatcher(None, rt, [x[0] for x in wt], autojunk=False)
    m = {}
    for a, b, n in sm.get_matching_blocks():
        for j in range(n):
            m[a + j] = b + j
    out = []
    for i in range(len(refs)):
        idx = [m[j] for j in range(len(rt)) if owner[j] == i and j in m]
        out.append((wt[min(idx)][1], wt[max(idx)][2]) if idx else (None, None))
    # fill gaps by neighbours
    D = dur(k)
    for i, (s, e) in enumerate(out):
        if s is None:
            ps = out[i - 1][1] if i else 0
            ns = next((x[0] for x in out[i + 1:] if x[0] is not None), D)
            out[i] = (ps, ns)
    res = []
    for i, (s, e) in enumerate(out):
        s0 = max(0, s - 0.25)
        nxt = out[i + 1][0] if i + 1 < len(out) else D
        e0 = min(D, max(e + 0.35, s0 + 0.6))
        if i + 1 < len(out): e0 = min(e0, max(nxt - 0.05, e))
        res.append((round(s0, 2), round(e0, 2)))
    return res


def mmss(x):
    x = int(round(x)); return '%d:%02d' % (x // 60, x % 60)


def track(k, no, title, zh, refs, open_=False, note=''):
    tm = align(k, refs)
    lines = []
    for r, (s, e) in zip(refs, tm):
        l = {'en': r.get('en', r['say']), 's': s, 'e': e}
        if r.get('who'): l['who'] = r['who']
        if r.get('zh'): l['zh'] = r['zh']
        if r.get('html'): l['html'] = r['html']
        lines.append(l)
    D = dur(k)
    b = {'type': 'track', 'id': 't' + no.replace('.', '-'), 'no': no, 'title': title, 'zh': zh, 'orig': {'f': 'orig/%s.mp3' % k, 's': 0, 'e': 999},
         'dur': mmss(D), 'open': open_, 'lines': lines}
    if note: b['note'] = note
    return b


def R(say, **kw):
    d = {'say': say}; d.update(kw); return d


def sents(t):
    return [x for x in re.split(r'(?<=[.!?])\s+(?=[A-Z‘\'"(])', t) if x.strip()]


def turns(lines, sep=': '):
    out = []
    for l in lines:
        who, txt = (l.split(sep, 1) if sep in l[:6] else ('', l))
        for i, s in enumerate(sents(txt)):
            out.append(R(s, who=who if i == 0 else ''))
    return out


def P(*ps): return ''.join('<p>' + p + '</p>' for p in ps)


TRK = {}
# ------------------------------------------------------------------ ① Van Gogh
vq = g('vq')
TRK['3.1'] = track('T3.01', 'T3.1', 'Vincent Van Gogh — the questions', '15 個關於梵谷生平的問句。先看下面的筆記，自己試著把問句說出來，再聽對答案。',
                   [R('%d %s' % (i + 1, b), en=b) for i, (a, b, c) in enumerate(vq)])
TRK['3.2'] = track('T3.02', 'T3.2', 'Vincent Van Gogh — questions and answers', '問句加上答案。聽完再展開下面的課文對照。',
                   [R(b + ' ' + c, en=b + ' — ' + c) for a, b, c in vq])
weak = g('weak')
TRK['3.3'] = track('T3.03', 'T3.3', 'Pronunciation — weak forms', '注意 was /wəz/、were /wə/、\'d /d/ 都唸得很輕、很快。',
                   [R(s, zh=p) for s, p in weak], open_=True)
TRK['3.4'] = track('T3.04', 'T3.4', 'Pronunciation — -ed endings', '-ed 的三種唸法。',
                   [R('worked dismissed published', en='/t/　worked, dismissed, published'),
                    R('tried quarrelled moved continued died recognised', en='/d/　tried, quarrelled, moved, continued, died, recognized'),
                    R('rejected completed', en='/ɪd/　rejected, completed')], open_=True,
                   note='規則：原形結尾是無聲音（p, k, s, ʃ, tʃ, f）→ /t/；有聲音 → /d/；結尾是 t 或 d → /ɪd/（多一個音節）。')
vg = g('vg')
s_van = {'id': 's0', 'title': '① Vincent Van Gogh　T3.1–3.4', 'blocks': [
    {'type': 'text', 'html': P('課本 p22–23。梵谷生前只賣出一幅畫，死後的畫一幅賣幾千萬美元——這就是這課的主題 good times, bad times。',
                               '<b>文法提示：</b>這段用了一般過去式（worked）、過去進行式（was studying）、過去被動（was dismissed）、過去完成式（had argued，比另一件過去的事更早）和 used to（以前常常）。聽的時候留意 <i>he\'d</i> = he had。')},
    {'type': 'img', 'src': 'img/notes.jpg', 'caption': '課本的筆記：墨漬蓋住的地方就是 T3.1 要問的內容'},
    TRK['3.1'], TRK['3.2'],
    {'type': 'text', 'fold': '課文：Vincent Van Gogh, the genius unrecognized in his own lifetime', 'html': P(*vg)},
    TRK['3.3'], TRK['3.4']]}

# ------------------------------------------------------------------ ② Practice
t35 = g('t35'); who = g('who')
r35 = []
for i, (p,) in enumerate(t35):
    for j, s in enumerate(sents(p)):
        r35.append(R(s, who=str(i + 1) if j == 0 else ''))
TRK['3.5'] = track('T3.05', 'T3.5', "I didn't do much", '四個人說昨晚做了什麼。', r35)
smash_s = g('smash_s')
r36 = []
for p in smash_s:
    r36 += [R(s) for s in sents(p)]
TRK['3.6'] = track('T3.06', 'T3.6', 'SMASH! Clumsy visitor destroys priceless vases', '新聞報導：博物館訪客在樓梯滑倒，打破三個清朝花瓶。', r36)
t37 = g('t37')
TRK['3.7'] = track('T3.07', 'T3.7', 'Radio news — interview with Nick Flynn', '廣播節目訪問打破花瓶的人（I = 主持人，NF = Nick Flynn）。', turns(t37))
dict_s = g('dict_s')
TRK['3.8'] = track('T3.08', 'T3.8', 'Dictation', '用聽寫的速度唸，連標點都會唸出來（comma 逗號、full stop 句號）。先拿紙筆寫，寫完再展開逐字稿。',
                   [R(s) for s in dict_s])
smash = g('smash')
s_prac = {'id': 's1', 'title': '② Practice　T3.5–3.8', 'blocks': [
    TRK['3.5'],
    {'h': '聽 T3.5：這句是誰說的？（1–4）', 'type': 'mc', 'qs': [{'stem': s, 'o': ['1', '2', '3', '4'], 'a': a, 'e': '說話者 %d' % (a + 1)} for s, a in who]},
    TRK['3.6'],
    {'h': '邊聽 T3.6 邊填：用正確的過去式（主動或被動）', 'type': 'gap', 'noFull': True, 'items': [{'t': t, 'e': e} for t, e in smash],
     'note': '課本 p24 的新聞填空。先自己填，再播 T3.6 對答案。'},
    TRK['3.7'],
    {'h': '聽 T3.7：訪問裡有哪些新聞稿沒寫的事？', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'What do you learn that wasn\'t in the newspaper article?', 'as': [
            {'en': 'The man is called Nick Flynn, and the vases were worth £100,000.'},
            {'en': 'He was coming down the stairs looking at the pictures when he slipped. The stairs are very shiny, it had been raining, and his shoes were a bit wet.'},
            {'en': "He'd seen the vases lots of times before but hadn't really paid them any attention."},
            {'en': "He's been banned from the museum. He used to go twice a week."}]}]},
    TRK['3.8']]}

# ------------------------------------------------------------------ ③ Spelling and pronunciation
TRK['3.9'] = track('T3.09', 'T3.9', 'Spelling and pronunciation', '同樣拼 oo 有三種唸法；同一個音 /rəʊd/ 有三種拼法。',
                   [R('good food blood', en='good /gʊd/　food /fuːd/　blood /blʌd/'), R('road road road', en='road, rode, rowed　/rəʊd/')], open_=True)
TRK['3.10'] = track('T3.10', 'T3.10', 'Words that sound the same', '聽到的字各有一個同音字，先自己想，再看逐字稿。',
                    [R('new', en='new　→ knew'), R('read', en='read（過去式）→ red'), R('war', en='war　→ wore'), R('through', en='through　→ threw'), R('flu', en='flu　→ flew')])
rhyme = g('rhyme')
TRK['3.11'] = track('T3.11', 'T3.11', 'Spelling — which two words rhyme?', '每組三個字，有兩個押韻。', [R(s.replace(' / ', ' '), en='%s　（不押韻：%s）' % (s, x)) for s, x, e in rhyme], open_=True)
lost = g('lost')
TRK['3.12'] = track('T3.12', 'T3.12', 'Lost sounds', '這些字中間有一個音不唸，例如 choc(o)late。', [R(w, en='%s　%s' % (w, p), zh='不唸：' + l) for w, p, l in lost], open_=True)
silent = g('silent')
TRK['3.13'] = track('T3.13', 'T3.13', 'Silent letters', '不發音的字母。', [R(w.replace('　', ' '), en=w.replace('　', ', '), zh='不發音：' + e) for w, e in silent], open_=True)
s_pron = {'id': 's2', 'title': '③ Spelling and pronunciation　T3.9–3.13', 'blocks': [
    {'type': 'text', 'html': P('課本 p25。這幾軌很短，適合跟讀：每個字點 🎧 聽，跟著唸。')},
    TRK['3.9'], TRK['3.10'], TRK['3.11'], TRK['3.12'], TRK['3.13']]}

# ------------------------------------------------------------------ ④ Romeo and Juliet
rj = g('rj')
r14 = []
for i, (story, lines) in enumerate(rj):
    for j, (w_, o, n) in enumerate(lines):
        r14.append(R(('%d ' % (i + 1) if j == 0 else '') + o, en=o, who=w_, zh='現代英文：' + n))
TRK['3.14'] = track('T3.14', 'T3.14', "Romeo and Juliet — Shakespeare's lines", '演員唸莎士比亞的原句（古英文）。灰字是課本 p148 的現代英文。', r14, open_=True)
s_rj = {'id': 's3', 'title': '④ Romeo and Juliet　T3.14', 'blocks': [
    {'type': 'text', 'html': P('課本 p26–27。故事分 12 格，每格有一兩句莎士比亞原句。先看下面的故事圖了解劇情，再聽 T3.14。',
                               'thou = you、thee = you（受詞）、thy = your、art = are、wherefore = why、ne\'er = never、doth = does')},
    {'type': 'img', 'src': 'img/montagues.jpg', 'caption': 'The Montagues'},
    {'type': 'img', 'src': 'img/capulets.jpg', 'caption': 'The Capulets'},
    {'type': 'text', 'fold': '故事圖 1–12（課本 p26–27）', 'html': ''.join('<p><img src="img/rj%02d.jpg" alt="part %d" style="width:100%%;border-radius:8px"></p>' % (i, i) for i in range(1, 13))},
    TRK['3.14']]}

# ------------------------------------------------------------------ ⑤ First time I fell in love
sarah, tommy, james = g('sarah'), g('tommy'), g('james')
r15 = [R('Sarah', en='Sarah', who='')]
for p in sarah: r15 += [R(s, who='') for s in sents(p)]
r15.append(R('Tommy', en='Tommy'))
for l in tommy:
    w_, t = l.split(': ', 1)
    for j, s in enumerate(sents(t)): r15.append(R(s, who=w_ if j == 0 else ''))
r15.append(R('James', en='James'))
for p in james: r15 += [R(s) for s in sents(p)]
TRK['3.15'] = track('T3.15', 'T3.15', 'The first time I fell in love', '三個人（Sarah、Tommy、James）講第一次戀愛。Tommy 的部分是訪談（T = Tommy，I = 訪問者）。', r15)
chart = g('chart')
s_love = {'id': 's4', 'title': '⑤ The first time I fell in love　T3.15', 'blocks': [
    {'type': 'text', 'html': P('課本 p28。先不看逐字稿聽一次，回答下面的表格問題。')},
    TRK['3.15'],
    {'h': '聽 T3.15，回答每個人的情況', 'type': 'qa', 'hide': True, 'num': True,
     'items': [{'q': q, 'as': [{'en': 'Sarah: ' + s}, {'en': 'Tommy: ' + t}, {'en': 'James: ' + j}]} for q, s, t, j in chart]},
    {'h': '他們怎麼形容戀愛的感覺？（好用的說法）', 'type': 'list', 'items': [
        {'en': 'He made me go all weak at the knees.', 'zh': '讓我腿軟'}, {'en': 'When we held hands, it was electric!', 'zh': '像觸電一樣'},
        {'en': 'My heart went bang, bang, bang.', 'zh': '心跳得很快'}, {'en': 'My whole life just turned upside down.', 'zh': '整個人生翻轉'},
        {'en': 'Life was far too amazing to sleep.', 'zh': '美好到捨不得睡'}, {'en': "I'd had enough of being in love.", 'zh': '受夠了'}]}]}

# ------------------------------------------------------------------ ⑥ Giving opinions
t316 = g('t316')
TRK['3.16'] = track('T3.16', 'T3.16', 'Giving opinions', '三個朋友在聊 Meg 的新男友。A 和 B 意見一致，C 不同意。', [R(b, who=a) for a, b in t316], open_=True)
tags = g('tags')
TRK['3.17'] = track('T3.17', 'T3.17', 'Question tags', '附加問句語調往下：不是真的在問，而是希望對方同意。', [R(g('strip')(t)) for t, e in tags], open_=True)
strong = g('strong')
TRK['3.18'] = track('T3.18', 'T3.18', 'Making an opinion stronger', '先聽普通說法，再聽加強的說法。加強版音調起伏要大，聽起來才熱情。',
                    [R(a + ' ' + b, en=a + '　→　' + b) for a, b in strong], open_=True)
s_op = {'id': 's5', 'title': '⑥ Giving opinions　T3.16–3.18', 'blocks': [
    {'type': 'text', 'html': P('課本 p29。very / really / just / absolutely 讓意見更強烈；quite 反而讓語氣變弱（He\'s quite nice. = 還可以）。')},
    TRK['3.16'],
    {'type': 'qa', 'hide': True, 'items': [
        {'q': 'Which two people agree? What are their actual words?', 'as': [{'en': 'A and B. Definitely! / Me too. / So do I.'}]},
        {'q': 'How does C disagree politely?', 'as': [{'en': "Well, maybe. He's quite nice, but I don't think that he's the one for her. / Mmm. I'm not so sure."}]}]},
    TRK['3.17'], TRK['3.18']]}

# ------------------------------------------------------------------ ⑦ Speaking (recordings)
def clip(no, i):
    l = TRK[no]['lines'][i]; return {'f': TRK[no]['orig']['f'], 's': l['s'], 'e': l['e']}


def find(no, text):
    for i, l in enumerate(TRK[no]['lines']):
        if text.lower() in l['en'].lower(): return i
    raise KeyError(text)


shadow = [('3.3', "He'd been drinking."), ('3.7', "I'm on the mend"), ('3.7', 'And I just went head over heels.'),
          ('3.7', "It's a shame, because I used to go twice a week."), ('3.15', 'he made me go all weak at the knees'),
          ('3.15', "I'd never felt anything like it"), ('3.16', "He's really great, isn't he?"), ('3.16', "Well, maybe. He's quite nice"),
          ('3.18', "She's absolutely wonderful")]
sh_items = []
for i, (no, txt) in enumerate(shadow):
    j = find(no, txt); l = TRK[no]['lines'][j]
    sh_items.append({'id': 'shadow%d' % (i + 1), 'en': re.sub(r'\s*→\s*', ' → ', l['en']), 'orig': clip(no, j), 'zh': 'T' + no})
read_items = [{'id': 'read1', 'en': ' '.join(x['en'] for x in TRK['3.7']['lines'][find('3.7', 'I was coming down the stairs'):find('3.7', 'And I just went head over heels') + 1]),
               'orig': {'f': TRK['3.7']['orig']['f'], 's': TRK['3.7']['lines'][find('3.7', 'I was coming down the stairs')]['s'], 'e': TRK['3.7']['lines'][find('3.7', 'And I just went head over heels')]['e']},
               'zh': 'T3.7 Nick Flynn 描述怎麼摔倒（朗讀約 15 秒）'}]
talk = [{'id': 'talk1', 'q': 'Tell me about a time when something went wrong for you. What happened?',
         'hint': '用過去式說故事：I was …ing when … ／ I had already … ／ Unfortunately, … Fortunately, …（試著用到 T3.7 的 went head over heels、on the mend）'},
        {'id': 'talk2', 'q': "What's something you used to do as a child that you don't do now?",
         'hint': 'I used to … every … ／ I didn\'t use to … ／ Now I …'},
        {'id': 'talk3', 'q': 'Give your opinion: a film, a restaurant, or a person you know. Make it strong!',
         'hint': 'It was absolutely … ／ I just can\'t stand … ／ I really love … ／ …, isn\'t it?'}]
s_rec = {'id': 's6', 'title': '⑦ 🎙 口說錄音', 'blocks': [
    {'type': 'text', 'html': P('每一項按「● 錄音」開始、再按一次「■ 停止」。錄音會存在這個瀏覽器，登入 Google 後自動上傳到 Drive 的 <b>English_Learning錄音/Headway/U03</b>。錄完跟 Claude 說「分析 U03 錄音」。',
                               '跟讀：先按 🎧 聽原音，再錄自己唸一次。')},
    {'h': '1. 跟讀（Shadowing）', 'type': 'rec', 'items': sh_items},
    {'h': '2. 朗讀', 'type': 'rec', 'items': read_items},
    {'h': '3. 主題口說（每題 1–2 分鐘）', 'type': 'rec', 'items': talk}]}

U = {'id': 'U03', 'store': 'eng:headway:U03', 'label': 'Unit 3', 'week': 3, 'prefix': 'Headway', 'tag': 'New Headway Intermediate．Unit 3',
     'file': 'U03 Headway Unit 3.html', 'title': 'Good times, bad times', 'recDir': 'English_Learning錄音/Headway/U03',
     'course': 'New Headway Intermediate 4th edition（Liz and John Soars, Oxford）',
     'pages': "Student's Book pp. 22–29 的全部錄音 T3.1–T3.18",
     'sections': [s_van, s_prac, s_pron, s_rj, s_love, s_op, s_rec], 'vocab': [], 'quizzes': []}
json.dump(U, open(HERE + '/U03.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for no, b in TRK.items():
    bad = [l['en'][:30] for l in b['lines'] if l['e'] - l['s'] < 0.4]
    print(no, len(b['lines']), b['dur'], 'short:', bad[:3])
