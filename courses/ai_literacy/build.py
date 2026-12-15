#!/usr/bin/env python3
"""Build the ai_literacy_course deck and write it into rappelia/sample_decks.json.

Usage: python3 courses/ai_literacy/build.py   (then python3 scripts/validate.py)

The chapter files in chapters/chNN_<id>.py are the source; the deck in
sample_decks.json is generated from them, so edit a chapter file, never the JSON.
Notes link cards by their index inside the chapter; this script turns them into
deck-wide indices. Chapters build in file order and append to the end of the
arrays: add a new chapter as the next chNN file, never insert one in the middle
(that would shift the card indices of every chapter after it for users who
already imported the deck). Display order is the chapter's `order` field.
The script also enforces the editorial limits of README section 3.3.
"""
import json, re, sys, importlib.util
from pathlib import Path

HERE = Path(__file__).parent
REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent
DECKS = REPO / 'rappelia' / 'sample_decks.json'
LONG_DASH = chr(0x2014)

chapters_src = []
for f in sorted((HERE / 'chapters').glob('ch[0-9][0-9]_*.py')):
    spec = importlib.util.spec_from_file_location(f.stem, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    chapters_src.append(m.CHAPTER)

deck = {
    "stableId": "ai_literacy_course",
    "name": "AI Literacy",
    "description": "Learn how AI really works, one short video at a time: prediction, hallucinations, tokens, tricks, bias and what's inside.",
    "color": "indigo",
    "category": "Technology",
    "language": "en",
    "difficulty": "Beginner",
    "tags": ["ai", "ai literacy", "chatbots", "critical thinking", "video course"],
    "chapters": [],
    "cards": [],
    "sampleIdeas": [],
}

problems = []
def check_text(where, s):
    if LONG_DASH in s: problems.append(f'{where}: long dash')
    if re.search(r'https?://', s): problems.append(f'{where}: URL in text')
    if s != s.strip() or '  ' in s: problems.append(f'{where}: stray whitespace')

for ch in chapters_src:
    meta = ch['meta']
    deck['chapters'].append(meta)
    cid = meta['id']
    base = len(deck['cards'])
    for i, c in enumerate(ch['cards']):
        front, back, hint, link = c
        w = f'{cid} card {i}'
        for s in (front, back, hint): check_text(w, s)
        if not (front.rstrip('"').endswith('?') or front.split()[0] in ('Name', 'Complete', 'Finish', 'Explain')):
            problems.append(f'{w}: front not a question: {front[:50]}')
        if len(back.split()) > 30: problems.append(f'{w}: back {len(back.split())} words')
        if len(hint) > 60: problems.append(f'{w}: hint {len(hint)} chars')
        deck['cards'].append({"front": front, "back": back, "hint": hint,
                              "referenceLink": link, "chapterId": cid})
    n = len(ch['cards'])
    if not 10 <= n <= 20: problems.append(f'{cid}: {n} cards')
    if not 2 <= len(ch['notes']) <= 4: problems.append(f'{cid}: {len(ch["notes"])} notes')
    for j, nt in enumerate(ch['notes']):
        wc = len(nt['text'].split())
        if not 150 <= wc <= 400: problems.append(f'{cid} note {j}: {wc} words')
        check_text(f'{cid} note {j}', nt['text']); check_text(f'{cid} note {j} name', nt['name'])
        if any(k >= n for k in nt['cards']): problems.append(f'{cid} note {j}: bad card index')
        if not 4 <= len(nt['cards']) <= 12: problems.append(f'{cid} note {j}: links {len(nt["cards"])} cards')
        deck['sampleIdeas'].append({
            "name": nt['name'], "textDescription": nt['text'], "videoURL": None,
            "externalLinkURL": nt['link'],
            "linkedCardIndices": [base + k for k in nt['cards']], "chapterId": cid})

links = [s['externalLinkURL'] for s in deck['sampleIdeas']]
for u in set(links):
    if links.count(u) > 1: problems.append(f'duplicate externalLinkURL {u}')

if problems:
    print('\n'.join(problems)); sys.exit(1)

decks = json.load(open(DECKS, encoding='utf-8'))
idx = [i for i, d in enumerate(decks) if d.get('stableId') == deck['stableId']]
if idx: decks[idx[0]] = deck
else: decks.append(deck)
with open(DECKS, 'w', encoding='utf-8') as f:
    f.write(json.dumps(decks, ensure_ascii=False, indent=2))
for ch in chapters_src:
    print(f"{ch['meta']['order']}. {ch['meta']['title']}: {len(ch['cards'])} cards, {len(ch['notes'])} notes, "
          f"note words {[len(n['text'].split()) for n in ch['notes']]}")
print(f"total {len(deck['cards'])} cards, {len(deck['sampleIdeas'])} notes")
