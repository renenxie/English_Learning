import json, re, subprocess, csv, io
from PIL import Image


def word(t):
    ex = t['example']; ex2 = t.get('extraExample') or {}
    w = re.sub(r'\s*\((n|v|adj|adv|phr|v\. phr|n\. phr)\.?\)\s*$', '', t['en']).strip()
    return {'w': w, 'pos': t.get('pos', ''), 'zh': t['zh'], 'syn2': t.get('synonyms'), 'note': t.get('note', ''),
            'ex': ex['en'], 'exzh': ex['zh'], 'ex2': ex2.get('en'), 'ex2zh': ex2.get('zh')}


def quiz(arr):
    out = []
    for q in arr:
        d = {'q': q['stem'], 'o': q['options'], 'a': 'ABCD'.index(q['answer']), 'e': re.sub(r'^正解\s*', '', q['explanation'])}
        if q.get('optionNotes'): d['on'] = q['optionNotes']
        if q.get('vocabNotes'): d['vn'] = q['vocabNotes']
        out.append(d)
    return out


def mcq(arr):
    """old quiz items -> generic mc block questions (stem key)"""
    return [{'stem': q['q'], 'o': q['o'], 'a': q['a'], 'e': q['e'], **({'on': q['on']} if 'on' in q else {}), **({'vn': q['vn']} if 'vn' in q else {})} for q in quiz(arr)]


def passage_crop(png, out, gray=True):
    """crop a Part 6 page from below the header to just above the first '(A)' option"""
    tsv = subprocess.run(['tesseract', png, '-', '--psm', '6', 'tsv'], capture_output=True, text=True).stdout
    a = Image.open(png); w, h = a.size
    ys = [int(r['top']) for r in csv.DictReader(io.StringIO(tsv), delimiter='\t', quoting=csv.QUOTE_NONE)
          if r.get('text', '').strip() in ('(A)', '(A', 'A)') and int(r['top']) > h * 0.2]
    y1 = (min(ys) - 25) if ys else int(h * .35)
    im = a.crop((int(w * .06), int(h * .075), int(w * .93), y1))
    (im.convert('L') if gray else im.convert('RGB')).save(out, quality=80)
    return y1 / h


def crop(png, box, out, gray=True):
    a = Image.open(png); w, h = a.size
    im = a.crop((int(w * box[0]), int(h * box[1]), int(w * box[2]), int(h * box[3])))
    (im.convert('L') if gray else im.convert('RGB')).save(out, quality=80)


CJK = re.compile(r'[㐀-鿿＀-￯]')


def clean_lines(txt):
    out = []
    for l in txt.split('\n'):
        s = l.strip()
        if '新多益實' in s or re.fullmatch(r'\d+', s): continue
        out.append(l.rstrip())
    return out


def parse_qs(txt, stop=None):
    """numbered listening questions (with (A)-(D) options) in order; groups split where numbering restarts at 1"""
    lines = clean_lines(txt)
    if stop:
        lines = lines[:next((i for i, l in enumerate(lines) if stop in l), len(lines))]
    qs, cur = [], None
    for l in lines:
        s = l.strip()
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m and not CJK.search(m.group(2)) and not s.startswith('(') :
            cur = {'n': int(m.group(1)), 'stem': m.group(2), 'o': []}; qs.append(cur); continue
        if cur is None: continue
        if re.match(r'^\([A-D]\)', s):
            cur['o'].append(re.sub(r'^\([A-D]\)\s*', '', s)); continue
        if s and not CJK.search(s) and len(cur['o']) == 0 and not s.startswith('Question'):
            cur['stem'] += ' ' + s
        elif s and not CJK.search(s) and 0 < len(cur['o']) < 4 and not s.startswith('Question') and not re.match(r'^[A-Z]\d?:', s):
            cur['o'][-1] += ' ' + s
        else:
            if len(cur['o']) == 4: cur = None
    qs = [q for q in qs if len(q['o']) == 4]
    groups = []
    for q in qs:
        if q['n'] == 1 or not groups: groups.append([])
        groups[-1].append(q)
    return groups


MARK = re.compile(r'\s*(\(\s*[A-D]{1,3}\s*\)|[A-D]{3}(\s*/\s*[A-D]{3})+)\s*$')


def parse_scripts(txt):
    lines = clean_lines(txt)
    res, cur = [], None
    for l in lines:
        s = l.strip()
        if re.match(r'^Questions? .*refers? to', s):
            cur = {'head': MARK.sub('', s).replace('()', '').strip(), 'lines': []}; res.append(cur); continue
        if cur is None: continue
        if not s: continue
        if CJK.search(s) or s.startswith('l ') or s.startswith('出題'):
            cur = None; continue
        s = MARK.sub('', s)
        if not s: continue
        if re.match(r'^[A-Z]\d?:', s) or not cur['lines']:
            cur['lines'].append(s)
        else:
            cur['lines'][-1] += ' ' + s
    for r in res:
        r['lines'] = [re.sub(r'\s+', ' ', x).replace('—', '-') for x in r['lines']]
    return res



def split_mono(lines):
    """a monologue script (no speaker tags) -> one sentence per line"""
    if any(re.match(r'^[A-Z]\d?:', l) for l in lines): return lines
    out = []
    for l in lines:
        out += [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z"“])', l) if s]
    return out


def mkset(title, f, qs, keys, exps, script, nums=None, origQ=None, img=None, note=None):
    out = []
    for i, q in enumerate(qs):
        d = {'stem': q['stem'], 'o': q['o'], 'a': 'ABCD'.index(keys[i]), 'e': exps[i]}
        out.append(d)
    st = {'title': title, 'orig': {'f': f, 's': 0, 'e': 999}, 'qs': out, 'script': split_mono(script['lines'])}
    if nums: st['nums'] = nums
    if origQ: st['origQ'] = {'f': origQ, 's': 0, 'e': 999}
    if img: st['img'] = img
    if note: st['scriptNote'] = note
    return st


def X(n, stem, *o):
    return {'n': n, 'stem': stem, 'o': list(o)}
