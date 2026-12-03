"""Transcribe short English listening clips (the course's original mp3s) to map them to questions.

usage: python3 transcribe.py FILE.mp3 [FILE2.mp3 ...]  [--letters]
  prints timestamped segments; with --letters also prints where each spoken "A." "B." ... starts
  (use those as per-statement clip starts: s = start - 0.3, e = next start - 0.1).

Needs: pip install --break-system-packages faster-whisper   (model small.en downloads from Hugging Face)
Audio is decoded with ffmpeg because faster-whisper's PyAV path can break on newer `av` versions.
"""
import subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

files = [f for f in sys.argv[1:] if not f.startswith('--')]
letters = '--letters' in sys.argv
m = WhisperModel('small.en', device='cpu', compute_type='int8')
for f in files:
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    segs, _ = m.transcribe(a, beam_size=1, word_timestamps=letters)
    segs = list(segs)
    print('==', f, f'({len(a)/16000:.1f}s)')
    for s in segs:
        print(f'  {s.start:6.1f}-{s.end:6.1f} {s.text.strip()}')
    if letters:
        st = []
        for w in (w for s in segs for w in s.words):
            t = w.word.strip().rstrip('.').upper()
            if len(st) < 8 and t == 'ABCDEFGH'[len(st)]:
                st.append(round(float(w.start), 2))
        print('  letter starts:', st)
