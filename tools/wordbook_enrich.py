"""Merge Claude-written word book entries into data/wordbook/rich.json and make Kokoro TTS audio.

usage: python3 tools/wordbook_enrich.py NEW_ENTRIES.json
  NEW_ENTRIES.json: {"<word key, lowercase>": {"ph": "/.../", "pos": "v.", "zh": "...",
                      "syn": [{"w": "fire", "zh": "解僱"}], "ant": [{"w": "hire", "zh": "雇用"}],
                      "usage": "<html>", "ex": [{"en": "...", "zh": "..."}]}}
  Audio goes to 單字本/audio/ (word + each example); file names are stored in each entry's "a".
The word list itself lives in the user's Google Drive file english_learning_wordbook.json
(written by assets/el.js); read it with the Drive connector to see which words still need entries.
"""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from tts_lib import synth, norm

root = os.path.dirname(here)
rich_p = os.path.join(root, 'data', 'wordbook', 'rich.json')
rich = json.load(open(rich_p, encoding='utf8')) if os.path.exists(rich_p) else {}
new = json.load(open(sys.argv[1], encoding='utf8'))
texts = []
for k, e in new.items():
    texts += [k] + [x['en'] for x in e.get('ex', [])]
man = synth(texts, os.path.join(root, '單字本', 'audio'))
for k, e in new.items():
    e['a'] = {'w': man.get(norm(k)) or man.get(k), 'ex': [man.get(norm(x['en'])) or man.get(x['en']) for x in e.get('ex', [])]}
    rich[k] = e
json.dump(rich, open(rich_p, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('rich entries:', len(rich), 'added/updated:', len(new))
