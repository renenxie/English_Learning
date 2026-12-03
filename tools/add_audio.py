"""Give a speaking report natural TTS: render every speakable phrase with Kokoro and embed the map.

usage: python3 add_audio.py REPORT.html AUDIO_DIR
  - speakable text = elements with class .en, .v .w, .v .ex, and each line of .frame
    (the same selectors the report's script puts 🔊 buttons on)
  - mp3s go to AUDIO_DIR (named by text hash, shared across reports, so put all reports'
    audio in 口說/分析報告/audio/)
  - rewrites `var TTS_MAP={...};` inside REPORT.html with the text -> file map
"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from bs4 import BeautifulSoup
from tts_lib import synth, norm

report, audio_dir = sys.argv[1:3]
html = open(report, encoding='utf8').read()
soup = BeautifulSoup(html, 'html.parser')
texts = [el.get_text() for el in soup.select('.en, .v .w, .v .ex')]
for f in soup.select('.frame'):
    parts = re.split(r'<br\s*/?>', f.decode_contents())
    for p in parts:
        t = BeautifulSoup(p, 'html.parser').get_text()
        texts.append(re.sub(r'^\s*\d+\.\s*', '', t))
texts = [norm(t) for t in texts if norm(t)]
man = synth(texts, audio_dir)
used = {t: man[t] for t in dict.fromkeys(texts) if t in man}
new, n = re.subn(r'var TTS_MAP=\{.*?\};', lambda m: 'var TTS_MAP=' + json.dumps(used, ensure_ascii=False) + ';', html, flags=re.S)
if not n:
    sys.exit('var TTS_MAP={}; not found in report — copy the <script> block from assets/example_report.html')
open(report, 'w', encoding='utf8').write(new)
print(f'{len(used)} phrases embedded; audio in {audio_dir}')
