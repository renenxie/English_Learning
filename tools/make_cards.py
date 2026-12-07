"""Review cards for one TOEIC week.

  python3 tools/make_cards.py data/weeks/Wnn.json 多益/Wnn  > data/cards/toeic-Wnn.json

One card per theme-vocab word; audio file names come from <week dir>/audio/manifest.json.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from tts_lib import norm

W = json.load(open(sys.argv[1]))
wdir = sys.argv[2].rstrip('/')
man = json.load(open(os.path.join(wdir, 'audio', 'manifest.json')))


def au(t):
    f = man.get(norm(t)) or man.get(t) if t else None
    return '%s/audio/%s' % (wdir, f) if f else None


cards = []
for g in W.get('vocab', []):
    for w in g['words']:
        back = ('%s %s' % (w.get('pos', ''), w['zh'])).strip()
        if w.get('syn2'): back += '｜' + w['syn2']
        kind = {'Headway': 'headway', 'Podcast': 'podcast'}.get(W.get('prefix'), 'toeic')
        c = {'id': '%s:%s:%s' % (kind, W['id'], w['w']), 'type': 'word', 'src': W.get('prefix', '多益') + ' ' + W['id'], 'front': w['w'], 'back': back,
             'ex': w.get('ex', ''), 'exzh': w.get('exzh', '')}
        if au(w['w']): c['audio'] = au(w['w'])
        if au(w.get('ex')): c['exAudio'] = au(w['ex'])
        cards.append(c)
print(json.dumps(cards, ensure_ascii=False, indent=0))
