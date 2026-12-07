"""Build one TOEIC week page from its JSON data.

usage: python3 build_week.py WEEK.json OUT_DIR
  OUT_DIR gets  "<id> 多益第<n>週.html"  plus  audio/ (Kokoro TTS mp3s + manifest.json).
  img/ and orig/ (photo crops, teacher's original audio) must already be in OUT_DIR.
Then copy OUT_DIR to <repo>/多益/<id>/.
"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from tts_lib import synth

src, outdir = sys.argv[1:3]
tpl = os.path.join(here, 'week_template.html')
D = json.load(open(src, encoding='utf8'))
P = D.get('part1', {})

texts = [k['en'] for k in P.get('key', [])]
if P.get('example'):
    texts += P['example']['opts']
for d in P.get('drill', []):
    texts += [i['en'] for i in d['items']]
for q in P.get('practice', []):
    texts += q['opts']
texts += [p['ex'] for p in P.get('patterns', [])]
for w in D.get('phrases', []) + [w for g in D.get('vocab', []) for w in g['words']]:
    texts += [w['w'], w['ex']] + ([w['ex2']] if w.get('ex2') else [])
for z in D.get('quizzes', []):
    for q in z['qs']:
        texts += [v['ex'] for v in q.get('on', []) + q.get('vn', []) if v.get('ex')]
texts += [c + '.' for c in 'ABCDEFGH']
for sec in D.get('sections', []):
    for b in sec.get('blocks', []):
        t = b.get('type')
        if t == 'list':
            if not b.get('noTts'):
                texts += [i['en'] for i in b['items']]
        elif t == 'qa':
            for i in b['items']:
                texts += [i['q']] + [(a['en'] if isinstance(a, dict) else a) for a in i.get('as', [])]
        elif t == 'cards':
            for w in b['items']:
                texts += [w['w'], w['ex']] + ([w['ex2']] if w.get('ex2') else [])
        elif t in ('mc', 'set', 'passage'):
            qs = b.get('qs') or [q for st in b.get('sets', []) for q in st['qs']]
            for q in qs:
                if b.get('listen') or t == 'mc':
                    texts += q['o']
                if q.get('stemEn'):
                    texts.append(q['stemEn'])
                texts += [v['ex'] for v in q.get('on', []) + q.get('vn', []) if v.get('ex')]
        elif t == 'gap':
            for i in b['items']:
                if not b.get('noFull'):
                    texts.append(i.get('say') or re.sub(r'\[([^\]|]+)[^\]]*\]', r'\1', i['t']))
        elif t == 'match':
            if b.get('spkLeft', True):
                texts += b['left']
            if b.get('spkRight'):
                texts += b['right']
        elif t == 'tf':
            for d in b['sets']:
                texts += ([d['q']] if d.get('q') else []) + [i['en'] for i in d['items']]

man = synth(texts, os.path.join(outdir, 'audio'))
html = open(tpl, encoding='utf8').read()
html = (html.replace('__DATA__', json.dumps(D, ensure_ascii=False))
            .replace('__TTS__', json.dumps(man, ensure_ascii=False))
            .replace('__ID__', D['id']).replace('__TITLE__', D['title'])
            .replace('__PREFIX__', D.get('prefix', '多益'))
            .replace('__TAG__', D.get('tag', f'多益．第 {D.get("week")} 週')))
name = D.get('file') or f'{D["id"]} 多益第{D["week"]}週.html'
open(os.path.join(outdir, name), 'w', encoding='utf8').write(html)
print(name, len(man), 'audio clips')
