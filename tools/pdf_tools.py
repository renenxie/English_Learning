"""PDF helpers for the 戴爾英文 (Len Wang, New TOEIC Advanced Course) handouts.

  python3 pdf_tools.py weeks  PDF            -> page where each "Week N (D)" starts + vocab topics
  python3 pdf_tools.py bold   PDF p1 [p2...] -> option lines per page, bold ones marked  (bold = answer)
  python3 pdf_tools.py render PDF p OUTPNG [dpi]
  python3 pdf_tools.py crop   PNG x0 y0 x1 y1 OUTJPG   (fractions of width/height, saved grayscale)

The handouts give answer keys only for 高分字彙練習 and 閱讀小考 (on the week's last page).
For Part 1 (加強練習 / 實戰演練) the correct options are printed in BOLD — read them with `bold`;
never judge photos yourself when a bold key exists.
"""
import re, subprocess, sys


def weeks(pdf):
    import pymupdf
    d = pymupdf.open(pdf)
    for i, p in enumerate(d):
        t = p.get_text()
        for m in re.finditer(r'Week\s*(\d+)\s*\(D\)\s*/\s*([^\n]+)', t):
            print(f'p{i+1}\tWeek {m.group(1)}\t{m.group(2).strip()}')
        for m in re.finditer(r'主題字彙\s*\((\d+)\)\s*([^\n]+)', t):
            print(f'p{i+1}\t  vocab ({m.group(1)}) {m.group(2).strip()}')
        for m in re.finditer(r'Week\s*(\d+)\s*閱讀小考解答', t):
            print(f'p{i+1}\t  answer key (Week {m.group(1)})')


def bold(pdf, pages):
    import pymupdf
    d = pymupdf.open(pdf)
    for pn in pages:
        print(f'=== page {pn}')
        for b in d[pn - 1].get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    t = s['text'].strip()
                    if t:
                        isb = 'Bold' in s['font'] or (s['flags'] & 16)
                        print(('**' if isb else '  ') + ' ' + t)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'weeks':
        weeks(sys.argv[2])
    elif cmd == 'bold':
        bold(sys.argv[2], [int(x) for x in sys.argv[3:]])
    elif cmd == 'render':
        pdf, p, out = sys.argv[2], int(sys.argv[3]), sys.argv[4]
        dpi = sys.argv[5] if len(sys.argv) > 5 else '150'
        base = out[:-4] if out.endswith('.png') else out
        subprocess.run(['pdftoppm', '-f', str(p), '-l', str(p), '-r', dpi, '-png', '-singlefile', pdf, base], check=True)
    elif cmd == 'crop':
        from PIL import Image
        png, x0, y0, x1, y1, out = sys.argv[2], *map(float, sys.argv[3:7]), sys.argv[7]
        a = Image.open(png); w, h = a.size
        a.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1))).convert('L').save(out, quality=82)
