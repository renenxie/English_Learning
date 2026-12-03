"""Extract the data arrays from Eric's earlier hand-made notes (英語學習/戴爾英文多益/weekN notes.html, W1–W7).

usage: python3 old_notes.py "week2 notes.html" > old_w2.json

The old pages keep their content in `const xxxData = [...]` arrays inside <script>
(phraseData, themeVocab1/2…, vocabPracticeData, part5Data, part6Data …; names vary by week).
This runs the data part through node and prints every top-level const as JSON.
"""
import json, re, subprocess, sys

s = open(sys.argv[1], encoding='utf8').read()
js = '\n'.join(re.findall(r'<script[^>]*>(.*?)</script>', s, re.S))
names = re.findall(r'^const\s+(\w+)\s*=\s*[\[{]', js, re.M)  # top-level only
start = min(js.find('const ' + n) for n in names)
# keep only the const data declarations (drop render / DOM code after the last one)
body = js[start:]
cut = re.search(r'\n(?:window\.addEventListener|document\.addEventListener|function\s+render|//\s*──\s*RENDER)', body)
if cut:
    body = body[:cut.start()]
prog = body + '\nconsole.log(JSON.stringify({' + ','.join(n for n in names if 'const ' + n in body) + '}));'
out = subprocess.run(['node', '-e', prog], capture_output=True, text=True)
if out.returncode:
    sys.exit(out.stderr[-2000:])
d = json.loads(out.stdout)
sys.stderr.write('arrays: ' + ', '.join(f'{k}({len(v) if isinstance(v, list) else "obj"})' for k, v in d.items()) + '\n')
print(json.dumps(d, ensure_ascii=False, indent=1))
