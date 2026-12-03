"""Collect the inputs for one speaking lesson.

usage: python3 lesson_info.py LESSON_DIR VIDEO_ID
  LESSON_DIR = staged copy of 英語學習/口說  (videos, *.pptx, 逐字稿/*.srt)
  prints: every pptx with its title + question slides (to match the lesson by topic),
          the srt as compact lines "start-end | text" with words/sec (low = stuck),
          and video duration.
The pptx file names (69939_<uuid>.pptx) do NOT match the video names; match by topic.
"""
import glob, os, re, subprocess, sys
from pptx import Presentation

d, vid = sys.argv[1:3]
print('## slides')
for f in sorted(glob.glob(os.path.join(d, '*.pptx'))):
    p = Presentation(f)
    texts = []
    for i, s in enumerate(p.slides, 1):
        t = [sh.text_frame.text.replace('\n', ' | ').strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
        if t:
            texts.append(f'  {i}: ' + ' || '.join(t))
    print(os.path.basename(f)); print('\n'.join(texts))

srt = os.path.join(d, '逐字稿', vid + '.srt')
print('\n## transcript', srt)
blocks = open(srt, encoding='utf8').read().strip().split('\n\n')
def sec(t):
    h, m, s = t.replace(',', '.').split(':'); return int(h) * 3600 + int(m) * 60 + float(s)
for b in blocks:
    L = b.split('\n')
    if len(L) < 3: continue
    a, z = [x.strip() for x in L[1].split('-->')]
    txt = ' '.join(L[2:]); dur = sec(z) - sec(a); wps = len(txt.split()) / dur if dur else 0
    flag = '  <-- slow' if dur > 8 and wps < 1.2 else ''
    print(f'{a[3:8]}-{z[3:8]} {wps:4.1f}w/s | {txt}{flag}')

mp4 = os.path.join(d, vid + '.mp4')
if os.path.exists(mp4):
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout.strip()
    print('\nvideo duration (s):', dur)
