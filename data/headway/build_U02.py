import json, os, re

ORIG = '/home/claude/hw/u2/orig'
HAVE = {int(f[-6:-4]) for f in os.listdir(ORIG) if f.endswith('.mp3')}


def T(n, s=0, e=999):
    return {'f': 'orig/hw4e_int_sbu02-%02d.mp3' % n, 's': s, 'e': e} if n in HAVE else None


def clips(n, starts, end):
    return [T(n, a, (starts[i + 1] - 0.1) if i + 1 < len(starts) else end) for i, a in enumerate(starts)]


def P(*paras):
    return ''.join('<p>' + p + '</p>' for p in paras)


def strip(t):
    return re.sub(r'\[([^\]|]+)[^\]]*\]', r'\1', t)


C9 = clips(9, [5.8, 16.0, 25.0, 35.0, 47.0, 62.0, 74.0, 88.0], 98.2)
C10 = clips(10, [2.1, 5.8, 9.5, 13.0, 16.7, 21.1, 26.0, 30.1, 35.2], 41.3)
NOAUDIO = '（這段原版錄音 Drive 上沒有，只有錄音稿）'

# ------------------------------------------------------------------ Starter
starter = {'id': 's0', 'title': '① Starter　Blue Monday', 'blocks': [
    {'type': 'text', 'html': '<p>T2.1 是 Fats Domino 的歌 <i>Blue Monday</i>。歌詞有版權，這裡不收錄（課本 p119 有），這首歌的原版錄音 Drive 上也沒有，可以自己在串流平台找來聽。</p>'},
    {'type': 'qa', 'hide': True, 'items': [
        {'q': "What is the singer's favourite day of the week?", 'as': [{'en': 'Saturday — he has his money, he has his girlfriend, and he goes out to have fun.'}]},
        {'q': "What's wrong with the other days?", 'as': [{'en': 'Monday to Thursday are hard working days and he is too tired to play. On Sunday morning he has a bad head after Saturday night, and on Sunday evening he has to go to bed because work starts again on Monday.'}]},
        {'q': 'Which days are OK?', 'as': [{'en': 'Friday (it is payday) and Saturday.'}]}]},
]}

# ------------------------------------------------------------------ My favourite day
t22 = {'Vicky': ["I go to a boarding school, so I don't live with my parents during term-time.",
                 "Erm ..., what I like is being with my friends all the time. Whether we're working or just chatting, it's great to know that there's always someone there.",
                 "There's also a lot of freedom. I don't have to tell my parents where I'm going, who I'm going with, you know ...",
                 "Normally Monday is my favourite day because I only have two lessons on a Monday, but I'm having a very bad day today because I have homework from every one of my teachers, and I have to do it now!"],
       'Terry': ['I work in a restaurant in Manchester. I have two days off a week, usually Monday and Wednesday, but my favourite day of the week is, in fact, Friday, even though I work that day.',
                 "It's the best night because all my mates come into the restaurant and we have a great laugh. There's a real buzz to the place, and it doesn't feel like work at all. Time just flies by.",
                 "The restaurant's being redecorated at the moment, so everything's a bit crazy."],
       'Dave': ["I'm a police officer. I like my job because it's challenging, but I live for surfing. I go as often as I can.",
                "I'm opening two shops that sell surfboards in the next few months. The boards are made in South Africa.",
                'Sunday is my favourite day of the week. I get up as early as I can, and spend the day on the beach.'],
       'Jenny': ["Mike and I live on a farm in beautiful countryside. I know we're very lucky, but it's hard work.",
                 'We rarely have a day off at the weekend or Christmas Day, or any day of the year. We have to feed the sheep.',
                 "Now we're lambing, so we aren't getting any sleep, either.",
                 "But I suppose our favourite day is Wednesday because that's the day we generally go hunting. We go on the moors with about twenty friends."]}
fav = {'id': 's1', 'title': '② My favourite day of the week　Present tenses', 'blocks': [
    {'type': 'img', 'src': 'img/people.jpg', 'caption': 'Vicky, Terry, Dave, Jenny and Mike'},
    {'h': '1. What do the people do? What are they doing?', 'type': 'qa', 'hide': True, 'note': '依照片回答，參考答案是我寫的。',
     'items': [{'q': 'What does Vicky do? What\'s she doing?', 'as': [{'en': "She's a schoolgirl. She's doing her homework."}]},
               {'q': "What does Terry do? What's he doing?", 'as': [{'en': "He's a waiter in a restaurant. He's taking an order and laughing with some customers."}]},
               {'q': "What does Dave do? What's he doing?", 'as': [{'en': "He's a police officer. He's talking to a little girl in a park."}]},
               {'q': "What do Jenny and Mike do? What's Jenny doing?", 'as': [{'en': "They're farmers. Jenny is feeding a lamb with a bottle, and Mike is driving a tractor."}]}]},
    {'h': '2. T2.2 What is their favourite day of the week? Why?', 'type': 'qa', 'hide': True,
     'items': [{'q': "Vicky", 'as': [{'en': 'Normally Monday, because she only has two lessons on a Monday.'}]},
               {'q': 'Terry', 'as': [{'en': 'Friday, even though he works — all his mates come into the restaurant and they have a great laugh.'}]},
               {'q': 'Dave', 'as': [{'en': 'Sunday, because he gets up early and spends the day on the beach.'}]},
               {'q': 'Jenny and Mike', 'as': [{'en': 'Wednesday, because that\'s the day they generally go hunting.'}]}]},
    {'h': '3. Listen again and complete the sentences', 'type': 'gap',
     'items': [{'t': "I [don't live|do not live] with my parents during term-time.", 'e': 'Vicky　現在簡單式否定（長期狀態）'},
               {'t': "I ['m having a very bad|am having a very bad] day today.", 'e': 'Vicky　現在進行式（今天暫時的狀況）'},
               {'t': "... it [doesn't feel like|does not feel like] work at all. Time [just flies|flies] by.", 'e': 'Terry　time flies by 時間過得飛快'},
               {'t': "The restaurant ['s being|is being] redecorated at the moment ...", 'e': 'Terry　現在進行式被動'},
               {'t': "I [like my job] because it's challenging, but I [live for] surfing.", 'e': 'Dave　live for sth 為了…而活'},
               {'t': 'The boards [are made] in South Africa.', 'e': 'Dave　現在簡單式被動'},
               {'t': 'We rarely [have a day off] at the weekend or Christmas Day ...', 'e': 'Jenny　rarely + 現在簡單式'},
               {'t': "Now we're lambing, so we [aren't getting any sleep|are not getting any sleep], either.", 'e': 'Jenny　lambing 母羊生小羊的季節'}]},
    {'type': 'script', 'title': 'T2.2 錄音稿' + NOAUDIO, 'lines': [k + ': ' + l for k, v in t22.items() for l in v]},
    {'h': 'Grammar Spot', 'type': 'qa', 'hide': True, 'items': [
        {'q': "What are the tenses? Why are they used? I have two lessons on a Monday. / I'm having a bad day today.",
         'as': [{'en': 'I have = Present Simple: a habit / routine that is always true.', 'zh': '每週一固定的事'},
                {'en': "I'm having = Present Continuous: something happening now / temporary.", 'zh': '今天這個暫時的狀況'},
                {'en': "Other examples in T2.2: I don't live (simple), The restaurant's being redecorated (continuous passive), The boards are made (simple passive), we aren't getting any sleep (continuous)."}]},
        {'q': "Which is right? I like / I'm liking my job. I know / I'm knowing we're very lucky.",
         'as': [{'en': "I like my job. / I know we're very lucky.", 'zh': 'like 和 know 是狀態動詞，不用進行式'},
                {'en': 'State verbs in the box: love, understand, want, cost, need.', 'zh': 'work、enjoy、learn 是動作動詞'}]},
        {'q': 'Adverbs of frequency answer How often? Find examples in T2.2.',
         'as': [{'en': 'normally, usually, rarely, generally, all the time, as often as I can'}]}]},
]}

# ------------------------------------------------------------------ Practice (Dave)
dave_p = ["I'm 46, and I'm divorced. I have two kids, who I see once a fortnight. I live in Devon, in the south-west of England. I'm a police officer. I've been in the police force for over twenty years. I love my job, but my passion is surfing.",
          "I work different shifts. The morning shift starts at 5.00, and I can't stand that because I have to get up at 4.30. My favourite shift is 2.00 in the afternoon till midnight because I get home about 12.30. What's good is that I work ten hours a day for four days, then have three days off.",
          "My job is extremely busy and very hard. But I like it because it's challenging, and I never know what's going to happen. I like working in a team. We look after each other and work together.",
          "My work is very stressful, so I surf to get away from it all. It's just me and the sea, and my mind switches off. I concentrate so hard on what I'm doing that I don't think about anything else.",
          "I go surfing whenever I'm not working. Sometimes I'm on the beach before 7.00 in the morning. I go all over the world surfing. Next month I'm going to Costa Rica, and in the autumn I'm going to Thailand.",
          "I've got a surf school. I teach all ages, from kids to pensioners. The business is doing well. I'm also opening two shops that sell surfboards. The boards are made in South Africa. They're the best.",
          "I like Sundays best of all. I work as a lifeguard all day, then around 6.00 me and my mates barbecue some fish and have a few beers. Fantastic! I've been all round the world, but when I look around me, I think there's nowhere else I'd rather be."]
dave_q = ["What's your background?", 'What hours do you work?', 'What do you think of your job?', 'Why do you like surfing?', 'How often do you go surfing?', 'Do you have a business?', "What's your favourite day of the week?"]
dq_right = ['How often do you go surfing?', 'What do you think of your job?', "What's your background?", 'Do you have a business?', 'Why do you like surfing?', 'What hours do you work?', "What's your favourite day of the week?"]
t24 = [('Has he got any children?', 'Yes, two.'), ('How often does he see them?', 'Once a fortnight.'), ("Why doesn't he like the morning shift?", 'Because he has to get up at 4.30.'),
       ('How many hours a day does he work?', 'Ten.'), ('What does he like about his job?', "He likes it because it's challenging, and he likes working in a team."),
       ("What does he think about while he's surfing?", 'He only thinks about surfing, nothing else.'), ("Where's he going next month?", 'Costa Rica.'),
       ('Is his business doing well?', "Yes, it is. He's opening two shops."), ('What do he and his friends do on Sunday evenings?', 'They eat barbecued fish and drink beer.')]
t24p = ['Has ... any children?', 'How often ... them?', 'Why ... morning shift?', 'How many hours ...?', 'What ... like about his job?', 'What ... think ... while ... surfing?',
        'Where ... next month?', '... business doing well?', 'What ... on Sunday evenings?']
prac = {'id': 's2', 'title': '③ Practice　Dave Telford, police officer and surfer', 'blocks': [
    {'h': '1. Which question goes with which paragraph? (T2.3)', 'type': 'match', 'note': '第 1 段課本已給答案 What\'s your background?',
     'left': [p[:70] + '…' for p in dave_p], 'right': dq_right, 'ans': [dq_right.index(q) for q in dave_q], 'spkLeft': False, 'spkRight': True},
    {'type': 'text', 'html': '<details class="script"><summary>Dave 的完整文章（7 段）</summary><div class="passage">' + ''.join('<p><b>%d　%s</b><br>%s</p>' % (i + 1, q, p) for i, (q, p) in enumerate(zip(dave_q, dave_p))) + '</div></details>'},
    {'type': 'script', 'title': 'T2.3 錄音稿' + NOAUDIO, 'lines': [x for q, p in zip(dave_q, dave_p) for x in ('Q: ' + q, 'D: ' + p)]},
    {'h': '2. Complete the questions about Dave (T2.4)', 'type': 'qa', 'hide': True, 'num': True, 'hideLabel': '看完整問句和回答',
     'items': [{'q': p, 'as': [{'en': q}, {'en': a}]} for p, (q, a) in zip(t24p, t24)]},
    {'type': 'script', 'title': 'T2.4 錄音稿', 'orig': T(4), 'lines': [x for q, a in t24 for x in ('A: ' + q, 'B: ' + a)]},
    {'h': '3–4. Talking about you', 'type': 'list', 'note': '', 'items': [{'en': x} for x in [
        'I visit friends as often as I can.', 'I work eight hours a day.', 'I read a lot when I\'m on holiday.', 'I go swimming on a Sunday.', 'I always have coffee in the morning.',
        'I see my grandparents once a fortnight.', 'I play badminton one evening a week.', 'I go back to my hometown twice a year.', 'I hardly ever watch TV.', 'I go running whenever I\'m not working.']]},
]}

# ------------------------------------------------------------------ Simple and continuous / passive
office = [('A', 'Gosh! I don\'t know anybody! Can you help me? Who are all these people?'),
          ('B', "Uh, well, that's Simon. He's sitting at the top of the table reading something."), ('A', "He's the one with glasses wearing a jumper, right?"), ('B', "Yeah, that's it."),
          ('A', 'And what does he do?'), ('B', "He's the Managing Director. He's the man in charge."), ('A', 'The boss, in other words.'),
          ('B', "Uh huh. He shouts a lot, but he listens as well. Then there's Edward. He's wearing a suit. He's standing up talking to Anna. Edward's the Sales Director. He's charming. He always has a nice word to say to everyone. Anna's standing next to him. She's drinking a coffee. She's wearing a jacket and she's got a scarf round her neck."),
          ('A', 'And Anna is the ...?'), ('B', "Anna's the Accountant. Money, money, money. Very bright, very quick."), ('A', "Ah, OK. And who's that talking on her phone?"),
          ('B', "In the white blouse and blue skirt? That's Jenny; she's the Human Resources Manager, HR Manager. She looks after all the personnel. She's a sweetheart. Everyone loves her. Then there's Matthew. He's the IT Manager. He's only working here for a few months. He's from our New York office. I don't really know him very well."),
          ('A', "He's the guy working on his laptop?"),
          ('B', "That's him. Wearing a shirt, no tie. He knows everything about technology. And finally that's Christina talking to Simon. She's his PA. She's ..."), ('A', 'Sorry. What was that?'),
          ('B', "She's Simon's PA, Personal Assistant. She organizes his diary, but she helps all of us, really. We couldn't cope without her. She runs the whole place, actually. She's wearing a black suit and has fabulous earrings. Very smart."),
          ('A', "Right. I think I've got that ...")]
names = ['Simon', 'Edward', 'Anna', 'Jenny', 'Matthew', 'Christina']
jobs = ['Accountant', 'Human Resources (HR) Manager', 'Managing Director (MD)', 'Personal Assistant (PA)', 'Information Technology (IT) Manager', 'Sales Director']
name_job = [2, 5, 0, 1, 4, 3]
pic = ['d', 'b', 'c', 'f', 'e', 'a']
jobs6 = ['Managing Director', 'Personal Assistant', 'Sales Director', 'IT Manager', 'Accountant', 'HR Manager']
desc = ['is responsible for running the whole company', 'makes appointments and arrangements', 'negotiates prices and contracts', 'runs an IT support team', 'is in charge of budget and cash flow', 'looks after employees']
proj = ['buying new hardware', 'making bookings for a conference', 'visiting new customers in China', 'recruiting new staff', 'discussing plans and targets with the Board', 'preparing a financial report']
proj_ans = [4, 1, 2, 0, 5, 3]
sv = [("I'm not wanting an ice-cream.", 1, "I don't want an ice-cream.", 'want 是狀態動詞'),
      ("Are you understanding what I'm saying?", 1, "Do you understand what I'm saying?", 'understand 是狀態動詞'),
      ("I'm enjoying the course. It's great.", 0, '', 'enjoy 是動作動詞，可以用進行式'),
      ("I'm thinking you're really nice.", 1, "I think you're really nice.", 'think = 認為（意見）時是狀態動詞'),
      ('What are you thinking about?', 0, '', 'think about = 正在想（心理活動），可以用進行式'),
      ("I'm not believing you. You're telling lies.", 1, "I don't believe you. You're telling lies.", 'believe 是狀態動詞；telling lies 是動作，進行式正確'),
      ("I'm knowing you're not agreeing with me.", 1, "I know you don't agree with me.", 'know、agree 都是狀態動詞'),
      ("She's having a lot of money.", 1, 'She has a lot of money.', 'have = 擁有時是狀態動詞（have a bad day 才是動作）')]
stats = [('Nearly half the population (29m) ___ in some form of employment.', ['involve', 'are involved'], 1, '人口「被牽涉」在工作中 → 被動。'),
         ('20% of the workforce ___ by the state.', ['employed', 'are employed'], 1, 'by the state 是施動者 → 被動。(A) employed 缺 be 動詞。'),
         ('The average worker ___ £27,000 a year.', ['pays', 'is paid'], 1, '工人「被付」薪水 → is paid。'),
         ('The average worker ___ £250,000 in tax in his or her lifetime.', ['pays', 'is paid'], 0, '工人自己繳稅 → 主動 pays。'),
         ('Women ___ on average 17% less than men for full-time work.', ['earn', 'are earned'], 0, '女性賺錢 → 主動 earn。'),
         ('Children ___ on average £9 a week pocket money.', ['give', 'are given'], 1, '小孩「被給」零用錢 → are given。'),
         ('The average household ___ £70 per week on transport.', ['spends', 'is spent'], 0, '家庭花錢 → 主動 spends。'),
         ('75% of British households ___ a car.', ['own', 'are owned'], 0, '家庭擁有車 → 主動 own。')]
pas = [("'Can I help you?' 'I['m being served|am being served] (serve), thank you.'", '課本例題'),
       ('A lot of manufactured goods [are made] (make) in Asia.', 'Present Simple passive：一般事實'),
       ("'Why are you getting the bus?' 'My car [is being serviced] (service).'", 'Present Continuous passive：現在正在送修'),
       ('Nearly 50% of the food we buy [is imported] (import).', 'Present Simple passive'),
       ('The banking industry in the UK [is situated] (situate) in London.', 'be situated in 位於'),
       ('[Is] service [included] (include) in the bill?', '問句：Is + 主詞 + p.p.'),
       ('The hotel is closed while the bedrooms [are being modernized|are being modernised] (modernize).', 'while 表示這段期間正在進行 → 進行式被動'),
       ('Footballers [are paid] (pay) far too much money.', 'Present Simple passive')]
sc = {'id': 's3', 'title': '④ Simple and continuous　The Office', 'blocks': [
    {'type': 'img', 'src': 'img/office.jpg', 'caption': 'The Office：a–f 六個人'},
    {'h': "1. T2.5 What are their names? What are their jobs?", 'type': 'match', 'left': names, 'right': jobs, 'ans': name_job, 'spkRight': True,
     'e': ['Simon = d，Managing Director', 'Edward = b，Sales Director', 'Anna = c，Accountant', 'Jenny = f，HR Manager', 'Matthew = e，IT Manager', 'Christina = a，Personal Assistant']},
    {'h': '2. What are the people doing? What are they wearing? What comment is made about each person?', 'type': 'qa', 'hide': True,
     'items': [{'q': 'Simon (d)', 'as': [{'en': "He's sitting at the top of the table reading something. He's wearing glasses and a jumper."}, {'en': 'He shouts a lot, but he listens as well.'}]},
               {'q': 'Edward (b)', 'as': [{'en': "He's standing up talking to Anna. He's wearing a suit."}, {'en': "He's charming. He always has a nice word to say to everyone."}]},
               {'q': 'Anna (c)', 'as': [{'en': "She's drinking a coffee. She's wearing a jacket and a scarf round her neck."}, {'en': 'Very bright, very quick.'}]},
               {'q': 'Jenny (f)', 'as': [{'en': "She's talking on her phone. She's wearing a white blouse and a blue skirt."}, {'en': "She's a sweetheart. Everyone loves her."}]},
               {'q': 'Matthew (e)', 'as': [{'en': "He's working on his laptop. He's wearing a shirt, no tie."}, {'en': "He knows everything about technology. He's only working here for a few months."}]},
               {'q': 'Christina (a)', 'as': [{'en': "She's talking to Simon. She's wearing a black suit and fabulous earrings."}, {'en': "She runs the whole place. They couldn't cope without her."}]}]},
    {'type': 'script', 'title': 'T2.5 錄音稿' + NOAUDIO, 'lines': [a + ': ' + b for a, b in office]},
    {'h': '3. Match a job with a job description', 'type': 'match', 'left': jobs6, 'right': desc, 'ans': [0, 1, 2, 3, 4, 5], 'spkRight': True, 'note': '例：The MD is responsible for running the whole company.'},
    {'h': '3. … and a current project', 'type': 'match', 'left': jobs6, 'right': proj, 'ans': proj_ans, 'spkRight': True, 'note': '例：Currently, he is discussing plans and targets with the Board.'},
    {'h': '4–5. Read the conversation aloud, then make similar ones', 'type': 'list', 'items': [{'en': x} for x in [
        "A: What's your job?", "B: I'm a Human Resources Manager.", 'A: So what do you do exactly?', 'B: I look after the employees and their training.',
        'A: And what are you working on at the moment?', "B: I'm recruiting and interviewing. We're trying to find new staff for our office in Paris."]]},
    {'h': '6. State and activity verbs — right or wrong?', 'type': 'mc', 'qs': [
        {'stem': s, 'o': ['✓ right', '✗ wrong'], 'a': a, 'e': (('<span class="en">' + c + '</span>　') if c else '') + z} for s, a, c, z in sv]},
    {'h': '7. Statistics about jobs and money in the UK — active or passive?', 'type': 'mc', 'qs': [{'stem': s, 'o': o, 'a': a, 'e': e} for s, o, a, e in stats]},
    {'h': '8. Put the verbs in the present passive, simple or continuous', 'type': 'gap', 'items': [{'t': t, 'e': e} for t, e in pas]},
    {'h': 'Project', 'type': 'text', 'html': '<p>訪問一個你認識的人他的工作，再向全班介紹：<span class="en">I talked to …, who\'s a … He …, and he starts work at … He has to … He likes his job because … On his days off he …</span></p>'},
]}

# ------------------------------------------------------------------ Listening
t26 = ['A: Well, I reckon that doctors earn quite a lot.', "B: Yeah. I think so, too. They have a lot of responsibility and a lot of training. I'd say that doctors get about ... £105,000? What do you think?",
       'A: Could be ... or it could be even more, £120,000. One of those two, anyway. Shall we look at the high earners first?', 'B: Uh huh. £750,000 ...', "A: There's one higher ...",
       'B: Oh, is there? Oh, yeah. A million. Mmm.', "A: I'd say ... that has to be the footballer.", "B: Yes, definitely. They do earn ridiculous amounts of money, don't they? So what about £750,000? Who earns three quarters of a million?",
       "A: Erm ... I think that's the lawyer.", 'B: As much as that? What about the senior director? Do lawyers earn more than them?',
       'A: Maybe, maybe not. I suppose the lawyer could be £105,000, and the Senior Director £750,000. Senior Directors are in charge of huge companies.',
       "B: OK. Now ... the pilot. Pilots earn quite a lot, don't they? They need a lot of experience, they have people's lives in their hands ... I think they get ... oh, at least a hundred, a hundred and fifty.",
       "A: Mmm. I know what you mean, but I don't think they get as much as that.", "B: Don't they? Oh. Anyway, there isn't 150 on this list, so ...",
       'A: I reckon pilots get about £65,000 ...', "B: OK. I'd say that's about right ..."]
t27 = ["A: Let's go on down to the bottom. What's the lowest salary?", "B: £11,000. I guess that's the nurse. They don't get paid much, nurses.",
       "A: I thought they earned more than that, actually. I know they don't get much, but even so ... Then there's £12,500, and the next up is £22,500.",
       "B: Oh, look! Supermarket cashier. I don't suppose they get much. £12,500, I'd say.", 'A: OK. That seems about right. What about farmers? How much do they get?',
       "B: I don't know. It depends what sort of farmer. They can earn a fortune, can't they?", "A: I suppose so, yes ... But they're always complaining that supermarkets don't pay them enough for what they produce.",
       'B: I still reckon they get a decent salary. They own so much land! I bet they get 50 or 60 thousand.', "A: No, I think it's much lower. I'd say £22,500.",
       "B: Hmm. Not so sure. Then we've got ... teachers. What do they earn?", 'A: I reckon they get ... um ... £32,000?',
       "B: But it all depends how many years they've worked and how many qualifications they've got.", "A: Yeah, I know, but we're talking about the average. Don't teachers and police officers earn about the same?",
       "B: Do they? I'm not so sure. I'd say that police officers get more. What have we got? £32,000 ... £36,000.", 'A: I think 32 for the police officer and 36 for the teacher.',
       "B: Um, well, actually I'd say the other way round. 36 for the police officer and 32 for the teacher. My mother's a teacher, and she doesn't earn anything like that!",
       "A: What does that leave? We haven't decided about the farmer or the nurse yet.", 'B: I think the nurse gets less than the farmer. She gets the least.',
       'A: Why she? Nurses can be men, you know.', 'B: True. Sorry. Nurses — men and women — earn less than farmers.', 'A: Men and women.', 'B: Absolutely.']
key = [('Doctor', '£105,000'), ('Footballer', '£1 million'), ('Senior Director', '£750,000'), ('Nurse', '£12,500'), ('Supermarket cashier', '£11,000'),
       ('Pilot', '£65,000'), ('Police Officer', '£22,500'), ('Teacher', '£32,000'), ('Lawyer', '£120,000'), ('Farmer', '£36,000')]
lis = {'id': 's4', 'title': '⑤ Listening and speaking　Who earns how much?', 'blocks': [
    {'h': '1. Which job goes with which salary?', 'type': 'img', 'src': 'img/salaries.jpg', 'caption': '平均年薪是 £27,000'},
    {'type': 'text', 'html': '<details class="script"><summary>看正確答案（課本 p147）</summary><table class="pat">' + ''.join('<tr><td>%s</td><td>%s</td></tr>' % k for k in key) + '</table></details>'},
    {'h': '2. T2.6 Part 1', 'type': 'qa', 'hide': True, 'num': True, 'items': [
        {'q': 'Which jobs do they discuss? Which salaries do they agree on?', 'as': [{'en': 'Doctors, footballers, lawyers, senior directors and pilots. They agree that the footballer earns £1 million and the pilot about £65,000.'}]},
        {'q': 'Complete: They think a doctor earns either £___ or £___. They think either a ___ or a ___ earns £750,000. They think a ___ earns about £65,000.',
         'as': [{'en': '£105,000 or £120,000 / a lawyer or a senior director / a pilot'}]},
        {'q': 'What comment do they make about doctors, footballers, senior directors, pilots?',
         'as': [{'en': 'Doctors have a lot of responsibility and a lot of training.'}, {'en': 'Footballers earn ridiculous amounts of money.'},
                {'en': 'Senior directors are in charge of huge companies.'}, {'en': "Pilots need a lot of experience and have people's lives in their hands."}]}]},
    {'type': 'script', 'title': 'T2.6 錄音稿　Part 1', 'orig': T(6), 'lines': t26},
    {'h': '3. T2.7 Part 2', 'type': 'qa', 'hide': True, 'num': True, 'items': [
        {'q': 'Who do they think are the lowest earners?', 'as': [{'en': 'Nurses (£11,000) and supermarket cashiers (£12,500).'}]},
        {'q': 'How much do they think farmers earn?', 'as': [{'en': "They don't agree: one says 50 or 60 thousand, the other says about £22,500."}]},
        {'q': "Do they agree about a teacher's and a police officer's salary?", 'as': [{'en': "No. One thinks £32,000 for the police officer and £36,000 for the teacher; the other thinks it's the other way round."}]},
        {'q': "What is the woman's final point?", 'as': [{'en': 'That nurses can be men too — so they shouldn\'t say "she".'}]}]},
    {'type': 'script', 'title': 'T2.7 錄音稿　Part 2' + NOAUDIO, 'lines': t27},
    {'h': 'Spoken English　Giving opinions', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'Find three more ways of expressing an opinion in T2.6 and T2.7 (besides I reckon / I\'d say / I suppose).', 'as': [{'en': 'I think ..., I guess ..., I bet ..., I don\'t suppose ...'}]},
        {'q': "Agreeing or disagreeing? I think so too. / Definitely. / Absolutely. / I know what you mean, but ... / I'm not sure. / Actually, ...",
         'as': [{'en': 'Agreeing: I think so too. Definitely. Absolutely.'}, {'en': "Disagreeing (politely): I know what you mean, but ... I'm not sure. Actually, ..."}]},
        {'q': 'What do we mean when we say Could be. / Maybe, maybe not. / Possibly.?', 'as': [{'en': "We aren't sure — it might be true, but we don't fully agree.", 'zh': '表示不確定、不完全同意'}]}]},
]}

# ------------------------------------------------------------------ Reading
ch = P('<b>His eccentric habits are known to the world, but the Prince of Wales has every reason to feel content. A man with wide interests and deep passions, he is finally happily married.</b>',
       '<b>1</b>　PRINCE CHARLES is often portrayed as bad-tempered and spoilt. There are stories that every day seven eggs are boiled for his breakfast so that he can find one that is cooked just the way he likes it. His toothpaste is squeezed onto his toothbrush for him. And his bath towel is folded over a chair in a particular way for when he gets out of his royal bath.',
       'He has an enormous private staff – secretaries, deputy secretaries, press officers, four valets, two butlers, housekeepers, two chefs, two chauffeurs, ten gardeners, an army of porters, handymen, cleaners and maids. They are expected to get everything right. When HRH (His Royal Highness) feels they have performed their duties well, they are praised in a royal memo. But if they have made mistakes, they are called into his study and told off. The Prince can get so angry that he has been known to have tantrums, throwing things and screaming with rage.',
       '<b>2　The private and public man</b><br>Charles is eccentric, and he admits it. He talks to trees and plants. He wants to save wildlife, but enjoys hunting, shooting, and fishing. He dresses for dinner, even if he’s eating alone. He’s a great socializer. Poets, artists, writers, broadcasters, politicians, actors and singers all eat at his table. Arriving at Highgrove, his family home, on a Saturday afternoon in time for a stiff Martini, guests are entertained in the height of luxury. They are then sent on their way before lunch on Sunday, having been shown round his beautifully-kept gardens.',
       'The Prince also entertains extravagantly at Sandringham, one of the Queen’s homes, at least twice a year. There are picnic lunches on the beach, expeditions to local churches, and lavish dinners with organic food from Highgrove. Conversation is lively, but the heir to the throne has to be careful what he says, because he knows only too well that anything he says in private may be repeated in public.',
       'The future monarch that we don’t see is a man of great humour, who cares passionately about the state of the British nation, and is devoted to his two children, William and Harry. He is madly in love with ‘his darling wife’, which is how he refers to Camilla in public.',
       '<b>3　A dutiful life</b><br>Together Charles and Camilla perform royal duties, both at home and abroad. He attends over 500 public engagements a year. He visits hospitals, youth groups, performing artists, charities, and business conferences. He hosts receptions to welcome visiting heads of state and VIPs. He travels abroad extensively, as an ambassador to the United Kingdom, representing trade and industry. He works hard to promote greater understanding between different religions. He is also President of the Prince’s Charities, which are active in promoting education, business, the environment, the arts, and opportunities for young people. The group raises over £110 million annually.',
       'Camilla shares Charles’ passion for hunting, and also his interest in conservation of towns and countryside. The one thing she leaves to Charles is skiing. She prefers to stay at home when he makes his annual trip to Klosters in Switzerland.',
       '<b>4　Everything except the top job</b><br>Since his second marriage, Prince Charles has everything he wants except, as Diana (who was killed in a car accident in 1997) used to call it, ‘the top job’. Yet despite not being on the throne, he has worked hard to accomplish so much. He is concerned about the state of the country he loves, and shows his frustration that governments do little to tackle those problems about which he feels so strongly.',
       'The Prince of Wales has his own food company, Duchy Originals. It originally sold biscuits, but is now expanding to become one of Britain’s best-known and most successful organic brands, with over 200 different products, including food, drinks, and hair and body care products.',
       'Charles, well-intentioned, hard-working, conservative and old-fashioned, continues to do his duty as he sees it. But he is no longer alone. One day he will be King, and his darling Camilla will be HRH The Princess Consort.')
rq = [('Part 1', 'What gives you the impression that Charles is extremely wealthy?', 'He has an enormous private staff — secretaries, valets, butlers, chefs, chauffeurs, ten gardeners and an army of porters, cleaners and maids. Seven eggs are boiled for his breakfast every day.'),
      ('Part 1', "What happens to his staff if they do well? What happens if they don't?", "If they do well they are praised in a royal memo. If they make mistakes they are called into his study and told off — he sometimes has tantrums."),
      ('Part 2', 'What is the routine when he entertains at Highgrove and Sandringham?', 'At Highgrove guests arrive on Saturday afternoon for a stiff Martini, are entertained in luxury, are shown round the gardens and leave before Sunday lunch. At Sandringham (at least twice a year) there are picnic lunches on the beach, trips to local churches and lavish dinners with organic food.'),
      ('Part 2', 'What is the private side of Prince Charles?', "He has a great sense of humour, cares passionately about the state of the nation, is devoted to William and Harry, and is madly in love with Camilla."),
      ('Part 3', 'What are some of his public duties?', 'He attends over 500 public engagements a year, visits hospitals, youth groups, artists, charities and business conferences, hosts receptions for heads of state and VIPs, and travels abroad representing UK trade and industry.'),
      ('Part 3', 'What good deeds does he do?', "He promotes understanding between different religions and is President of the Prince's Charities, which raise over £110 million a year for education, business, the environment, the arts and young people."),
      ('Part 4', "'Prince Charles has everything'. What does he have? What doesn't he have?", "He has everything he wants — a happy marriage, wide interests, his own company — except 'the top job': he isn't King."),
      ('Part 4', 'What is Duchy Originals? What is happening to it? What does it sell?', "It's his food company. It is expanding to become one of Britain's best-known organic brands. It started with biscuits and now sells over 200 products: food, drinks, and hair and body care products."),
      ('Part 4', 'What title will Camilla have when Charles is King?', 'HRH The Princess Consort.'),
      ('Part 4', 'In what different ways is Charles referred to?', 'future King, Prince of Wales, HRH (His Royal Highness), the Prince, the heir to the throne, the future monarch')]
adjs = [('hard-working', 0, 'He performs a lot of royal duties and does charity work.（課本示範）'), ('bad-tempered', 1, 'He is portrayed as bad-tempered and has tantrums.'),
        ('spoilt', 1, 'Seven eggs are boiled for his breakfast; his toothpaste is squeezed for him.'), ('eccentric', 2, 'He talks to trees and plants and dresses for dinner even when alone. 可褒可貶，看語氣。'),
        ('old-fashioned', 1, 'He dresses for dinner; he is called conservative and old-fashioned.'), ('sociable', 0, "He's a great socializer — poets, artists and politicians all eat at his table."),
        ('cautious', 0, 'He is careful what he says because anything he says in private may be repeated in public.'), ('passionate', 0, 'He cares passionately about the state of the British nation.'),
        ('frustrated', 1, 'He shows his frustration that governments do little to tackle problems.'), ('successful', 0, 'Duchy Originals is one of Britain\'s most successful organic brands.'),
        ('well-intentioned', 0, 'He wants to save wildlife and works for charities.')]
rd = {'id': 's5', 'title': '⑥ Reading and speaking　Charles, Prince of Wales', 'blocks': [
    {'h': '1–3. Before you read', 'type': 'text', 'html': '<p>1. 課本照片是英國王室成員站在白金漢宮陽台上（照片不收錄）：Prince Charles、Camilla、Prince Harry、the Queen、Prince Philip 等。<br>2. 寫下你知道的 Prince Charles：<span class="en">He\'s about 60. He\'s heir to the British throne.</span><br>3. 你覺得他大部分時間花在什麼？用 0–5 評分：earning a living, hunting, entertaining, travelling, skiing, performing royal duties, being with his family。讀完再回頭看看要不要改（第 5 題）。</p>'},
    {'h': 'The life of a hard-working future King', 'type': 'text', 'html': '<div class="passage">' + ch + '</div>'},
    {'h': '4. Answer the questions after each part', 'type': 'qa', 'hide': True, 'num': True, 'note': '參考答案是我根據文章寫的。',
     'items': [{'q': q, 'qzh': p, 'as': [{'en': a}]} for p, q, a in rq]},
    {'h': 'Vocabulary work　Positive or negative?', 'type': 'mc', 'note': '再想一個 Charles 的例子說明每個形容詞，例子在解析裡。',
     'qs': [{'stem': w, 'o': ['positive', 'negative', 'both / it depends'], 'a': a, 'e': '<span class="en">' + e + '</span>'} for w, a, e in adjs]},
    {'h': 'Discussion', 'type': 'list', 'items': [{'en': 'What do you know about the attitude of the British people to their royal family?'},
                                                  {'en': 'What countries do you know that have a royal family? Are the members of the family popular? What do they do?'}]},
]}

# ------------------------------------------------------------------ Vocabulary and speaking
acts = ['a camping', 'b cooking', 'c DIY', 'd drawing / painting', 'e gardening', 'f keeping fit (running)', 'g yoga / meditation', 'h photography', 'i tennis', 'j playing music', 'k cycling', 'l shopping']
things = [('a drill', 2), ('planting', 4), ('the sales', 11), ('a racket', 8), ('a concert', 9), ('zoom', 7), ('sweating', 5), ('wearing a helmet', 10), ('sketching', 3),
          ('a recipe', 1), ('serving an ace', 8), ('a sleeping bag', 0), ('a screwdriver', 2), ('a bargain', 11), ('keeping fit', 5), ('meditating', 6), ('a torch', 0), ('weeding', 4)]
cats = ['equipment', 'ingredients', 'food preparation', 'ways of cooking']
cook = [('boiling', 3), ('to mix', 2), ('herbs and spices', 1), ('an oven', 0), ('roasting', 3), ('olive oil', 1), ('to chop', 2), ('a casserole dish', 0), ('minced meat', 1),
        ('baking', 3), ('a food processor', 0), ('to weigh', 2)]
john = ['My favourite hobby is cooking, and that\'s a thing you do at home, obviously. I cook most days, though not every day. We also like eating out, you see.',
        "What clothes and equipment do I need? Uh, well, I always wear a chef's apron to protect my clothes, because you can make a mess when you're cooking, and tomatoes and spices change the colour of your clothes forever!",
        "The most important piece of equipment is knives. I'm very fussy about my knives. They're German, and very sharp, and I really look after them.",
        "Obviously in the kitchen you need all sorts of things like pots and pans and casserole dishes and chopping boards and food mixers, but I don't really have a lot of gadgets. I like to keep things simple.",
        "What I like about cooking is the fact that it's creative and it's real. We have to eat, and what we eat is really important, so I like to know that what I'm eating, and what my family is eating, is good.",
        'I actually like all the preparation. Going out shopping, seeing the food, feeling it, smelling it, talking to the people who are selling it, is half the fun.',
        "People often ask me what I like cooking, and I don't really have an answer. Whatever looks good, and whatever I feel like cooking that day.",
        "The best bit is of course seeing people enjoy my food, but what's also very important to me is seeing everyone happy, and enjoying being at the table. It's about the occasion as much as the food."]
voc = {'id': 's6', 'title': '⑦ Vocabulary and speaking　Free time activities', 'blocks': [
    {'h': '1. What do you do when you aren\'t working?', 'type': 'list', 'items': [{'en': 'go on the Net'}, {'en': 'play golf'}, {'en': 'go for a run'}]},
    {'h': '2. What activities can you see in the photos?', 'type': 'img', 'src': 'img/activities.jpg', 'caption': 'a–l'},
    {'type': 'qa', 'hide': True, 'hideLabel': '看參考答案', 'items': [{'q': 'Photos a–l', 'as': [{'en': ', '.join(acts)}]}]},
    {'h': '3. Which of these things go with the activities?', 'type': 'match', 'left': [t for t, a in things], 'right': acts, 'ans': [a for t, a in things], 'spkRight': False},
    {'h': '4. Complete the diagram about cooking', 'type': 'match', 'note': '課本示範：equipment = a saucepan, ingredients = eggs, food preparation = to peel, ways of cooking = frying',
     'left': [w for w, c in cook], 'right': cats, 'ans': [c for w, c in cook], 'spkRight': False},
    {'h': '6. T2.8 Listen to John talking about his hobby — make notes', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'Favourite hobby', 'as': [{'en': 'Cooking.'}]},
        {'q': 'Where and when he does it', 'as': [{'en': 'At home, most days but not every day (they also like eating out).'}]},
        {'q': 'Clothes and equipment', 'as': [{'en': "A chef's apron; his German knives (very sharp — the most important thing); pots and pans, casserole dishes, chopping boards, food mixers — but not many gadgets."}]},
        {'q': 'What he likes about it', 'as': [{'en': "It's creative and real; he knows that what his family eats is good. He likes all the preparation — shopping for the food is half the fun."}]},
        {'q': 'The best bit', 'as': [{'en': 'Seeing people enjoy his food and everyone being happy at the table.'}]}]},
    {'type': 'script', 'title': 'T2.8 錄音稿', 'orig': T(8), 'lines': john},
]}

# ------------------------------------------------------------------ Everyday English
lars = [("So what do you think of Liverpool, Lars?", 'really interesting/old city/lovely buildings/people so friendly',
         "It's really interesting. Liverpool's such an old city, isn't it? There are some lovely buildings, and the people are so friendly!"),
        ("Yes, they are, aren't they? When did you get here?", '... ago/plane from Oslo/a bit late/didn\'t matter', "Two days ago. I got the plane from Oslo. We were a bit late landing, but it didn't matter."),
        ('Oh, good. Where are you staying in Liverpool?', '... Grand Hotel/convenient for the office/room not very big/OK', "At the Grand Hotel. It's very convenient for the office. My room isn't very big, but it's OK."),
        ('What a pity! Never mind. Where are you from?', 'Norway/born in Bergen/live in a suburb of Oslo/pretty/sea', "Well, from Norway. I was born in Bergen, but I live in a suburb of Oslo. It's very pretty, and it's not far from the sea."),
        ('Really? It sounds beautiful. Your English is very good. Where did you learn it?', '... very kind/a lot of mistakes/school for years/been to England quite a few times',
         "That's very kind of you, but I know I make a lot of mistakes. I learned it at school for years, and I've been to England quite a few times."),
        ('Oh, have you? How interesting! And what are you doing here in Liverpool, Lars?', '... attending a conference/here for five days/home on the 17th', "I'm attending a conference. I'm here for five days, and I'm going home on the 17th."),
        ('Oh, so soon! And have you managed to get around our city yet?', "... not seen very much/a walk along the riverside/taken a ferry across the Mersey/not seen the Beatles' Exhibition yet",
         "I haven't seen very much. I've been for a walk along the riverside and I've taken a ferry across the Mersey, but I haven't seen the Beatles' Exhibition yet."),
        ("Well, I hope you enjoy it. Don't work too hard!", '... try to enjoy myself/bye/nice to talk', "I'll try to enjoy myself! Bye. It was nice to talk to you.")]
soft = [('It\'s expensive. (bit)', "It's a bit expensive."), ("It's hard. (quite)", "It's quite hard."), ("It's cold. (warm)", "It isn't very warm.|It's not very warm."),
        ("They're rude. (friendly)", "They aren't very friendly.|They're not very friendly."), ('I earn very little. (much)', "I don't earn very much."), ("There's nothing to do. (very much)", "There isn't very much to do.|There's not very much to do.")]
t211 = [('Who do you work for?', "Siemens. I've been with them for four years. They're a good company. How about you?"),
        ('Do you enjoy your job?', "Yes, I do. It's quite hard, but I enjoy the challenge. I don't earn very much. What about you? Do you like your job?"),
        ('Where do you come from?', "I was born in Montreal, and I've lived there all my life with my parents. I'd like to live abroad some time."),
        ('Have you been to New York?', "No, I haven't, but I'd love to. I've heard it's one of the most amazing cities in the world. Have you been there?"),
        ("What do you do when you're not working?", 'Well, I like horse-riding, and I play golf. And I love music, so I often go to concerts. Do you?'),
        ("The weather's amazing at the moment, isn't it?", "Yes, it's so mild. We haven't had any really cold weather at all! Have you heard a weather forecast for the weekend? It's supposed to be good, isn't it?"),
        ('Are you having a holiday this year?', "Yes, I'm going to Mexico with some friends. I haven't been there before, so I'm really looking forward to it. What about you?"),
        ("This city's very exciting, isn't it?", "Really? Do you think so? There isn't very much to do. I get so bored here. What do you find to do?"),
        ("What's your favourite programme on television?", "I haven't got a favourite, but I like soaps and documentaries. And quiz shows. And the news. I suppose I like everything. What about you?")]
ee = {'id': 's7', 'title': '⑧ Everyday English　Making small talk', 'cont': '連續播放 T2.9', 'blocks': [
    {'h': '1. When do we make small talk? Who with? What about?', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'When / who with / what about?', 'as': [{'en': "When we meet people we don't know well — at work, at a party, at a conference, waiting for a bus. We talk about safe topics: the weather, where people are from, their journey, their job, the city, holidays."}]}]},
    {'h': '2. T2.9 Ann and Lars — use the prompts to make Lars\'s lines', 'type': 'qa', 'hide': True, 'hideLabel': '看 Lars 的完整說法',
     'note': '先看 Lars 的提示自己說成完整句子，再看答案、聽錄音。Where are they? In Liverpool — Lars is attending a conference.',
     'items': [{'q': 'Ann: ' + a, 'as': [{'en': 'Lars: ' + c}], 'note': '提示：' + b, 'orig': C9[i]} for i, (a, b, c) in enumerate(lars)]},
    {'h': '3. What information does Lars add? How does Ann show she\'s interested?', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'Lars adds information', 'as': [{'en': "He doesn't just answer — he adds details: Two days ago. I got the plane from Oslo. We were a bit late landing ... / I was born in Bergen, but I live in a suburb of Oslo."}]},
        {'q': 'Ann shows interest', 'as': [{'en': "Yes, they are, aren't they? / Oh, good. / What a pity! Never mind. / Really? It sounds beautiful. / Oh, have you? How interesting! / Oh, so soon!"}]}]},
    {'h': 'Spoken English　Softening a negative comment', 'type': 'gap', 'note': '用括號裡的字把負面評論說得委婉一點（如 We were <b>a bit</b> late landing. / My room <b>isn\'t very big</b>, but it\'s OK.）。',
     'items': [{'t': '%s → [%s]' % (a, b), 'say': b.split('|')[0]} for a, b in soft]},
    {'h': '5. T2.10 Answer the questions — make a comment, add information, ask a question (T2.11)', 'type': 'qa', 'hide': True, 'num': True, 'hideLabel': '看 T2.11 的回答',
     'items': [{'q': q, 'as': [{'en': a}], 'orig': C10[i]} for i, (q, a) in enumerate(t211)]},
    {'type': 'script', 'title': 'T2.11 錄音稿' + NOAUDIO, 'lines': [x for q, a in t211 for x in ('A: ' + q, 'B: ' + a)]},
    {'h': '6. Roleplay', 'type': 'text', 'html': '<p>你在國外出差，幫自己編一個名字和背景，在社交場合跟別人閒聊：問問題、回答時補充資訊、表示有興趣。</p>'},
]}
# gap for softening: use bracket answers that contain the whole sentence -> make the blank the full sentence

# ------------------------------------------------------------------ Writing
lines10 = [('Great to hear from you again.', 0), ("I am writing in response to your advertisement in today's Guardian for an IT consultant.", 2),
           ('Give my regards to Robert and all the family.', 1), ("I'm sorry I haven't been in touch for so long but you know how it is.", 0),
           ('Thank you for your invoice of April 16th. Please find enclosed a cheque for the full amount.', 2), ('Write or, better still, email me soon.', 1),
           ('We trust this arrangement meets with your satisfaction.', 3), ('Just a note to say thank you so much for having me to stay last weekend.', 0),
           ("Take care. I can't wait to see you next week.", 1), ('I look forward to hearing from you at your earliest convenience.', 3)]
beg = ["Dear Jane, thanks for your email. It's great to hear from you after so long.", "Dear Mr Smith, We have received your order and payment for the Children's Encyclopaedia CD-ROM.",
       "Hi Pete, Any chance you're free next Saturday evening?", 'Dear John and Liz, Thank you so much for a great evening and meal.']
nxt = ['a  We had no idea John was such a good cook!', "b  It's good to catch up on all your news. I've been pretty busy lately too. I've just started a new job.",
       'c  Unfortunately your cheque for £90 did not include postage of £7.50.', "d  Chris and Nick are coming over and we wondered if you'd like to join us."]
end = ['e  Let me know asap. All the best, Danny', 'f  We apologize for the inconvenience. Your order will be processed as soon as we receive the additional amount. Yours sincerely, Pigeon Publishing',
       "g  Let's meet soon. Give my love to Alan and the boys. Yours, Julie", 'h  Thanks again. We hope to see you both soon. Love Vicky and Jamie']
wr = {'id': 's8', 'title': '⑨ Writing　Letters and emails — formal and informal', 'blocks': [
    {'h': '1. Formal or informal? Beginning or ending?', 'type': 'mc', 'qs': [
        {'stem': s, 'o': ['informal — beginning', 'informal — ending', 'formal — beginning', 'formal — ending'], 'a': a,
         'e': ['口語、親切的開頭', '朋友間的結尾', '正式信件開頭（I am writing / Thank you for your …）', '正式結尾（I look forward to … / We trust …）'][a]} for s, a in lines10]},
    {'h': '2. Match the beginnings with their next line …', 'type': 'match', 'left': beg, 'right': nxt, 'ans': [1, 2, 3, 0], 'spkRight': False},
    {'h': '… and ending', 'type': 'match', 'left': beg, 'right': end, 'ans': [2, 1, 0, 3], 'spkRight': False},
    {'h': '3. Which letter or email is …?', 'type': 'qa', 'hide': True, 'items': [
        {'q': 'an invitation', 'as': [{'en': "3 (Hi Pete) — Any chance you're free ...? / we wondered if you'd like to join us / Let me know asap."}]},
        {'q': 'a formal request', 'as': [{'en': '2 (Dear Mr Smith) — Unfortunately your cheque ... did not include postage / We apologize for the inconvenience / Yours sincerely.'}]},
        {'q': 'exchanging news', 'as': [{'en': "1 (Dear Jane) — It's good to catch up on all your news / I've just started a new job."}]},
        {'q': 'saying thank you', 'as': [{'en': '4 (Dear John and Liz) — Thank you so much for a great evening / Thanks again.'}]}]},
    {'h': '4. Your turn', 'type': 'text', 'html': '<p>你剛找到一個老朋友的 email，寫信給他：說說你的生活和工作近況，也問問他的近況。寫好可以貼給我幫你改。</p>'},
]}

# ------------------------------------------------------------------ Grammar reference
gr = {'id': 's9', 'title': '⑩ Grammar Reference 2.1–2.6', 'blocks': [
    {'h': '2.1 Present Simple', 'type': 'table', 'head': ['用法', '例句'], 'rows': [
        ['重複發生的動作（習慣）', 'I go to work by car.<br>She drinks ten cups of coffee a day.'], ['永遠為真的事實', 'Ronaldo comes from Brazil.<br>My daughter has brown eyes.'],
        ['長期為真的狀態', 'He works in a bank.<br>I live in a flat near the centre of town.']]},
    {'type': 'text', 'html': '<p>he/she/it 的拼法：一般加 -s（wants）；-ss, -sh, -ch, -x, -o 結尾加 -es（kisses, washes, watches, fixes, goes）；子音＋y 改 -ies（carries, flies），母音＋y 只加 -s（buys, plays）。</p>'},
    {'h': '2.2 Adverbs of frequency', 'type': 'text', 'html': '<p>0% never → rarely → hardly ever → not often → sometimes → often → usually → always 100%</p><p>放在一般動詞前、be 動詞後：<span class="en">I usually start at 9.00. / They\'re usually here by now.</span>　sometimes 和 usually 也可以放句首或句尾。</p>'},
    {'h': '2.3 Present Continuous', 'type': 'table', 'head': ['用法', '例句'], 'rows': [
        ['現在正在發生', "Don't turn the TV off. I'm watching it."], ['這段期間正在進行（不一定是說話當下）', "Don't take that book. Jane's reading it.<br>I'm doing a French evening class this year."],
        ['暫時的情況', "Peter is a student, but he's working as a waiter during the holidays."], ['已安排好的未來計畫', "I'm having lunch with Glenda tomorrow."]]},
    {'type': 'text', 'html': '<p>-ing 拼法：一般直接加（going）；字尾一個 e 去 e（coming），但 lie → lying；-ee 不去（seeing）；單音節「子音＋母音＋子音」重複字尾（stopping, running），但 -y、-w 不重複（playing, showing）。</p>'},
    {'h': '2.4 State verbs', 'type': 'table', 'head': ['類別', '常見動詞'], 'rows': [
        ['想法與意見', 'believe, think, understand, suppose, expect, agree, doubt, know, remember, forget, promise, mean, imagine, realize, deserve, guess'],
        ['情緒與感受', 'like, love, hate, care, hope, wish, want, prefer, adore, dislike'],
        ['擁有與存在', 'belong, own, have, possess, contain, cost, seem, matter, need, depend, weigh, resemble, fit, involve'],
        ['感官', 'look, hear, taste, smell, feel, sound（人當主詞常用 can：I can hear someone crying.）']]},
    {'type': 'list', 'items': [
        {'en': "I think you're right. / We're thinking of going to the cinema.", 'zh': '意見（狀態）／正在考慮（活動）'},
        {'en': "He has a lot of money. / She's having a bad day.", 'zh': '擁有／經歷'},
        {'en': 'I see what you mean. / Are you seeing Nigel tomorrow?', 'zh': '理解／見面'},
        {'en': "The soup tastes awful. / I'm tasting the soup to see if it needs salt.", 'zh': '狀態／動作'}]},
    {'h': '2.5 The passive', 'type': 'text', 'html': '<p>to be + 過去分詞，be 動詞的時態決定被動的時態：<span class="en">Are you being served? / My car is insured with ASM. / Were you taken to visit the cathedral? / I\'ve been invited to a wedding.</span></p>'
                                                         '<p>被動把焦點放在受詞上。施動者不知道、不重要或很明顯時省略 by：<span class="en">I was burgled last night. / This bridge was built in 1886. / I was fined £100 for speeding.</span></p>'
                                                         '<p>被動語氣較正式，常見於公告；口語常改用 you / we / they 泛指：<span class="en">They\'re building a new department store in the city centre.</span></p>'},
    {'h': '2.6 Present Simple and Continuous passive', 'type': 'list', 'items': [
        {'en': 'Most workers are paid monthly.', 'zh': 'am/is/are + p.p.'}, {'en': 'Is service included in the bill?'},
        {'en': 'This road is being widened.', 'zh': 'am/is/are being + p.p.'}, {'en': 'The house is being redecorated at the moment.'}]},
]}

# ------------------------------------------------------------------ Word list
WL = [('accomplish', 'v', '完成、達成'), ('actually', 'adv', '其實、實際上'), ('amazing', 'adj', '驚人的、很棒的'), ('ambassador', 'n', '大使、代表'), ('annual', 'adj', '每年的'),
      ('attend', 'v', '出席、參加'), ('bake', 'v', '烘烤'), ('banking', 'n', '銀行業'), ('bargain', 'n', '便宜貨、划算的東西'), ('be in touch', '', '保持聯絡'),
      ('surfboard', 'n', '衝浪板'), ('boarding school', 'n', '寄宿學校'), ('boil', 'v', '煮沸、水煮'), ('broadcaster', 'n', '廣播員、主持人'), ('budget', 'n', '預算'),
      ('butler', 'n', '男管家'), ('buzz', 'n', '熱鬧的氣氛'), ('cash flow', 'n', '現金流'), ('cashier', 'n', '收銀員'), ('casserole dish', 'n', '砂鍋、燉鍋'),
      ('catch up on', 'phr v', '趕上、了解（近況）'), ('challenging', 'adj', '有挑戰性的'), ('charity', 'n', '慈善機構'), ('charming', 'adj', '迷人的、有魅力的'), ('cheque', 'n', '支票'),
      ('chop', 'v', '切碎'), ('concentrate', 'v', '專心'), ('concerned', 'adj', '擔心的、關心的'), ('conservative', 'adj', '保守的'), ('convenient', 'adj', '方便的'),
      ('cope', 'v', '應付、處理'), ('day off', 'n', '休假日'), ('decent', 'adj', '像樣的、不錯的'), ('deputy', 'n', '副手、代理人'), ('documentary', 'n', '紀錄片'),
      ('drill', 'n', '電鑽'), ('dutiful', 'adj', '盡責的'), ('duty', 'n', '職責、義務'), ('earn a living', '', '謀生'), ('earner', 'n', '賺錢的人'),
      ('eccentric', 'adj', '古怪的'), ('employee', 'n', '員工'), ('engagement', 'n', '（公開）活動、約定'), ('enormous', 'adj', '巨大的'), ('expand', 'v', '擴張'),
      ('extensively', 'adv', '廣泛地'), ('extravagantly', 'adv', '奢華地'), ('ferry', 'n', '渡輪'), ('fly by', 'v', '（時間）飛逝'), ('food processor', 'n', '食物調理機'),
      ('frustration', 'n', '挫折感、沮喪'), ('fry', 'v', '煎、炸'), ('get away from it all', 'v', '遠離一切（去放鬆）'), ('goods', 'n pl', '商品、貨物'), ('handyman', 'n', '雜工、修理工'),
      ('hardware', 'n', '（電腦）硬體'), ('hard-working', 'adj', '努力的'), ('head of state', 'n', '國家元首'), ('heir', 'n', '繼承人'), ('helmet', 'n', '安全帽'),
      ('herb', 'n', '香草'), ('honey', 'n', '親愛的（暱稱）；蜂蜜'), ('host', 'v', '主辦、招待'), ('housekeeper', 'n', '管家'), ('huge', 'adj', '巨大的'),
      ('human resources', 'n', '人力資源'), ('hunting', 'n', '打獵'), ('in charge', '', '負責、主管'), ('in response to', '', '回應'), ('include', 'v', '包含'),
      ('inconvenience', 'n', '不便'), ('industry', 'n', '產業'), ('invoice', 'n', '發票、請款單'), ('involve', 'v', '牽涉、包含'), ('keep fit', 'v', '保持健康'),
      ('land', 'v', '降落'), ('laptop', 'n', '筆電'), ('lavish', 'adj', '豪華的'), ('lifeguard', 'n', '救生員'), ('lifetime', 'n', '一生'),
      ('lively', 'adj', '熱烈的、活潑的'), ('madly', 'adv', '瘋狂地'), ('maid', 'n', '女僕'), ('managing director', 'n', '總經理'), ('manufacture', 'v', '製造'),
      ('meditate', 'v', '冥想'), ('memo', 'n', '備忘錄、便箋'), ('mild', 'adj', '溫和的（天氣）'), ('minced meat', 'n', '絞肉'), ('mix', 'v', '混合、攪拌'),
      ('modernize', 'v', '現代化、翻新'), ('monarch', 'n', '君主'), ('negotiate', 'v', '談判、協商'), ('occupy', 'v', '佔據（時間）'), ('organic', 'adj', '有機的'),
      ('payment', 'n', '付款'), ('peel', 'v', '削皮'), ('personnel', 'n', '全體員工'), ('plant', 'v', '種植'), ('politician', 'n', '政治人物'),
      ('porter', 'n', '搬運工、門房'), ('portray', 'v', '描繪'), ('praise', 'v', '稱讚'), ('product', 'n', '產品'), ('promote', 'v', '推廣、促進'),
      ('qualification', 'n', '資格、學歷'), ('racket', 'n', '球拍'), ('reception', 'n', '歡迎會、接待會'), ('reckon', 'v', '認為'), ('recruit', 'v', '招募'),
      ('redecorate', 'v', '重新裝潢'), ('ridiculous', 'adj', '荒謬的'), ('riverside', 'n', '河邊'), ('roast', 'v', '烤（肉）'), ('sales', 'n pl', '折扣季、拍賣'),
      ('screwdriver', 'n', '螺絲起子'), ('serve an ace', 'v', '發球得分（愛司球）'), ('service', 'v', '保養、維修'), ('shift', 'n', '班（輪班）'), ('shooting', 'n', '打獵（射擊）'),
      ('situate', 'v', '使位於（be situated in）'), ('sketch', 'v', '素描'), ('small talk', 'n', '閒聊'), ('soap', 'n', '肥皂劇'), ('socializer', 'n', '愛交際的人'),
      ('squeeze', 'v', '擠'), ('state', 'n', '國家、政府；狀態'), ('stiff', 'adj', '（酒）很烈的'), ('support', 'n', '支援、支持'), ('sweat', 'v', '流汗'),
      ('sweetheart', 'n', '可愛的人、好人'), ('tackle', 'v', '處理、應付'), ('tantrum', 'n', '發脾氣'), ('tax', 'n', '稅'), ('tell off', 'v', '責罵'),
      ('term-time', 'n', '學期期間'), ('throne', 'n', '王位'), ('torch', 'n', '手電筒（英式）'), ('trade', 'n', '貿易'), ('training', 'n', '訓練'),
      ('understanding', 'n', '理解、相互了解'), ('valet', 'n', '貼身男僕'), ('VIP', 'n', '貴賓'), ('weed', 'v', '除草'), ('weigh', 'v', '秤重'),
      ('well-intentioned', 'adj', '出於好意的'), ('workforce', 'n', '勞動人口、全體員工'), ('zoom', 'n', '變焦（鏡頭）')]

corpus = []
for src in [ch, ''.join(dave_p)]:
    corpus += re.split(r'(?<=[.!?’])\s+', re.sub(r'<[^>]+>', ' ', src))
for v in t22.values():
    for l in v: corpus += re.split(r'(?<=[.!?])\s+', l)
for l in [b for a, b in office] + t26 + t27 + john + [c for a, b, c in lars] + [a for q, a in t211] + [q for q, a in t211] + beg + nxt + end + [s for s, a in lines10] + desc + proj + \
        [strip(t) for t, e in pas] + [s for s, o, a, e in stats]:
    corpus += re.split(r'(?<=[.!?])\s+', re.sub(r'^[A-Z]:\s*', '', l))
corpus += ['Which of these things go with the activities? ' + t for t, a in things][:0] + [t for t, a in things] + [w for w, c in cook] + [q for p_, q, a in rq] + [a for p_, q, a in rq] + [e for w, a, e in adjs]
corpus = [re.sub(r'\s+([.,!?’])', r'\1', re.sub(r'\s+', ' ', c)).strip().strip('‘’').rstrip(',').strip() for c in corpus if c.strip()]
corpus = [c.replace(' ___ ', ' … ') for c in corpus]
stems = {'surfboard': 'surfboards', 'catch up on': 'catch up on', 'earn a living': 'earning a living', 'get away from it all': 'get away from it all', 'fly by': 'flies by',
         'in charge': 'in charge', 'be in touch': 'been in touch', 'tell off': 'told off', 'serve an ace': 'serving an ace', 'situate': 'situated', 'land': 'landing',
         'redecorate': 'redecorated', 'manufacture': 'manufactured', 'modernize': 'moderni', 'service': 'serviced', 'keep fit': 'keeping fit', 'recruit': 'recruiting',
         'sketch': 'sketching', 'weed': 'weeding', 'meditate': 'meditating', 'plant': 'planting', 'sweat': 'sweating', 'squeeze': 'squeezed', 'praise': 'praised',
         'portray': 'portrayed', 'occupy': 'occupies', 'host': 'hosts', 'promote': 'promote', 'expand': 'expanding', 'chop': 'to chop', 'peel': 'to peel', 'mix': 'to mix',
         'weigh': 'to weigh', 'fry': 'frying', 'boil': 'boiled', 'roast': 'roasting', 'bake': 'baking', 'herb': 'herbs', 'goods': 'goods', 'sales': 'the sales',
         'state': 'the state', 'honey': 'my honey', 'shift': 'shift', 'involve': 'involved', 'include': 'include', 'attend': 'attend', 'cope': 'cope', 'reckon': 'reckon',
         'negotiate': 'negotiates', 'tackle': 'tackle', 'accomplish': 'accomplish', 'concentrate': 'concentrate', 'employee': 'employees', 'earner': 'earners', 'duty': 'duties',
         'engagement': 'engagements', 'politician': 'politicians', 'broadcaster': 'broadcasters', 'porter': 'porters', 'maid': 'maids', 'valet': 'valets', 'butler': 'butlers',
         'handyman': 'handymen', 'housekeeper': 'housekeepers', 'tantrum': 'tantrums', 'product': 'products', 'qualification': 'qualifications', 'documentary': 'documentaries',
         'soap': 'soaps', 'head of state': 'heads of state', 'VIP': 'VIPs', 'charity': 'charities', 'deputy': 'deputy'}
extra = {'bake': 'baking', 'chop': 'to chop', 'mix': 'to mix', 'peel': 'to peel', 'weigh': 'to weigh', 'fry': 'frying', 'roast': 'roasting',
         'herb': 'herbs and spices', 'minced meat': 'minced meat', 'zoom': 'zoom', 'serve an ace': 'serving an ace', 'sketch': 'sketching', 'sweat': 'sweating', 'weed': 'weeding',
         'plant': 'planting', 'meditate': 'meditating', 'keep fit': 'keeping fit',
         'earn a living': 'What do you think occupies most of his time? Earning a living, hunting, entertaining ...', 'expand': "It is now expanding to become one of Britain's best-known organic brands.",
         'product': 'Duchy Originals has over 200 different products.', 'involve': 'Nearly half the population are involved in some form of employment.',
         'deputy': 'He has an enormous private staff: secretaries, deputy secretaries, press officers ...',
         'cashier': 'Supermarket cashier. I don\'t suppose they get much.', 'boarding school': "I go to a boarding school, so I don't live with my parents during term-time.",
         'term-time': "I don't live with my parents during term-time.", 'honey': 'Got my money and my honey — and I\'m out on the town.（歌詞的意思：有錢也有女朋友）',
         'stiff': 'Guests arrive on a Saturday afternoon in time for a stiff Martini.', 'helmet': 'wearing a helmet', 'racket': 'a racket', 'torch': 'a torch',
         'drill': 'a drill', 'screwdriver': 'a screwdriver', 'zoom': 'zoom', 'bargain': 'a bargain', 'minced meat': 'minced meat', 'food processor': 'a food processor',
         'casserole dish': 'a casserole dish', 'laptop': "He's the guy working on his laptop?", 'mild': "Yes, it's so mild. We haven't had any really cold weather at all!",
         'socializer': "He's a great socializer.", 'small talk': 'When do we make small talk?', 'buzz': "There's a real buzz to the place.", 'riverside': "I've been for a walk along the riverside.",
         'ferry': "I've taken a ferry across the Mersey.", 'lifeguard': 'I work as a lifeguard all day.', 'inconvenience': 'We apologize for the inconvenience.',
         'invoice': 'Thank you for your invoice of April 16th.', 'cheque': 'Please find enclosed a cheque for the full amount.', 'in response to': 'I am writing in response to your advertisement.',
         'payment': "We have received your order and payment.", 'sweetheart': "She's a sweetheart. Everyone loves her.", 'personnel': 'She looks after all the personnel.',
         'shooting': 'He wants to save wildlife, but enjoys hunting, shooting, and fishing.', 'hunting': 'He wants to save wildlife, but enjoys hunting, shooting, and fishing.',
         'workforce': '20% of the workforce are employed by the state.', 'lifetime': 'The average worker pays £250,000 in tax in his or her lifetime.',
         'tax': 'The average worker pays £250,000 in tax in his or her lifetime.', 'banking': 'The banking industry in the UK is situated in London.',
         'industry': 'The banking industry in the UK is situated in London.', 'support': 'runs an IT support team', 'hardware': 'buying new hardware', 'budget': 'is in charge of budget and cash flow',
         'cash flow': 'is in charge of budget and cash flow', 'day off': 'We rarely have a day off at the weekend or Christmas Day.', 'decent': 'I still reckon they get a decent salary.',
         'ridiculous': "They do earn ridiculous amounts of money, don't they?", 'convenient': "It's very convenient for the office.", 'amazing': "The weather's amazing at the moment, isn't it?",
         'actually': 'I thought they earned more than that, actually.', 'dutiful': 'A dutiful life', 'monarch': "The future monarch that we don't see is a man of great humour.",
         'throne': 'He has to be careful what he says, because he is heir to the throne.', 'heir': "He's heir to the British throne.", 'organic': 'There are lavish dinners with organic food from Highgrove.',
         'annual': 'He makes his annual trip to Klosters in Switzerland.', 'ambassador': 'He travels abroad as an ambassador to the United Kingdom.', 'occupy': 'What do you think occupies most of his time?',
         'memo': 'They are praised in a royal memo.', 'understanding': 'He works hard to promote greater understanding between different religions.',
         'trade': 'He travels abroad, representing trade and industry.', 'training': 'They have a lot of responsibility and a lot of training.', 'managing director': "He's the Managing Director. He's the man in charge.",
         'human resources': "She's the Human Resources Manager.", 'land': 'We were a bit late landing, but it didn\'t matter.', 'charming': "He's charming. He always has a nice word to say to everyone.",
         'enormous': 'He has an enormous private staff.', 'huge': 'Senior Directors are in charge of huge companies.', 'conservative': 'Charles is well-intentioned, hard-working, conservative and old-fashioned.',
         'well-intentioned': 'Charles is well-intentioned, hard-working, conservative and old-fashioned.', 'hard-working': 'The life of a hard-working future King.'}


def ex_for(w):
    if w in extra: return extra[w]
    key = stems.get(w, w)
    for c in corpus:
        if re.search(r'\b' + re.escape(key), c, re.I) and len(c) < 300:
            return c
    return ''


words = []
for w, pos, zh in WL:
    e = ex_for(w)
    words.append({'w': w, 'pos': pos + '.' if pos else '', 'zh': zh, 'ex': e or w, 'exzh': ''})
MINE = {'minced meat': 'You need minced meat, onions and herbs to make the sauce.', 'zoom': 'Use the zoom to take a close-up photo of the bird.'}
for w in words:
    if w['w'] in MINE: w['ex'] = MINE[w['w']]; w['note'] = '例句是補充的'
missing = [w['w'] for w in words if w['ex'] == w['w']]

U = {'id': 'U02', 'store': 'eng:headway:U02', 'label': 'Unit 2', 'week': 2, 'prefix': 'Headway', 'tag': 'New Headway Intermediate．Unit 2',
     'file': 'U02 Headway Unit 2.html', 'title': 'The working week',
     'course': 'New Headway Intermediate 4th edition（Liz and John Soars, Oxford）',
     'pages': "Student's Book pp. 14–21 ＋ Writing p104 ＋ Tapescripts pp. 119–121 ＋ Grammar Reference pp. 134–135 ＋ p147 ＋ Word list p152",
     'sections': [starter, fav, prac, sc, lis, rd, voc, ee, wr, gr],
     'vocabTitle': '⑪ Word list　Unit 2（課本單字表）', 'vocab': [{'group': 'Unit 2 Word list（%d 個）' % len(words), 'words': words}], 'quizzes': []}
json.dump(U, open('/home/claude/hw/u2/U02.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', len(words), 'missing ex:', missing, 'audio:', sorted(HAVE))
