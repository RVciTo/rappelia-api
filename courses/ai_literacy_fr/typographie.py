"""French typography for the chapter files: no-break spaces set in code, so the sources stay readable.

Chapter files are written with ordinary spaces and end in `CHAPTER = fr({...})`. `python3 .../build.py` puts this
folder on sys.path, so `from typographie import fr` works from chapters/.
Kept as ordinary spaces on purpose: the one in "Sources : " (build.py tests for it) and any space after a URL
(so the link never swallows it).
"""
import re

NBSP = '\u00a0'    # before : and %, inside « », in numbers
NNBSP = '\u202f'   # before ? ! ;


def _before(m):
    word, sign = m.group(1), m.group(2)
    if word.startswith('https://'):
        return m.group(0)
    return word + (NNBSP if sign in '?!;' else NBSP) + sign


def typo(s):
    s = re.sub(r'« ', '«' + NBSP, s)
    # Twice: in "vrai » ?" the second sign follows a word the first pass has already consumed.
    for _ in range(2):
        s = re.sub(r'(\S+) ([?!;:»%])', _before, s)
    s = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', NBSP, s)
    return re.sub(r'(^|\n\n)Sources' + NBSP + ': ', r'\1Sources : ', s)


def fr(x):
    if isinstance(x, str):
        return typo(x)
    if isinstance(x, dict):
        return {k: fr(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(fr(v) for v in x)
    return x
