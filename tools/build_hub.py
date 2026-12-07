"""Rebuild the hub page (index.html) of the English_Learning site from its data files.

usage: python3 build_hub.py <repo_dir>

Reads
  data/speaking.json      list of speaking lessons
  data/toeic.json         list of 24 TOEIC weeks
  data/cards/*.json       review cards (one file per lesson / week)
and writes <repo_dir>/index.html from hub_template.html (same folder as this script).
"""
import glob, json, os, sys

repo = sys.argv[1] if len(sys.argv) > 1 else '.'
here = os.path.dirname(os.path.abspath(__file__))
load = lambda p: json.load(open(p, encoding='utf8'))

hub = {
    'speaking': load(os.path.join(repo, 'data/speaking.json')),
    'toeic': load(os.path.join(repo, 'data/toeic.json')),
    'headway': load(os.path.join(repo, 'data/headway.json')) if os.path.exists(os.path.join(repo, 'data/headway.json')) else [],
    'podcast': load(os.path.join(repo, 'data/podcast.json')) if os.path.exists(os.path.join(repo, 'data/podcast.json')) else [],
    'cards': [],
}
for f in sorted(glob.glob(os.path.join(repo, 'data/cards/*.json'))):
    hub['cards'] += load(f)

ids = [c['id'] for c in hub['cards']]
dup = {i for i in ids if ids.count(i) > 1}
if dup:
    sys.exit('duplicate card ids: %s' % sorted(dup)[:5])
missing = [c['front'] for c in hub['cards'] if c.get('audio') and not os.path.exists(os.path.join(repo, c['audio']))]
if missing:
    print('WARNING: card audio file not found for:', missing[:10])

tpl = open(os.path.join(here, 'hub_template.html'), encoding='utf8').read()
open(os.path.join(repo, 'index.html'), 'w', encoding='utf8').write(tpl.replace('__HUB__', json.dumps(hub, ensure_ascii=False)))
print('index.html: %d lessons, %d weeks ready, %d cards' % (
    len(hub['speaking']), sum(1 for w in hub['toeic'] if w.get('page')), len(hub['cards'])))
