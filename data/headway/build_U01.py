import json, re

import os
HAVE = {int(f[-6:-4]) for f in os.listdir('/home/claude/hw/orig') if f.endswith('.mp3')}


def T(n, s=0, e=999):
    return {'f': 'orig/hw4e_int_sbu01-%02d.mp3' % n, 's': s, 'e': e} if n in HAVE else None


def clips(n, starts, end):
    return [T(n, a, (starts[i + 1] - 0.1) if i + 1 < len(starts) else end) for i, a in enumerate(starts)]


C1 = clips(1, [6.6, 31.9, 47.8, 73.7, 93.0, 112.2, 129.8, 145.1, 162.3, 182.0, 206.4, 233.9], 257.4)
C2 = clips(2, [4.8, 15.6, 25.2, 38.9, 50.5, 63.9, 77.8, 95.1], 110.9)
C3 = clips(3, [4.3, 9.3, 14.1, 18.7, 23.4, 28.6], 35.8)
C6 = clips(6, [2.0, 13.8, 19.9, 27.8, 35.8], 43.7)
C9 = clips(9, [3.0, 15.8, 24.0, 37.5], 49.7)
C12 = clips(12, [3.9, 20.6, 34.5, 48.5, 69.0], 85.0)


def hl(text, words):
    for w in words:
        text = text.replace(w, '<span class="hl">' + w + '</span>', 1)
    return text


def P(*paras):
    return ''.join('<p>' + p + '</p>' for p in paras)


# ---------------------------------------------------------------- Starter
starter = {'id': 's0', 'title': '① Starter', 'blocks': [
    {'h': '1. Each question has one word missing. Write it in.', 'type': 'gap', 'note': '每句少一個字，把它填進空格（第 1 題課本已給答案）。',
     'items': [{'t': 'Where do you [come] from?'},
               {'t': 'When and where [were] you born?', 'e': 'be born 是被動，過去式用 were。'},
               {'t': '[Do] you live in a house or a flat?', 'e': '一般動詞的現在簡單式問句要 Do。'},
               {'t': 'Why [are] you studying English?', 'e': 'studying 是現在進行式，需要 are。'},
               {'t': 'Which foreign countries have you been [to]?', 'e': 'have been to + 地方 = 去過某地。'},
               {'t': 'What [did] you do yesterday evening?', 'e': 'yesterday → 過去簡單式，問句用 did。'},
               {'t': 'What are you going [to] do after this lesson?', 'e': 'be going to + 原形動詞。'}]},
    {'h': '2–3. Ask and answer with a partner, then tell the class', 'type': 'list', 'items': [
        {'en': 'Where do you come from? — Slovakia.'},
        {'en': 'Zuzana comes from Slovakia. She\'s studying English because ...', 'zh': '轉述同學時改用第三人稱：comes / she\'s'}]},
]}

# ---------------------------------------------------------------- I didn't know that
quiz = [
    ('In which country do men and women live the longest?', ['Japan', 'Germany', 'The USA'], 0,
     'Women and men live longest in Japan. Women live on average 86 years and men 79.', '日本平均壽命 81.25 歲，美國 77.8、德國 78.8。'),
    ('In which year did the world population reach 6 billion?', ['1989', '1999', '2005'], 1,
     'The world population reached 6 billion in 1999.', '1999 年達到 60 億，現在已超過 68 億（錄音當時）。'),
    ('If you are standing on the equator, how many hours of daylight do you have?', ['12', '16', '24'], 0,
     'If you are standing on the equator you have 12 hours of daylight every day of the year.', '赤道上全年日照都是 12 小時，日出日落也是全世界最快的（128–142 秒）。'),
    ('Where does most of the world\'s oil come from?', ['Russia', 'Saudi Arabia', 'Iran'], 1,
     'Most of the world\'s oil comes from Saudi Arabia.', '沙烏地阿拉伯每天 1,090 萬桶，俄羅斯 940 萬、伊朗 430 萬。'),
    ('Which of these seven wonders of the world is still standing?', ['The Lighthouse of Alexandria', 'The pyramids of Egypt', 'The Colossus of Rhodes'], 1,
     'Of the seven wonders of the ancient world only the pyramids of Egypt are still standing.', '另外兩個幾百年前被地震摧毀了。'),
    ('Why didn\'t dinosaurs attack humans?', ['Because they were vegetarian.', 'Because they became extinct before humans were on the earth.', 'Because they didn\'t run fast enough.'], 1,
     'Dinosaurs didn\'t attack humans because they became extinct 65 million years ago.', '恐龍 6,500 萬年前就滅絕了，人類 13 萬年前才出現。'),
    ('Where was the Titanic sailing to when it sank?', ['Southampton', 'Rio de Janeiro', 'New York'], 2,
     'The Titanic was sailing to New York from Southampton when it hit an iceberg on April 14th, 1912.', '從南安普敦出發開往紐約，1912 年 4 月 14 日撞上冰山。'),
    ('How long has Elizabeth II been Queen of England?', ['since 1952', 'since 1959', 'since 1963'], 0,
     'Elizabeth II has been Queen of England since 1952.', '她父親喬治六世過世時，她正在肯亞度假。'),
    ('How many people have won the Nobel Peace prize since it started in 1901?', ['26', '58', '94'], 2,
     '94 people have won the Nobel Peace prize since it started in 1901.', '包括 1993 年的曼德拉和 1979 年的德蕾莎修女。'),
    ('How long have people been using the Internet?', ['since 1969', 'since 1976', 'since 1984'], 0,
     'People have been using the Internet since 1969.', '美國國防部發明，1969 年 10 月在加州大學和史丹佛研究所之間第一次連線。'),
    ('How many languages are spoken in Switzerland?', ['3', '4', '5'], 1,
     '4 languages are spoken in Switzerland: German, French, Italian and Romansch.', '德語最多（63.7%），法語 19.2%、義大利語 7.6%、羅曼什語 0.6%。'),
    ('In which country were women first given the vote?', ['Canada', 'Liechtenstein', 'New Zealand'], 2,
     'New Zealand was the first country in the world to give women the vote in 1893.', '加拿大是 1917 年，列支敦斯登到 1984 年才讓女性投票。'),
]
tense = ['Present Simple', 'Past Simple', 'Present Continuous', 'Present Simple', 'Present Continuous', 'Past Simple (negative)', 'Past Continuous',
         'Present Perfect', 'Present Perfect', 'Present Perfect Continuous', 'Present Simple passive', 'Past Simple passive']
aux = ['do … live', 'did … reach', 'are standing', 'does … come', 'is … standing', "didn't attack", 'was … sailing', 'has … been', 'have won',
       'have … been using', 'are spoken', 'were given']
dk = {'id': 's1', 'title': '② I didn\'t know that!　Tenses and auxiliary verbs', 'cont': '連續播放 T1.1（12 題）',
      'intro': '<p>One World Quiz：先自己作答，再聽 <b>T1.1</b> 對答案並記下額外資訊。注意每題粗體的助動詞＋動詞，它們決定了時態。</p>',
      'blocks': [
          {'type': 'script', 'title': 'T1.1 錄音稿（One World Quiz 解答）', 'orig': T(1),
           'lines': [q[3] for q in quiz]},
          {'h': 'One World Quiz', 'type': 'mc', 'qs': [
              {'stem': q[0], 'orig': C1[i], 'o': q[1], 'a': q[2], 'e': '<span class="en">' + q[3] + '</span><br>' + q[4] + '<br><span class="small">時態：' + aux[i] + ' → ' + tense[i] + '</span>'}
              for i, q in enumerate(quiz)]},
          {'h': 'Grammar Spot', 'type': 'qa', 'hide': True, 'items': [
              {'q': 'Read the questions in the quiz again. Identify the tense in each one. Which two are passive?',
               'as': [{'en': 'Question 11 (are spoken) and question 12 (were given) are passive.', 'zh': '每題時態見下表。'}]},
              {'q': 'Which tenses use the auxiliary verbs do/does/did to form questions and negatives?',
               'as': [{'en': 'The Present Simple and the Past Simple. (Questions 1, 2, 4, 6)'}]},
              {'q': 'Which tenses use the verb to be (is/are/was/were)?',
               'as': [{'en': 'Continuous tenses and the passive. (Questions 3, 5, 7, 11, 12)'}]},
              {'q': 'Which use have/has?', 'as': [{'en': 'The Present Perfect (simple and continuous). (Questions 8, 9, 10)'}]}]},
          {'type': 'table', 'head': ['題', '助動詞＋動詞', '時態'], 'rows': [[str(i + 1), aux[i], tense[i]] for i in range(12)]},
          {'h': '3. Write your own quiz', 'type': 'text', 'html': '<p>分兩組，各自查資料寫 6 題關於世界（過去和現在）的問題，再互相問答。寫題目時刻意用不同時態：現在簡單式、過去簡單式、現在完成式、被動語態。</p>'},
      ]}

# ---------------------------------------------------------------- Practice
wrong = [('The Pope lives in Madrid.', "He doesn't live in Madrid! He lives in Rome. In the Vatican!"),
         ("Shakespeare didn't write poems.", "You're wrong. He wrote hundreds of poems, not just plays."),
         ('Vegetarians eat meat.', "Of course they don't eat meat. They only eat vegetables and sometimes fish."),
         ("The Internet doesn't provide much information.", 'Rubbish! It provides lots. Sometimes I think that it provides too much!'),
         ('The world is getting colder.', "It isn't getting colder, it's getting hotter. Haven't you heard of global warming?"),
         ('Princess Diana was travelling by plane when she was killed.', "No, you're wrong. She wasn't travelling by plane. She was travelling by car, in Paris."),
         ('England has never won the World Cup.', 'England has won it, just once. I think it was in 1966. My dad goes on about it all the time.'),
         ('The 2008 Olympics were held in Tokyo.', "No, they weren't held in Tokyo. They were held in China, in Beijing.")]
isHas = [("Who's making that noise?", 0, "'s + V-ing → is（現在進行式）"), ("She's done really well.", 1, "'s + 過去分詞 done → has（現在完成式）"),
         ("Champagne's made in France.", 0, "'s + 過去分詞 made，但這是被動：Champagne is made → is"),
         ("Who's been to America?", 1, "'s been → has been（現在完成式）"), ("He's leaving early.", 0, "'s + V-ing → is"),
         ("What's produced in your country?", 0, "被動：What is produced → is")]
t13 = [("My brother's just got a new job.", 1, "'s just got → has（現在完成式）"), ("He's working in South America.", 0, "'s + V-ing → is"),
       ("He's been there 3 months.", 1, "'s been → has"), ("He's having a great time.", 0, "'s + V-ing → is"),
       ("He's never worked overseas before.", 1, "'s never worked → has"), ("His company's called Intext Worldwide.", 0, "被動 is called → is")]
pr = {'id': 's2', 'title': '③ Practice', 'blocks': [
    {'h': "1–2. You're so wrong!　Correct the information (T1.2)", 'type': 'qa', 'hide': True, 'hideLabel': '看 T1.2 的說法',
     'note': '先自己用否定＋正確資訊改正，再看錄音的說法。注意錄音裡被糾正的字會加重音（Madrid / Rome）。',
     'items': [{'q': a, 'as': [{'en': b}], 'orig': C2[i]} for i, (a, b) in enumerate(wrong)]},
    {'type': 'script', 'title': 'T1.2 錄音稿', 'orig': T(2), 'lines': [x for a, b in wrong for x in ('A: ' + a, 'B: ' + b)]},
    {'h': "3. 's = is or has?", 'type': 'mc', 'qs': [{'stem': s, 'o': ['is', 'has'], 'a': a, 'e': e} for s, a, e in isHas]},
    {'h': "4. T1.3 Listen — is or has?", 'type': 'mc', 'note': '先聽錄音、遮住句子判斷，再對答案。', 'qs': [{'stem': s, 'orig': C3[i], 'o': ['is', 'has'], 'a': a, 'e': e} for i, (s, a, e) in enumerate(t13)]},
    {'type': 'script', 'title': 'T1.3 錄音稿', 'orig': T(3), 'lines': [s for s, a, e in t13]},
    {'h': '5. Talking about you　Complete with the auxiliary verb and name the tense', 'type': 'gap',
     'items': [{'t': 'What time [do] you usually get up at weekends?', 'e': 'Present Simple（usually 習慣）'},
               {'t': 'What time [did] you get up this morning?', 'e': 'Past Simple'},
               {'t': 'How long [does] it usually take you to get from home to school?', 'e': 'Present Simple（主詞 it 用 does）'},
               {'t': 'Who [is] sitting next to you? What [is] he/she wearing?', 'e': 'Present Continuous'},
               {'t': 'How long [have] you known the teacher?', 'e': 'Present Perfect（know 是狀態動詞，不用進行式）'},
               {'t': 'What [were] you doing when your teacher came into the room?', 'e': 'Past Continuous'},
               {'t': "What [don't] you like doing in English lessons?", 'e': 'Present Simple negative'},
               {'t': "Which school subjects [didn't] you like when you were younger?", 'e': 'Past Simple negative'},
               {'t': 'Which other foreign languages [have] you studied?', 'e': 'Present Perfect'},
               {'t': 'What presents [were] you given on your last birthday?', 'e': 'Past Simple passive'}]},
]}

# ---------------------------------------------------------------- Making conversation
conv = [('Ruth', 'So kids, [did] you have a good day at school?'), ('Nick', 'No.'),
        ('Lily', 'Yes, I [did]. We [were] practising for the school concert.'),
        ('Ruth', 'Oh, lovely. [Do] you have much homework?'),
        ('Lily', "Ugh! Yes, I [do]. Loads. I've got Geography, French, and Maths! [Have] you got a lot Nick?"), ('Nick', 'Yeah.'),
        ('Ruth', 'Nick, [have] you remembered your football kit?'), ('Nick', 'Er ...'),
        ('Lily', "No, he [hasn't]. He's forgotten it again."),
        ('Ruth', 'Oh, Nick you know it needs washing. [Are] you playing football tomorrow?'), ('Nick', 'No.'),
        ('Ruth', 'Lily, [do] you need your sports kit tomorrow?'),
        ('Lily', "Yes, I [do]. I've got a hockey match after school. We're playing the High School."),
        ('Ruth', "[Didn't] they beat you last time?"), ('Lily', "Yes, they [did]. But we'll beat them tomorrow."),
        ('Nick', "No, you [won't]! Your team's rubbish."), ('Ruth', "OK, that's enough children. Do up your seatbelts! Let's go!")]
polite = ['Ruth: So kids, did you have a good day at school?', "Nick: No, I didn't. Not really. We didn't have any of my favourite subjects.",
          'Lily: I did. I had a brilliant day. We were practising for the school concert.', 'Ruth: Oh, lovely. Do you have much homework?',
          "Lily: Ugh! Yes, I do. Loads. I've got Geography, French and Maths! Have you got a lot Nick?",
          'Nick: Yes, I have. Loads of it. I have to write a Geography essay on Antarctica. 1,500 words!',
          'Ruth: Oh Nick, have you remembered your football kit?', "Nick: Oh no, I haven't — sorry mum.",
          'Ruth: Oh, Nick you know it needs washing. Are you playing football tomorrow?', "Nick: No, I'm not, thank goodness. The match was cancelled.",
          'Ruth: Lily, do you need your sports kit tomorrow?', "Lily: Yes, I do. I've got a hockey match after school. We're playing the High School.",
          "Ruth: Didn't they beat you last time?", "Lily: Yes, they did. But we'll beat them tomorrow.",
          "Nick: Mmmm — I'm not so sure about that.", "Ruth: OK, that's enough children. Do up your seatbelts! Let's go!"]
mABC = ['Did you hear that noise?', 'Are you doing anything tonight?', 'Have you seen my mobile phone anywhere?', 'Did you get those shoes you liked?', 'Is it time for a break?']
mBC = ["Yes, I did. I think it was thunder.", "No, I'm not. Do you want to come round?", "No, I haven't. Have you lost it again?",
       "No, I didn't. They didn't have my size.", 'Yes, it is. Thank goodness!']
order = [3, 0, 4, 2, 1]  # display order of the B+C answers (shuffled)
right = [mBC[i] for i in order]
survey = ['Are you interested in any sports?', 'Have you got a pet?', 'Does music play an important part in your life?', 'Do you use the Internet much?',
          'Does anyone in your family smoke?', 'Did you study English in primary school?', 'Have you ever been to England?', 'Are you studying any other foreign languages?']
sv_ans = ["Yes, I am. I often go skiing in winter and I like playing tennis.", "No, I haven't, but I'd love to have a dog one day.",
          "Yes, it does. I listen to music on the way to school every day.", "Yes, I do. I use it for my studies and to watch videos.",
          "No, nobody does. My dad gave up years ago.", "Yes, I did. I started when I was eight.", "No, I haven't, but I'm hoping to go next year.",
          "Yes, I am. I'm learning a bit of Japanese."]
checkit = [('Rae comes from Canada and he speak French and English.', 'Rae comes from Canada and he speaks French and English.', '第三人稱單數現在式要加 -s。'),
           ('Which subjects Susan is studying at university?', 'Which subjects is Susan studying at university?', '問句要把助動詞 is 放到主詞前面。'),
           ("'Do you like football?' 'Yes, I like.'", "'Do you like football?' 'Yes, I do.'", '簡答用助動詞，不重複主要動詞。'),
           ('Did you watched the match last night?', 'Did you watch the match last night?', 'did 後面接原形動詞。'),
           ('What does your parents do at the weekend?', 'What do your parents do at the weekend?', 'parents 是複數，用 do。'),
           ('I think is going to rain.', 'I think it is going to rain.', '英文句子一定要有主詞（天氣用 it）。'),
           ('What was you talking to the teacher about?', 'What were you talking to the teacher about?', 'you 配 were。'),
           ("I don't think John's arrive yet.", "I don't think John's arrived yet.", "John's = John has，後面接過去分詞 arrived。")]
mc_sec = {'id': 's3', 'title': '④ Making conversation　Short answers', 'blocks': [
    {'h': '1. T1.4 Ruth is collecting her children from school — complete the conversation', 'type': 'gap', 'nonum': True,
     'note': '邊聽 T1.4 邊填助動詞。想一想：哪個小孩比較有禮貌？為什麼？',
     'items': [{'sp': sp, 't': t} for sp, t in conv]},
    {'type': 'script', 'title': 'T1.4 錄音稿', 'orig': T(4), 'lines': [sp + ': ' + re.sub(r'\[([^\]|]+)[^\]]*\]', r'\1', t) for sp, t in conv]},
    {'type': 'qa', 'hide': True, 'items': [{'q': 'Which child is more polite? In what way?',
                                             'as': [{'en': 'Lily is more polite. She uses short answers with auxiliaries and adds information. Nick just says "No" and "Yeah".',
                                                     'zh': 'Lily 用 Yes, I did. / Yes, I do. 再補一句資訊；Nick 只回 No、Yeah，聽起來很冷淡。'}]}]},
    {'h': 'Spoken English　Sounding polite', 'type': 'text', 'html':
        '<p>1. 只回 <i>yes</i> 或 <i>no</i> 可能顯得沒禮貌，要用<b>助動詞簡答</b>：<span class="en">‘Did you have a good day?’ ‘Yes, I did. / No, I didn’t.’</span></p>'
        '<p>2. 再<b>多補一點資訊</b>會更好：<span class="en">‘Do you have much homework?’ ‘Yes, I do. Loads. I’ve got Geography, French, and Maths.’</span></p>'},
    {'h': 'Spoken English 3. Reply with short answers and add some information', 'type': 'qa', 'hide': True, 'hideLabel': '看參考回答',
     'note': '參考回答是我寫的，答案不唯一，重點是「簡答＋補資訊」。',
     'items': [{'q': 'Did you have a good day?', 'as': [{'en': "Yes, I did, thanks. I finished my project and went to the gym."}]},
               {'q': 'Do you like pizza?', 'as': [{'en': "Yes, I do. I love it, especially with lots of cheese."}]},
               {'q': 'Did you enjoy the film?', 'as': [{'en': "No, I didn't, really. It was far too long."}]},
               {'q': 'Has it stopped raining?', 'as': [{'en': "No, it hasn't. Take an umbrella!"}]}]},
    {'h': "2. Rewrite Nick's lines to make him sound more polite (T1.5)", 'type': 'qa', 'hide': True, 'hideLabel': '看 T1.5 的說法',
     'items': [{'q': 'Ruth: So kids, did you have a good day at school? — Nick: No.', 'as': [{'en': "No, I didn't. Not really. We didn't have any of my favourite subjects."}]},
               {'q': 'Lily: Have you got a lot Nick? — Nick: Yeah.', 'as': [{'en': 'Yes, I have. Loads of it. I have to write a Geography essay on Antarctica. 1,500 words!'}]},
               {'q': 'Ruth: Nick, have you remembered your football kit? — Nick: Er ...', 'as': [{'en': "Oh no, I haven't — sorry mum."}]},
               {'q': 'Ruth: Are you playing football tomorrow? — Nick: No.', 'as': [{'en': "No, I'm not, thank goodness. The match was cancelled."}]},
               {'q': "Lily: But we'll beat them tomorrow. — Nick: No, you won't! Your team's rubbish.", 'as': [{'en': "Mmmm — I'm not so sure about that."}]}]},
    {'type': 'script', 'title': 'T1.5 錄音稿（禮貌版）', 'orig': T(5), 'lines': polite},
    {'h': 'Practice 1. Match a line in A with a short answer in B and a line in C (T1.6)', 'type': 'match', 'left': mABC, 'right': right,
     'ans': [order.index(i) for i in range(5)], 'spkRight': True, 'orig': C6},
    {'type': 'script', 'title': 'T1.6 錄音稿', 'orig': T(6), 'lines': [x for i in range(5) for x in ('A: ' + mABC[i], 'B: ' + mBC[i])]},
    {'h': 'A class survey　Ask and answer — give short answers and add information', 'type': 'qa', 'hide': True, 'hideLabel': '看示範回答',
     'note': '先自己回答，再看示範。最後可以練習轉述：Milo’s interested in two sports — skiing and tennis.',
     'items': [{'q': q, 'as': [{'en': a}]} for q, a in zip(survey, sv_ans)]},
    {'h': 'Check it　There is one mistake in each sentence', 'type': 'qa', 'hide': True, 'hideLabel': '看訂正',
     'items': [{'q': a, 'as': [{'en': b, 'zh': z}]} for a, b, z in checkit]},
]}

# ---------------------------------------------------------------- Reading
kamau = P('<b>Boniface and his wife, Pauline,</b> live in Ongata Rongai, a small town near the capital, Nairobi. They have two daughters: Joyce, who is in her third year of school, and 16-month-old Sharon.',
          'Their home is a two-bedroom apartment, one of 20 in a single-storey block. Boniface works as a taxi driver at the international airport in Nairobi. Each morning he leaves home at 4.30am in his white Toyota – cracked windscreen, 200,000 miles on the clock – and is back by 10pm. On a good day he finds two clients. In a typical month he takes home about £140.',
          '‘It’s a hard job but I like it,’ he says. ‘I meet new people, so I get some experience of the world – even though I have never been outside Kenya.’',
          'Pauline is a dressmaker but isn’t working at the moment. She stays at home to look after the kids. The weekend is often the only time Boniface sees Joyce and Sharon. Boniface and Pauline met in 1994: ‘We liked each other immediately,’ says Boniface. ‘I didn’t want a woman from the city so when I learned that Pauline was from the country, I was pleased.’',
          'They married in 1995 and at first they lived in a slum, and often didn’t have a lot to eat, just sukuma wiki (a green vegetable). Then, in 1996, Boniface won £60 in a cycle race. The money helped them move house to a better area and paid for driving lessons so that Boniface could become a taxi driver.',
          'His salary doesn’t go far. Rent is £30 a month, and he gives the same amount to his parents, who don’t work. Also, as the most successful of six brothers and sisters, Boniface is expected to help their families too. He says, ‘I am always so stressed about money.’ Joyce’s school fees cost another £25 a month.',
          '‘We are trying to give our children the best education,’ says Pauline, who, like her husband, never finished school. ‘Joyce wants to be a doctor.’',
          'Next year, Sharon is going to preschool, so Pauline will have more time to start her own dressmaking business. By then, the family might have a new home. ‘This apartment is not a good place to raise a family,’ says Boniface. ‘The toilets are communal – one for every four families.’ Boniface plans to build a three-bedroom house in the suburbs of Nairobi.',
          '<b>THE FAMILY ARE HAPPIEST WHEN</b> they have a bit of spare money: Boniface takes them to see the wild animals at Nairobi National Park.<br><b>FAMILY MOTTO</b> Try to do your best at all times.')
kamau = hl(kamau, ['single-storey', 'cracked', 'dressmaker', 'slum', 'stressed', 'communal'])
qu = P('<b>Qu and Liu</b> have known each other since childhood. The most noticeable change in China since then is the size of families. Qu was the youngest of six. Liu grew up as one of five children. But they have only one daughter.',
       'Unlike many Chinese parents, Qu and Liu are happy to have a girl. However, like most parents in China, they put the needs of their only child, Chen, first. She is trying for a place at the prestigious Beijing University. Qu, a propaganda officer at the municipal services bureau, and Liu, who works at the No. 3 computer factory, are saving every last yuan for their daughter’s education.',
       'The family have lived in their house in central Beijing for 70 years. It is in one of the capital’s ancient Hutong alleyways. These are known for their close-knit families and warm hospitality. The elderly sit outside and chat. People wander to the shops in their pyjamas. It is a way of life cherished by Qu, but he can see that this relaxed routine is increasingly out of step with a nation experiencing one of the most amazingly quick changes in human history.',
       '‘We are not in a hurry to get rich,’ says Qu. ‘I don’t want to rush around trying to make money – I am not a machine. I put my family first.’',
       'Tens of thousands of alleyways have been knocked down in the past few years, and their house is said to be next for demolition. And when the old communities go, the traditional family structure, in which children look after their elderly parents at home, goes too.',
       'But for now, the Qus keep the old ways. The grandfather, Qu Huanjun, 84 and frail, is the centre of the family. ‘My father lives here so this is the headquarters of the family,’ says his son. ‘My brothers and their families come to visit most weekends. We are very close.’',
       'They are sad that their daughter has grown up alone because the one-child policy forbids them from having any more. ‘Our daughter is lonely,’ says Liu. ‘I always wanted to have two children.’',
       'Qu and Liu are proud of their daughter. Chen is bright and well-balanced. She wants to study archaeology. ‘University will cost a great deal of money,’ says her father. ‘So we try to live frugally and save for our daughter.’',
       '<b>THE FAMILY ARE HAPPIEST WHEN</b> they are all together in the evening.<br><b>FAMILY MOTTO</b> Save money, live simply, care for your friends, tell the truth.')
qu = hl(qu, ['alleyways', 'close-knit', 'cherished', 'demolition', 'frail', 'frugally'])
rq = ['Where do they live? What are their homes like?', 'How long have they lived there?', 'What jobs do the parents do? Do they earn much money?',
      'What do they spend their money on?', 'What do you learn about the children? What do they do?', 'How long have the parents known each other?',
      'What do you learn about other members of the family?', 'What hopes and ambitions do the parents have for themselves and their children?']
ka = ['They live in Ongata Rongai, a small town near Nairobi. Their home is a two-bedroom apartment in a single-storey block, with communal toilets.',
      'Since 1996 – they moved there after Boniface won £60 in a cycle race.',
      "Boniface is a taxi driver at Nairobi airport; he takes home about £140 a month. Pauline is a dressmaker but isn't working at the moment. They don't earn much.",
      "Rent (£30 a month), the same amount for Boniface's parents, help for his brothers' and sisters' families, and Joyce's school fees (£25 a month).",
      'Joyce is 8 and in her third year of school; she wants to be a doctor. Sharon is 16 months old and is going to preschool next year.',
      'Since 1994.',
      "Boniface's parents don't work, so he gives them money. He is the most successful of six brothers and sisters, so he is expected to help their families too.",
      'Pauline wants to start her own dressmaking business. Boniface plans to build a three-bedroom house in the suburbs of Nairobi. They want to give their children the best education.']
qa_ = ['They live in central Beijing, in a house in one of the ancient Hutong alleyways. The area is known for close-knit families and warm hospitality.',
       'For 70 years.',
       'Qu is a propaganda officer at the municipal services bureau; Liu works at the No. 3 computer factory. The text doesn’t say how much they earn, but they save every last yuan.',
       "They save as much as they can for Chen's education – university will cost a great deal of money. They live frugally.",
       'Chen is 17, bright and well-balanced. She is trying for a place at Beijing University and wants to study archaeology. She is lonely because she is an only child.',
       'Since childhood.',
       "The grandfather, Qu Huanjun, 84 and frail, is the centre of the family. Qu's brothers and their families visit most weekends.",
       "They want Chen to go to Beijing University. They aren't in a hurry to get rich – Qu puts his family first. Liu always wanted two children."]
vk_left = ['someone who makes clothes', 'with only one floor', 'an old house in bad condition', 'shared by a group of people', 'broken', 'worried']
vk_ans_w = ['dressmaker', 'single-storey', 'slum', 'communal', 'cracked', 'stressed']
vk_right = ['cracked', 'communal', 'dressmaker', 'stressed', 'single-storey', 'slum']
vq_left = ['loved and treasured', 'weak and unhealthy', 'narrow lanes between buildings', 'knocking down buildings', 'close and caring', 'economically']
vq_ans_w = ['cherished', 'frail', 'alleyways', 'demolition', 'close-knit', 'frugally']
vq_right = ['frugally', 'demolition', 'cherished', 'close-knit', 'alleyways', 'frail']
rd = {'id': 's4', 'title': '⑤ Reading and speaking　Worlds apart', 'blocks': [
    {'h': '1. Discuss these questions about your family', 'type': 'list', 'items': [{'en': x} for x in
        ['Who is in your immediate family?', 'Name some of your extended family.', 'Who are you close to?', 'Who do you live with now?', 'Who did you grow up with?']]},
    {'h': 'Group A　Welcome to … The Kamaus from KENYA', 'type': 'text', 'html':
        '<div class="pimg"><img src="img/kamau.jpg" alt="The Kamau family"></div><p class="small">FATHER: Boniface Kigotho Kamau, 35｜MOTHER: Pauline Wanjiku, approximately 29 (exact age unknown)｜DAUGHTER: Joyce Muthoni, 8｜DAUGHTER: Sharon Wanjiru, 16 months</p><div class="passage">' + kamau + '</div>'},
    {'h': 'Group B　Our world … The Qus from Beijing, CHINA', 'type': 'text', 'html':
        '<div class="pimg"><img src="img/qu.jpg" alt="The Qu family"></div><p class="small">FATHER: Qu Wansheng, 44｜MOTHER: Liu Guifang, 43｜DAUGHTER: Chen, 17｜GRANDFATHER: (Qu’s father) Huanjun, 84</p><div class="passage">' + qu + '</div>'},
    {'h': '4. Answer the questions — the Kamaus', 'type': 'qa', 'hide': True, 'num': True, 'note': '參考答案是我根據課文寫的。',
     'items': [{'q': q, 'as': [{'en': a}]} for q, a in zip(rq, ka)]},
    {'h': '4. Answer the questions — the Qus', 'type': 'qa', 'hide': True, 'num': True,
     'items': [{'q': q, 'as': [{'en': a}]} for q, a in zip(rq, qa_)]},
    {'h': '5. Compare the families and their mottos', 'type': 'qa', 'hide': True, 'num': True, 'note': '開放題，以下是我整理的重點。',
     'items': [{'q': 'What similarities and differences can you find?', 'as': [
         {'en': 'Both families put their children first and save hard for their education. Both parents work hard and have close family ties.'},
         {'en': 'The Kamaus are poorer and have two young daughters; the Qus have one teenage daughter. The Qus live with the grandfather in an old Hutong house; the Kamaus live in a small apartment.'}]},
        {'q': 'How have their lives changed over the years?', 'as': [
            {'en': 'The Kamaus moved from a slum to a better area, and Boniface became a taxi driver after winning a cycle race.'},
            {'en': 'In China families have become much smaller, and the old alleyways are being knocked down.'}]},
        {'q': 'What regrets or worries do they have now?', 'as': [
            {'en': 'Boniface is always stressed about money and their apartment is not a good place to raise a family.'},
            {'en': 'The Qus are sad that Chen has grown up alone and is lonely, and their house may be demolished.'}]}]},
    {'h': '6. Vocabulary work — the Kamaus', 'type': 'match', 'note': '把意思配對到文章裡標黃的字。', 'left': vk_left, 'right': vk_right,
     'ans': [vk_right.index(w) for w in vk_ans_w], 'spkRight': True, 'spkLeft': False},
    {'h': '6. Vocabulary work — the Qus', 'type': 'match', 'left': vq_left, 'right': vq_right,
     'ans': [vq_right.index(w) for w in vq_ans_w], 'spkRight': True, 'spkLeft': False},
    {'h': 'What do you think?', 'type': 'img', 'src': 'img/map.jpg', 'caption': '課本 p11 地圖：Kenya 與 China'},
    {'type': 'list', 'items': [{'en': x} for x in
        ['In what ways are these families typical of their country?', 'What is a typical family in your country? Is there such a thing?', 'Is your family typical? Why/Why not?']]},
]}

# ---------------------------------------------------------------- Listening
xab = ["I: So, Xabier — how old are you?", "X: I'm 21.", 'I: And I know you have an interesting background, what nationality are you?',
       "X: Well, I've got a British passport ...", 'I: ... so you\'re British, but your parents — what nationality are your parents?',
       "X: Well, my dad's Bolivian, he was born in Bolivia, in South America, but he's had a British passport for the last 20 years. My mum was born in Spain, in the Basque country, and she still has her Spanish passport.",
       'I: So how did they meet and end up having children in England?',
       'X: Erm ... they met when they were both studying English in England erm ... and er ... about 3 years after that they got married and here I am, and then my brother.',
       'I: And what was it like growing up in England with a Spanish mother and a Bolivian father?',
       "X: I don't think I actually noticed nationality for years erm ... probably the first time I really noticed a difference was at secondary school, England were playing Spain in Euro '96 and my classmates made me choose which country to support.",
       'I: So which country did you support?', "X: I stayed neutral. Actually I didn't mind which team won.", 'I: And which nationality do you feel now?',
       "X: I'd say I was English, rather than British — erm ... but I'm also very proud of my parents' heritage, half Basque and half Bolivian. I like that.",
       'I: What contact have you had with your family abroad?',
       "X: Well, I've only actually been to Bolivia once — er ... when I was a baby. I've had more contact on my mum's side. My Spanish grandparents visit us in England and when I was growing up we always went to Spain in the summer, and ...",
       'I: Very nice!', "X: ... and if I'm at home I speak to them — er ... to my grandparents, on the phone — er ... maybe once a week.",
       'I: And do you think that your Spanish heritage has influenced you at all?',
       "X: Well, yes, I think so. I think it influenced my degree choice. I'm studying modern languages at Durham University, Spanish and French. I'm in my 3rd year, I have one more year to do.",
       'I: And what are you hoping to do in the future?',
       "X: Erm ... That's a very good question. Erm ... hopefully a job that offers some kind of opportunity to travel but ultimately I want to settle down for good in England. I've always been interested in my background but I think that I realize England is my home and it's where I see myself living.",
       'I: Thank you very much Xabier.', "X: You're welcome."]
ana = ["I: Ana, you're Spanish, aren't you?", "A: Yes, I am. I'm from Bilbao, in the Basque country.", 'I: And how long have you lived here in Oxford?', 'A: Er ... 23 years.',
       'I: And how did that happen?',
       'A: Well, I wanted to improve my English so I came to England, to study. Originally, I came for 6 months but — er ... I met my husband er ... we met at the college — actually we met on the way to the college, in the street.',
       'I: You met in the street?',
       'A: Yes, it was my first day and I was walking up the hill to the college and Teo, that\'s my husband, was driving up the hill and he stopped and offered me a lift, which I refused.',
       'I: You refused?', 'A: Yes, but we ended up in the same class. I went into the class and there he was.', "I: And your husband's from Bolivia, isn't he?", 'A: Yes, he is.',
       'I: So that means you speak the same language.', 'A: Yes, Spanish.', 'I: So why did you decide to live in England?',
       'A: Well, mainly because my husband had a job here and erm — we kind of decided we wanted a place in the middle, between Spain and Bolivia.',
       'I: A nice idea. And you have two sons.', 'A: Yes, I do. Er ... Xabier is 21, nearly 22, and James is 19.',
       "I: So, what's it been like for them growing up in England with parents of different nationality?",
       "A: Well, I think because we live in Oxford, a cosmopolitan city, they didn't notice it too much.", 'I: They are both bilingual presumably?', 'A: No, not really ...', 'I: Oh.',
       'A: ... because, when they were children, even though we spoke to them in Spanish they always replied in English.',
       'I: Erm, interesting. Tell me, how much contact has your family here had with the families in Spain and Bolivia?',
       "A: I think more with my family in Spain because it's closer. We always spent summer there — er — 2 or 3 weeks usually.", 'I: And the Bolivian side?',
       'A: Well, my husband keeps in touch all the time but his family have never been here.', 'I: Never?',
       'A: Never. We went to Bolivia once when Xabier was 18 months old. James has never been.', 'I: So what are the children doing now?',
       "A: Xabier's at university and James has just finished school. He's been working in a restaurant saving money to travel.",
       'I: And what do they want to do in the future?', "A: Well, James. He's going to travel to Bolivia, at last! Then he's going to university to study Biology.",
       'I: And Xabier?', 'A: I think he wants to work in the Foreign Office.',
       'I: Ana, is it possible to sum up the pros and cons of bringing up a family in another country to your own?',
       "A: Well, I think in a way it's good because you can take the best things from both cultures, but I don't think my sons will ever feel 100% English because their parents aren't English. It's quite tricky."]
lq = [('What nationality are Xabier and his parents, Ana and Teo? Which city do they live in?',
       "Xabier is British (he feels English). His dad, Teo, is Bolivian but has had a British passport for 20 years; his mum, Ana, is Spanish (Basque). They live in Oxford.", 'Oxford 是 T1.8 Ana 說的。'),
      ('How did Xabier\'s parents meet? Give details. Why did they decide to live in England?',
       "They met when they were both studying English in England — on Ana's first day Teo was driving up the hill, offered her a lift and she refused, but they ended up in the same class. They stayed because Teo had a job in England and they wanted a place in the middle, between Spain and Bolivia.", '細節和原因都在 T1.8。'),
      ('When and why did Xabier first notice his nationality?', "At secondary school, during Euro '96, when England were playing Spain and his classmates made him choose which country to support.", ''),
      ("Why weren't Xabier and James bilingual as children?", 'Because even though their parents spoke to them in Spanish, they always replied in English.', 'T1.8'),
      ('How many times has Xabier been to Bolivia? How old was he? How many times has James been?', 'Once, when he was a baby (18 months old). James has never been.', '18 months 和 James 的部分在 T1.8。'),
      ("What contact does he have with his mother's family? How long did they stay in Spain every summer?",
       'His Spanish grandparents visit them in England, he phones them about once a week, and they always went to Spain in the summer — usually for 2 or 3 weeks.', '2 or 3 weeks 在 T1.8。'),
      ('What is Xabier studying? What is James going to study?', 'Xabier is studying modern languages (Spanish and French) at Durham University. James is going to study Biology.', 'James 的部分在 T1.8。'),
      ('What is Xabier hoping to do in the future? Where is he planning to live?', 'He hopes to get a job with the opportunity to travel — Ana thinks he wants to work in the Foreign Office — but he wants to settle down for good in England.', ''),
      ("What is James doing at the moment? What's he going to do?", "He has just finished school and he's been working in a restaurant, saving money to travel. He's going to travel to Bolivia, then go to university.", 'T1.8'),
      ('What does Ana think are the pros and cons of bringing up a family in another country?',
       "Pro: you can take the best things from both cultures. Con: her sons will never feel 100% English because their parents aren't English.", 'T1.8')]
ls_ = {'id': 's5', 'title': '⑥ Listening and speaking　A world in one family', 'blocks': [
    {'type': 'text', 'html': '<div class="pimg"><img src="img/flags.jpg" alt="flags" style="max-width:320px"></div><div class="pimg"><img src="img/xabier.jpg" alt="Xabier, Ana, Teo and James"></div>'
                            '<p>1. 你認識和外國人結婚的人嗎？他們有小孩嗎？<br>2. 照片中的家庭有<b>三種</b>國籍，怎麼會這樣？</p>'},
    {'h': '3–4. T1.7 Xabier ／ T1.8 Ana — answer the questions', 'type': 'qa', 'hide': True, 'num': True,
     'note': '先聽 T1.7 回答，答不出來的畫底線，再聽 T1.8 Ana 的訪問補齊。答案後面註明出自哪一段。',
     'items': [{'q': q, 'as': [{'en': a}], 'note': n} if n else {'q': q, 'as': [{'en': a}]} for q, a, n in lq]},
    {'type': 'script', 'title': 'T1.7 錄音稿　An interview with Xabier', 'orig': T(7), 'lines': xab},
    {'type': 'script', 'title': 'T1.8 錄音稿　An interview with Ana', 'orig': T(8), 'lines': ana},
    {'h': 'What do you think?', 'type': 'qa', 'hide': True, 'hideLabel': '看參考清單',
     'items': [{'q': 'What are the pros and cons of bringing up a family in another country? Make two lists.',
                'as': [{'en': '+ You get the best from two cultures.'}, {'en': '+ Children can grow up speaking two languages.'},
                       {'en': '+ The family is more open-minded about other countries.'},
                       {'en': "– You don't feel completely at home in either of them."}, {'en': '– You are far away from your relatives.'},
                       {'en': "– Children may not learn their parents' language well."}]}]},
]}

# ---------------------------------------------------------------- Vocabulary
uggy_o = ['adjective — frail', 'verb — cherish', 'noun — slums', 'adverb — frugally']
voc = {'id': 's6', 'title': '⑦ Vocabulary　What\'s in a word?', 'blocks': [
    {'h': 'Meaning 1. The nonsense word uggy — which part of speech, and which real word?', 'type': 'mc',
     'qs': [{'stem': "My grandmother's very old and <i>uggy</i> now so she can't get out much.", 'o': uggy_o, 'a': 0, 'e': 'very old and ___ 放在 be 動詞後面，跟 old 並列 → 形容詞 frail（虛弱的）。'},
            {'stem': "She gave me my grandfather's gold watch. I'll <i>uggy</i> it forever.", 'o': uggy_o, 'a': 1, 'e': "I'll 後面接原形動詞、後面有受詞 it → 動詞 cherish（珍惜）。"},
            {'stem': 'The poor people lived crowded together in <i>uggies</i> in the old part of the city.', 'o': uggy_o, 'a': 2, 'e': 'in 後面、字尾加 -ies 是複數 → 名詞 slums（貧民窟）。'},
            {'stem': "They can't afford to buy meat and fish. They live very <i>uggily</i> on rice and potatoes.", 'o': uggy_o, 'a': 3, 'e': 'very ___ 修飾動詞 live，字尾 -ly → 副詞 frugally（節儉地）。'}]},
    {'h': 'Pronunciation 2. Underline the word with the different vowel sound (T1.9)', 'type': 'mc',
     'qs': [{'stem': '/əʊ/ or /ʌ/', 'orig': C9[0], 'o': ['rose', 'goes', 'does', 'toes'], 'a': 2, 'e': 'does /dʌz/，其他都是 /əʊ/。'},
            {'stem': '/iː/ or /eɪ/', 'orig': C9[1], 'o': ['meat', 'beat', 'great', 'street'], 'a': 2, 'e': 'great /ɡreɪt/，其他都是 /iː/。'},
            {'stem': '/eɪ/ or /e/', 'orig': C9[2], 'o': ['paid', 'made', 'played', 'said'], 'a': 3, 'e': 'said /sed/，其他都是 /eɪ/。'},
            {'stem': '/ʌ/ or /əʊ/', 'orig': C9[3], 'o': ['done', 'phone', 'son', 'won'], 'a': 1, 'e': 'phone /fəʊn/，其他都是 /ʌ/。'}]},
    {'type': 'script', 'title': 'T1.9 錄音稿', 'orig': T(9), 'lines': ['rose goes does toes', 'meat beat great street', 'paid made played said', 'done phone son won']},
    {'h': 'Pronunciation 3. Which syllable is stressed? (T1.10)', 'type': 'mc',
     'qs': [{'stem': 'mother', 'o': ['MO-ther', 'mo-THER'], 'a': 0, 'e': '/ˈmʌðə(r)/'},
            {'stem': 'enjoy', 'o': ['EN-joy', 'en-JOY'], 'a': 1, 'e': '/ɪnˈdʒɔɪ/'},
            {'stem': 'apartment', 'o': ['A-part-ment', 'a-PART-ment', 'a-part-MENT'], 'a': 1, 'e': '/əˈpɑːtmənt/'},
            {'stem': 'holiday', 'o': ['HO-li-day', 'ho-LI-day', 'ho-li-DAY'], 'a': 0, 'e': '/ˈhɒlədeɪ/'},
            {'stem': 'population', 'o': ['PO-pu-la-tion', 'po-PU-la-tion', 'po-pu-LA-tion', 'po-pu-la-TION'], 'a': 2, 'e': '/ˌpɒpjuˈleɪʃn/：-tion 結尾的字，重音在倒數第二音節。'}]},
    {'type': 'script', 'title': 'T1.10 錄音稿', 'orig': T(10), 'lines': ['mother enjoy apartment holiday population']},
    {'h': 'Word formation 4. Complete the word act with the suffixes', 'type': 'gap', 'bank': ['-ress', '-ion', '-ing', '-ive', '-ivities'],
     'items': [{'t': "My grandfather is 84, but he's still very act[ive].", 'e': 'active 活躍的（形容詞）'},
               {'t': "My sister's an act[ress]. She's often on TV.", 'e': 'actress 女演員'},
               {'t': 'Act[ing] is not always a well-paid job.', 'e': 'acting 演戲（動名詞當主詞）'},
               {'t': 'This is not a time to do nothing. It is a time for act[ion].', 'e': 'action 行動'},
               {'t': 'We do a lot of act[ivities] in class to learn English.', 'e': 'activities 活動（複數）'}]},
    {'h': 'Words that go together 5. Match a word in A with a line in B', 'type': 'match',
     'left': ['cosmopolitan', 'well-paid', 'close-knit', 'drive', 'fall', 'win'], 'right': ['carelessly', 'city', 'in love', 'a race', 'family', 'job'],
     'ans': [1, 5, 4, 0, 2, 3], 'spkRight': False,
     'e': ['a cosmopolitan city 國際化的城市（T1.8 Ana 形容 Oxford）', 'a well-paid job 高薪工作', 'a close-knit family 關係緊密的家庭（Qu 家的文章）',
           'drive carelessly 開車不小心', 'fall in love 墜入愛河', 'win a race 贏得比賽（Boniface 贏了自行車賽）']},
    {'h': 'Keeping vocabulary records 6.', 'type': 'text', 'html':
        '<p>Do you have a special notebook or do you record your vocabulary electronically? Do you write a sentence with the new word? Do you write the translation? What about pronunciation?</p>'
        '<p class="small">課本的 My notes 示範：<span class="en">records /ˈrekɔːdz/ noun — a written note of something • I keep vocabulary records.</span>　'
        '<span class="en">record /rɪˈkɔːd/ verb — to write down or keep information electronically • I record my vocabulary electronically.</span>（名詞重音在前、動詞重音在後）'
        '<br>這個網站的單字卡（含音標、例句、語音）和主頁的複習就是你的電子單字本。</p>'},
]}

# ---------------------------------------------------------------- Everyday English
ee1 = ["I need to make an appointment. It's quite urgent. I've lost a filling.", 'A medium latte and a muffin, please.', "I can't make the meeting. I'm stuck in traffic.",
       "Can you put in your PIN number and press 'Enter'?", 'Sparkling or still? And do you want ice and lemon in it?',
       "I don't think you've met Greg. He's joining us from our New York office.", 'How many bags are you checking in?',
       "The lift's on your right. Would you like someone to help you with your luggage?",
       'Please hold. Your call is important to us. All our operators are busy at the moment, but one of them will be with you shortly.',
       "There are still tickets for the 5.45 performance but the 8.45 performance is sold out, I'm afraid."]
ee1w = ["At the dentist's — a patient phoning the receptionist.", 'In a coffee shop — a customer ordering from the person at the counter.',
        "On the phone — someone stuck in traffic calling a colleague at work.", 'In a shop or restaurant — the cashier talking to a customer paying by card.',
        'In a restaurant — a waiter asking a customer about water.', 'In an office — a manager introducing a new colleague to someone.',
        'At the airport — a check-in assistant talking to a passenger.', 'In a hotel — the receptionist talking to a guest.',
        'On the phone — a recorded message from a call centre to a caller.', 'At a theatre or cinema box office — the ticket seller talking to a customer.']
ee2 = ['Just the one.', "Never mind. We'll start without you and brief you later.", "Hello. Good to meet you. I've heard a lot about you.", "No, thank you. I'll manage.",
       "That's fine. We'll have two, please, one adult, one child.", 'Have here or take away?', "Oh no! I can't remember my number for this card. Oh what is it?",
       "If I have to listen to that again, I'll go mad!", 'Sparkling, please. Ice but no lemon.', "We have a cancellation this afternoon. 2.45 if that's OK?"]
ee2ans = [9, 5, 1, 6, 8, 2, 0, 3, 7, 4]  # line 1..10 -> reply index (a..j)
t111 = ["A: I need to make an appointment. It's quite urgent. I've lost a filling.", "B: We have a cancellation this afternoon. 2.45 if that's OK?", "A: That's great. I'll be there.",
        'A: A medium latte and a muffin, please.', 'B: Have here or take away?', 'A: Here, please.', "B: That'll be £3.90 please.",
        "A: I can't make the meeting. I'm stuck in traffic.", "B: Never mind. We'll start without you and brief you later.", "A: Oh, hang on! We're moving again. I should be there in about an hour.",
        "A: Can you put in your PIN number and press 'Enter'?", "B: Oh no! I can't remember my number for this card. Oh, what is it?", 'A: Have you got another card you could use?',
        'A: Sparkling or still? And do you want ice and lemon in it?', 'B: Sparkling, please. Ice but no lemon.', 'A: No problem. Is that all?',
        "A: I don't think you've met Greg. He's joining us from our New York office.", "B: Hello. Good to meet you. I've heard a lot about you.", "C: Yeah, at last we meet. I'm looking forward to working together.",
        'A: How many bags are you checking in?', 'B: Just the one.', 'A: And did you pack it yourself?', 'B: Yes, I did.',
        "A: The lift's on your right. Would you like someone to help you with your luggage?", "B: No thank you. I'll manage.", "A: OK. If you're sure. Here's your key. Enjoy your stay.",
        'A: Please hold. Your call is important to us. All our operators are busy at the moment, but one of them will be with you shortly.',
        "B: If I have to listen to that again, I'll go mad!", 'C: Can I help you?', "B: At last a real person! Do you know how long I've been waiting?",
        "A: There are still tickets for the 5.45 performance but the 8.45 performance is sold out, I'm afraid.", "B: That's fine. We'll have two, please, one adult, and one child.",
        'A: Right. Two for 5.45. The doors open at 5.']
rp = ['You are with an English friend when you meet another friend. Introduce them to each other.',
      'You are in a coffee bar. You asked for a latte and a muffin but the waiter has brought you an espresso and a piece of chocolate cake.',
      "You are in a hotel. You ring reception because the television in your room isn't working.",
      "You are at the airport and you can't find the check-in desk for your flight to Prague. Ask at the information desk.",
      "You are cooking for some friends. They're all having a drink and chatting. You want them to come to the table and help themselves to the food."]
rpa = [["A: Maria, this is my friend Peter. We came to England together. We come from the same town in Germany.", "B: Hello, Peter. Nice to meet you. I hope you're having a good time."],
       ["A: Excuse me. I don't think this is mine. I ordered a medium latte and a muffin.", 'B: Oh sorry. My mistake. This is for the next table.'],
       ["A: Good evening. Reception? I'm in room 216. My TV isn't working. Can you send someone to fix it?", "B: Of course, sir. I'll send someone immediately."],
       ["A: Excuse me. Can you tell me which is the check-in desk for Prague? I can't see my flight on the screen.",
        "B: Oh dear. You're at the wrong terminal. Flights to Prague go from Terminal 5. You can get a bus to the terminal over there."],
       ["A: OK everyone. The meal's ready! Can you all come to the table? Bring your drinks and just help yourselves to the food.", 'B+C+D: Mmmm. It smells good. Can we sit where we like?']]
ee = {'id': 's7', 'title': '⑧ Everyday English　Everyday situations', 'cont': '連續播放 T1.12 角色扮演', 'blocks': [
    {'h': '1. Where could you hear these lines? Who is talking to who?', 'type': 'qa', 'hide': True, 'num': True, 'hideLabel': '看參考答案',
     'items': [{'q': a, 'as': [{'en': b}]} for a, b in zip(ee1, ee1w)]},
    {'h': '2. Match a line from exercise 1 with a reply (T1.11)', 'type': 'match', 'note': '課本示範：7 → a（Just the one.）', 'left': ee1, 'right': ee2, 'ans': ee2ans,
     'spkRight': True, 'spkLeft': False},
    {'type': 'script', 'title': 'T1.11 錄音稿 — How does each conversation end?', 'orig': T(11), 'lines': t111},
    {'h': 'Roleplay 4. Act out the situations (p147), then listen and compare (T1.12)', 'type': 'qa', 'hide': True, 'num': True, 'hideLabel': '看 T1.12 的說法',
     'items': [{'q': q, 'as': [{'en': x} for x in a], 'orig': C12[i]} for i, (q, a) in enumerate(zip(rp, rpa))]},
    {'type': 'script', 'title': 'T1.12 錄音稿', 'orig': T(12), 'lines': [x for a in rpa for x in a]},
]}

# ---------------------------------------------------------------- Writing
letter_fixed = P('How are you? I’m very well. I came <b>to</b> Dublin two weeks ago <b>to</b> study at a language school. I want <b>to</b> learn <b>English</b> because <b>it</b> is a very important language. I’m <b>staying</b> with <b>an</b> Irish family. They’ve got two <b>sons</b> and a <b>daughter</b>. Mr Kendall is <b>a</b> teacher and Mrs Kendall <b>works</b> in a hospital. The Irish <b>are</b> very kind, but they speak very quickly!',
                 'I study in the morning. My <b>teacher’s</b> name is Ann. She <b>told</b> me that my English is OK, but I <b>make</b> a lot of mistakes. Ann <b>doesn’t</b> give us too much homework, so in the afternoons I <b>always go</b> sightseeing. Dublin is much <b>bigger</b> than my town. I <b>like painting very much</b> and I’m very <b>interested in</b> modern art, so I visit galleries and museums. I’ve met a girl named Martina. She <b>comes</b> from Spain and <b>goes</b> to Trinity College. Last night we <b>went</b> to the cinema, but the film wasn’t very <b>exciting</b>.',
                 '<b>Would</b> you like to visit me? Why don’t you come for a weekend? I’d love to see you.')
corr = [['Prep', 'came in Dublin', 'came <b>to</b> Dublin'], ['Gr', 'for to study', '<b>to</b> study（表目的）'], ['λ', 'I want learn', 'I want <b>to</b> learn'],
        ['P', 'english', '<b>English</b>（語言要大寫）'], ['λ', 'because is', 'because <b>it</b> is'], ['Gr', "I'm stay", "I'm <b>staying</b>"], ['Gr', 'a Irish', '<b>an</b> Irish'],
        ['Gr', 'two son', 'two <b>sons</b>'], ['Sp', 'dauhgter', '<b>daughter</b>'], ['λ', 'is teacher', 'is <b>a</b> teacher'], ['Gr', 'Mrs Kendall work', 'Mrs Kendall <b>works</b>'],
        ['Gr', 'The Irish is', 'The Irish <b>are</b>'], ['P', 'teachers name', "<b>teacher's</b> name"], ['WW', 'She said me', 'She <b>told</b> me'],
        ['WW', 'I do a lot of mistakes', 'I <b>make</b> a lot of mistakes'], ['Gr', "Ann don't", "Ann <b>doesn't</b>"], ['WO', 'I go always', 'I <b>always go</b>'],
        ['Gr', 'more big', '<b>bigger</b>'], ['WO', 'I like very much painting', 'I <b>like painting very much</b>'], ['Gr', 'interesting', '<b>interested</b>'],
        ['Prep', 'interested for', 'interested <b>in</b>'], ['T', 'She came from Spain', 'She <b>comes</b> from Spain'], ['Gr', 'and go to', 'and <b>goes</b> to'],
        ['T', 'Last night we go', 'Last night we <b>went</b>'], ['Sp', 'exiting', '<b>exciting</b>'], ['WW', 'Do you like to visit me?', '<b>Would</b> you like to visit me?']]
wr = {'id': 's8', 'title': '⑨ Writing　An informal letter — Correcting mistakes (1)', 'blocks': [
    {'h': '1. Correction symbols', 'type': 'table', 'head': ['符號', '意思', '符號', '意思'],
     'rows': [['T', 'Tense 時態', 'WW', 'Wrong word 用錯字'], ['Prep', 'Preposition 介系詞', 'P', 'Punctuation 標點（含大寫、所有格）'],
              ['Gr', 'Grammar 文法', 'Sp', 'Spelling 拼字'], ['WO', 'Word order 字序', 'λ', 'Word missing 少字']]},
    {'h': "2. Kati's letter — use the symbols to correct her mistakes", 'type': 'img', 'src': 'img/letter.jpg', 'caption': '課本 p103 原信（老師用符號標出的錯誤）'},
    {'type': 'text', 'html': '<details class="script"><summary>先自己改，再看 26 處訂正對照表</summary>' + '<table class="pat"><tr><th>符號</th><th>原文</th><th>訂正</th></tr>' + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(r) for r in corr) + '</table></details>'},
    {'h': 'The corrected letter', 'type': 'text', 'html': '<details class="script"><summary>看訂正後的全文</summary><div class="passage">' + letter_fixed + '</div></details>'},
    {'h': '3. Answer the questions', 'type': 'qa', 'hide': True, 'num': True,
     'items': [{'q': 'Where is Kati? Where is she staying?', 'as': [{'en': "She's in Dublin, Ireland. She's staying with an Irish family, the Kendalls."}]},
               {'q': 'Why is she there?', 'as': [{'en': "She's studying English at a language school."}]},
               {'q': 'What does she do each day?', 'as': [{'en': 'She studies in the morning, and in the afternoons she always goes sightseeing.'}]},
               {'q': 'What does she do in her free time?', 'as': [{'en': 'She visits galleries and museums because she likes painting and is interested in modern art. Last night she went to the cinema.'}]},
               {'q': 'Who has she met?', 'as': [{'en': 'A girl named Martina, who comes from Spain and goes to Trinity College.'}]}]},
    {'h': '4–5. Your turn', 'type': 'text', 'html': '<p>想像你在另一個城市當學生，用第 3 題的問題回答自己的情況，然後寫一封類似的信給英國朋友。寫完可以交換互改，或貼給我用同一套符號幫你標錯。</p>'},
]}

# ---------------------------------------------------------------- Grammar reference
gr = {'id': 's9', 'title': '⑩ Grammar Reference 1.1–1.6', 'blocks': [
    {'h': '1.1 Tenses', 'type': 'text', 'html': '<p>Unit 1 複習已學過的時態：現在簡單式與進行式、過去簡單式與進行式、現在完成式，也有被動語態。之後各單元會再深入：現在時態 Unit 2、過去時態 Unit 3、現在完成式 Unit 7、被動 Units 2, 3, 7。</p>'},
    {'h': '1.2 Verbs　三種動詞', 'type': 'table', 'head': ['種類', '說明', '例子'], 'rows': [
        ['Auxiliary verbs', '用來組成時態、問句、否定', 'do, be, have'],
        ['Modal auxiliary verbs', '幫助其他動詞，但有自己的意思（must 義務、can 能力）', 'must, can, should, might, will, would'],
        ['Full verbs', '其他所有動詞', 'play, run, help, think, want, go, see, eat …']]},
    {'type': 'list', 'items': [
        {'en': 'I do my washing on Saturdays.', 'zh': 'do 當一般動詞'}, {'en': 'She does a lot of business in Eastern Europe.'},
        {'en': 'We are in class at the moment.', 'zh': 'be 當一般動詞'}, {'en': 'They have three children.', 'zh': 'have 當一般動詞'},
        {'en': 'Do you have a flat? / Have you got a flat?', 'zh': '現在式 have 的兩種形式：have 與 have got'},
        {'en': "He doesn't have a car. / She hasn't got a car."}]},
    {'h': '1.3 Auxiliary verbs and tenses', 'type': 'table', 'head': ['結構', '用途', '例句'], 'rows': [
        ['be + V-ing', '進行式：正在進行、暫時的動作', "He's washing his hair.<br>They were going to work.<br>I've been learning English for two years.<br>I'd like to be lying on the beach right now."],
        ['be + p.p.', '被動語態', 'Paper is made from wood.<br>My car was stolen yesterday.<br>The house has been redecorated.<br>This homework needs to be done tonight.'],
        ['have + p.p.', '完成式（perfect = 在某時間點之前已完成）', 'He has worked in seven different countries.<br>She was crying because she had had some bad news.<br>I\'d like to have met Napoleon.']]},
    {'h': '1.4 Auxiliary verbs and negatives', 'type': 'list', 'items': [
        {'en': "He's working. → He isn't working."}, {'en': "We've seen the play. → We haven't seen the play."},
        {'en': "She works in a bank. → She doesn't work in a bank.", 'zh': '沒有助動詞時用 don\'t / doesn\'t / didn\'t'},
        {'en': "He went on holiday. → He didn't go on holiday."},
        {'en': "He's not playing today. = He isn't playing today.", 'zh': 'be / have 可以縮寫後再接 not'},
        {'en': "I'm not working.", 'zh': '但 I am 只能說 I\'m not（沒有 I amn\'t）'}]},
    {'h': '1.5 Auxiliary verbs and questions', 'type': 'list', 'items': [
        {'en': "She's wearing jeans. → What is she wearing?", 'zh': '主詞和助動詞倒裝'}, {'en': 'You were born in Paris. → Where were you born?'},
        {'en': 'He wants ice-cream. → What does he want?', 'zh': '沒有助動詞時加 do / does / did'},
        {'en': 'Who wants ice-cream?', 'zh': '問主詞（subject question）時不用 do / does / did'},
        {'en': 'What happened to your eye? / What did you do to your eye?'}, {'en': 'Who broke the window? / How did you break the window?'}]},
    {'h': '1.6 Auxiliary verbs and short answers', 'type': 'list', 'items': [
        {'en': 'Are you coming with us? — Yes, I am.', 'zh': '只說 Yes / No 可能顯得沒禮貌，重複助動詞來簡答'},
        {'en': "Have you had breakfast? — No, I haven't."}, {'en': "Does she like walking? — No, she doesn't."}, {'en': 'Did Mary phone? — Yes, she did.'}]},
]}

# ---------------------------------------------------------------- Word list
WL = [  # word, pos, ipa, zh
    ('alleyway', 'n', '/ˈæliweɪ/', '小巷、胡同'), ('archaeology', 'n', '/ˌɑːkiˈɒlədʒi/', '考古學'), ('area', 'n', '/ˈeəriə/', '地區'),
    ('background', 'n', '/ˈbækɡraʊnd/', '背景、出身'), ('barrel', 'n', '/ˈbærəl/', '桶（石油計量單位）'), ('Basque', 'adj', '/bæsk/', '巴斯克的'),
    ('beat', 'v', '/biːt/', '打敗'), ('bilingual', 'adj', '/ˌbaɪˈlɪŋɡwəl/', '雙語的'), ('block', 'n', '/blɒk/', '（一棟）大樓'),
    ('brief', 'v', '/briːf/', '向…簡報'), ('bright', 'adj', '/braɪt/', '聰明的'), ('cancellation', 'n', '/ˌkænsəˈleɪʃn/', '取消（的預約）'),
    ('cherish', 'v', '/ˈtʃerɪʃ/', '珍惜、珍愛'), ('client', 'n', '/ˈklaɪənt/', '客人、客戶'), ('close-knit', 'adj', '/ˌkləʊsˈnɪt/', '關係緊密的'),
    ('communal', 'adj', '/ˈkɒmjʊnl/', '共用的'), ('community', 'n', '/kəˈmjuːnəti/', '社區'), ('cosmopolitan', 'adj', '/ˌkɒzməˈpɒlɪtən/', '國際化的、多元文化的'),
    ('cracked', 'adj', '/krækt/', '有裂痕的'), ('culture', 'n', '/ˈkʌltʃə(r)/', '文化'), ('daylight', 'n', '/ˈdeɪlaɪt/', '日光、白天'),
    ('demolition', 'n', '/ˌdeməˈlɪʃn/', '拆除'), ('destroy', 'v', '/dɪˈstrɔɪ/', '摧毀'), ('dressmaker', 'n', '/ˈdresmeɪkə(r)/', '裁縫師'),
    ('earthquake', 'n', '/ˈɜːθkweɪk/', '地震'), ('elderly', 'adj', '/ˈeldəli/', '年長的'), ('end up', 'v', '/end ˈʌp/', '最後（落得）'),
    ('equator', 'n', '/ɪˈkweɪtə(r)/', '赤道'), ('extended family', 'n', '/ɪkˌstendɪd ˈfæməli/', '大家族（含親戚）'), ('extinct', 'adj', '/ɪkˈstɪŋkt/', '滅絕的'),
    ('fee', 'n', '/fiː/', '費用'), ('filling', 'n', '/ˈfɪlɪŋ/', '（牙齒的）補牙填料'), ('for good', '', '/fə ˈɡʊd/', '永久地'),
    ('forbid', 'v', '/fəˈbɪd/', '禁止'), ('frail', 'adj', '/freɪl/', '虛弱的'), ('frugally', 'adv', '/ˈfruːɡəli/', '節儉地'),
    ('global warming', 'n', '/ˌɡləʊbl ˈwɔːmɪŋ/', '全球暖化'), ('(not) go far', '', '/ˌɡəʊ ˈfɑː(r)/', '（錢）不太夠用'), ('go live', 'v', '/ˌɡəʊ ˈlaɪv/', '正式上線'),
    ('go on about', 'v', '/ɡəʊ ˈɒn əbaʊt/', '一直講、嘮叨'), ('a great deal', '', '/ə ˈɡreɪt ˈdiːl/', '大量'), ('headquarters', 'n', '/ˌhedˈkwɔːtəz/', '總部'),
    ('heritage', 'n', '/ˈherɪtɪdʒ/', '傳承、文化遺產'), ('hold', 'v', '/həʊld/', '（電話）稍候'), ('hopefully', 'adv', '/ˈhəʊpfəli/', '希望、但願'),
    ('hospitality', 'n', '/ˌhɒspɪˈtæləti/', '好客、款待'), ('iceberg', 'n', '/ˈaɪsbɜːɡ/', '冰山'), ('immediate family', 'n', '/ɪˌmiːdiət ˈfæməli/', '直系家屬'),
    ('kit', 'n', '/kɪt/', '（運動）裝備、衣物'), ('life expectancy', 'n', '/ˈlaɪf ɪkˌspektənsi/', '平均壽命'), ('make', 'v', '/meɪk/', '趕上、出席（make the meeting）'),
    ('means', 'n', '/miːnz/', '方法、手段'), ('motto', 'n', '/ˈmɒtəʊ/', '座右銘、家訓'), ('muffin', 'n', '/ˈmʌfɪn/', '瑪芬'),
    ('municipal', 'adj', '/mjuːˈnɪsɪpl/', '市政的'), ('neutral', 'adj', '/ˈnjuːtrəl/', '中立的'), ('nonsense', 'n', '/ˈnɒnsəns/', '胡說、無意義的話'),
    ('noticeable', 'adj', '/ˈnəʊtɪsəbl/', '明顯的'), ('on the clock', '', '/ˌɒn ðə ˈklɒk/', '（里程表上）已跑了'), ('operator', 'n', '/ˈɒpəreɪtə(r)/', '接線員'),
    ('performance', 'n', '/pəˈfɔːməns/', '演出（場次）'), ('PIN number', 'n', '/ˈpɪn ˌnʌmbə(r)/', '密碼'), ('policy', 'n', '/ˈpɒləsi/', '政策'),
    ('preschool', 'n', '/ˈpriːskuːl/', '幼兒園'), ('prestigious', 'adj', '/preˈstɪdʒəs/', '有名望的'), ('presumably', 'adv', '/prɪˈzjuːməbli/', '大概、想必'),
    ('profile', 'n', '/ˈprəʊfaɪl/', '簡介'), ('propaganda', 'n', '/ˌprɒpəˈɡændə/', '宣傳'), ('provide', 'v', '/prəˈvaɪd/', '提供'),
    ('pyjamas', 'n', '/pəˈdʒɑːməz/', '睡衣'), ('raise', 'v', '/reɪz/', '養育'), ('reach', 'v', '/riːtʃ/', '達到'),
    ('regret', 'n', '/rɪˈɡret/', '遺憾、後悔'), ('research', 'n', '/rɪˈsɜːtʃ/', '研究、調查'), ('rubbish', 'n', '/ˈrʌbɪʃ/', '胡說；垃圾；很爛的'),
    ('settle down', 'v', '/ˌsetl ˈdaʊn/', '定居、安頓下來'), ('shortly', 'adv', '/ˈʃɔːtli/', '馬上、不久'), ('similarity', 'n', '/ˌsɪməˈlærəti/', '相似之處'),
    ('slum', 'n', '/slʌm/', '貧民窟'), ('storey', 'n', '/ˈstɔːri/', '樓層'), ('stressed', 'adj', '/strest/', '有壓力的、焦慮的'),
    ('structure', 'n', '/ˈstrʌktʃə(r)/', '結構'), ('stuck', 'adj', '/stʌk/', '卡住的（stuck in traffic 塞車）'), ('suburb', 'n', '/ˈsʌbɜːb/', '郊區'),
    ('survey', 'n', '/ˈsɜːveɪ/', '調查'), ('take away', 'v', '/ˌteɪk əˈweɪ/', '外帶'), ('take home', 'v', '/ˌteɪk ˈhəʊm/', '（稅後）實拿'),
    ('tricky', 'adj', '/ˈtrɪki/', '棘手的'), ('ultimately', 'adv', '/ˈʌltɪmətli/', '最終'), ('urgent', 'adj', '/ˈɜːdʒənt/', '緊急的'),
    ('vote', 'n/v', '/vəʊt/', '投票（權）'), ('well-balanced', 'adj', '/ˌwelˈbælənst/', '（個性）穩定成熟的'), ('widely', 'adv', '/ˈwaɪdli/', '廣泛地')]

# example sentence = first sentence in the unit that contains the word
corpus = []
for src in [kamau, qu]:
    corpus += re.split(r'(?<=[.!?’])\s+', re.sub(r'<[^>]+>', ' ', src))
corpus += [q[3] for q in quiz] + [l.split(': ', 1)[-1] for l in xab + ana + t111 + polite] + [b for a, b in wrong] + ee1 + ee2 + rp
corpus = [re.sub(r'\s+([.,!?’])', r'\1', re.sub(r'\s+', ' ', c)).strip().strip('‘’').replace('’,', ',').strip().rstrip(',') for c in corpus if c.strip()]
stems = {'cherish': 'cherish', 'forbid': 'forbid', 'raise': 'raise', 'reach': 'reach', 'storey': 'storey', 'end up': 'ended up', '(not) go far': "go far",
         'go on about': 'goes on about', 'make': "make the meeting", 'hold': 'Please hold', 'settle down': 'settle down', 'take home': 'takes home',
         'take away': 'take away', 'beat': 'beat', 'provide': 'provide', 'destroy': 'destroyed', 'vote': 'vote', 'brief': 'brief', 'PIN number': 'PIN number',
         'slum': 'slum', 'alleyway': 'alleyways', 'barrel': 'barrels', 'earthquake': 'earthquakes', 'suburb': 'suburbs', 'iceberg': 'iceberg', 'regret': 'regret'}
extra = {'community': 'When the old communities go, the traditional family structure goes too.', 'settle down': 'Ultimately I want to settle down for good in England.',
         'forbid': 'The one-child policy forbids them from having any more.', 'policy': 'The one-child policy forbids them from having any more.','barrel': "It produces 10.9 million barrels per day.", 'destroy': 'The Colossus of Rhodes and the Lighthouse of Alexandria were destroyed by earthquakes hundreds of years ago.',
         'earthquake': 'The Colossus of Rhodes and the Lighthouse of Alexandria were destroyed by earthquakes hundreds of years ago.',
         'regret': 'What regrets or worries do they have now?', 'survey': 'Read the class survey and answer the questions about you.',
         'similarity': 'What similarities and differences can you find?', 'nonsense': 'These sentences all contain the nonsense word uggy.',
         'research': 'Do some research and write six questions about the world, past and present.', 'profile': 'Read the profiles of two families from very different parts of the world.',
         'kit': 'Nick, have you remembered your football kit?', 'immediate family': 'Who is in your immediate family?', 'extended family': 'Name some of your extended family.',
         'area': 'The money helped them move house to a better area.', 'motto': 'Family motto: Try to do your best at all times.',
         'culture': 'You can take the best things from both cultures.', 'fee': "Joyce's school fees cost another £25 a month.",
         'cancellation': "We have a cancellation this afternoon. 2.45 if that's OK?", 'muffin': 'A medium latte and a muffin, please.',
         'operator': 'All our operators are busy at the moment.', 'shortly': 'One of them will be with you shortly.', 'urgent': "It's quite urgent. I've lost a filling.",
         'filling': "It's quite urgent. I've lost a filling.", 'performance': 'The 8.45 performance is sold out.', 'stuck': "I can't make the meeting. I'm stuck in traffic.",
         'tricky': "It's quite tricky.", 'means': 'It was invented by the US Department of Defense as a means of communication.',
         'go live': 'It first went live in October 1969.', 'widely': 'German is the most widely spoken.', 'life expectancy': 'The average life expectancy in Japan is 81.25.',
         'daylight': 'You have 12 hours of daylight every day of the year.', 'equator': 'If you are standing on the equator, you have 12 hours of daylight.',
         'extinct': 'Dinosaurs became extinct 65 million years ago.', 'global warming': "Haven't you heard of global warming?", 'rubbish': "Rubbish! It provides lots.",
         'hopefully': 'Hopefully a job that offers some kind of opportunity to travel.', 'ultimately': 'Ultimately I want to settle down for good in England.',
         'for good': 'Ultimately I want to settle down for good in England.', 'heritage': "I'm very proud of my parents' heritage.", 'neutral': 'I stayed neutral.',
         'presumably': 'They are both bilingual presumably?', 'bilingual': 'They are both bilingual presumably?', 'cosmopolitan': 'We live in Oxford, a cosmopolitan city.',
         'Basque': 'My mum was born in Spain, in the Basque country.', 'background': 'I know you have an interesting background.', 'block': 'Their home is a two-bedroom apartment, one of 20 in a single-storey block.',
         'storey': 'Their home is a two-bedroom apartment, one of 20 in a single-storey block.', 'a great deal': "University will cost a great deal of money.",
         'on the clock': 'His white Toyota has 200,000 miles on the clock.', 'reach': 'The world population reached 6 billion in 1999.', 'vote': 'New Zealand was the first country to give women the vote.',
         'take away': 'Have here or take away?', 'brief': "We'll start without you and brief you later.", 'hold': 'Please hold. Your call is important to us.',
         'make': "I can't make the meeting. I'm stuck in traffic.", 'beat': "Didn't they beat you last time?", 'end up': 'We ended up in the same class.'}


def ex_for(w):
    if w in extra: return extra[w]
    key = stems.get(w, w)
    for c in corpus:
        if re.search(r'\b' + re.escape(key), c, re.I) and len(c) < 220:
            return c
    return ''


words = []
for w, pos, ipa, zh in WL:
    e = ex_for(w)
    words.append({'w': w, 'pos': (pos + '. ' if pos else '') + ipa, 'zh': zh, 'ex': e or w, 'exzh': ''})
missing = [w['w'] for w in words if w['ex'] == w['w']]

U = {'id': 'U01', 'store': 'eng:headway:U01', 'label': 'Unit 1', 'week': 1, 'prefix': 'Headway', 'tag': 'New Headway Intermediate．Unit 1',
     'file': 'U01 Headway Unit 1.html', 'title': 'A world of difference',
     'course': 'New Headway Intermediate 4th edition（Liz and John Soars, Oxford）', 'pages': "Student's Book pp. 6–13 ＋ Writing p103 ＋ Tapescripts pp. 118–119 ＋ Grammar Reference p133 ＋ p147 ＋ Word list p152",
     'sections': [starter, dk, pr, mc_sec, rd, ls_, voc, ee, wr, gr],
     'vocabTitle': '⑪ Word list　Unit 1（課本單字表）', 'vocab': [{'group': 'Unit 1 Word list（%d 個）' % len(words), 'words': words}],
     'quizzes': []}
json.dump(U, open('/home/claude/hw/U01.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(words), 'missing ex:', missing)
