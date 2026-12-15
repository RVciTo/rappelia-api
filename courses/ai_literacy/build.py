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
Each chapter lists its cards in two tiers: `core` (6 to 8 plain cards on the video's idea,
its key example and what to do) and `deeper` (cards drawn from the notes). Notes link
cards by key: `c0`, `c1`... for core, `d0`, `d1`... for deeper. Core cards come first
in the deck, and every card carries `"tier": "core"` or `"tier": "deeper"`.
The script also enforces the editorial limits of README section 3.3 and the card and
note hygiene of the 2026-12-15 panel read (reads/2026-12-15-deck-words/READ.md).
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
YESNO = {'Is', 'Are', 'Does', 'Do', 'Did', 'Can', 'Could', 'Was', 'Were', 'Will', 'Would',
         'Should', 'Has', 'Have', 'Had'}
# Words the panel read (reads/2026-12-15-deck-words/READ.md) keeps out of the learner's text:
# references to the video or to other chapters, and jargon replaced by plain words.
BANNED = re.compile(r"\bthe video\b|\bvideo's\b|\bon screen\b|\bchapter\b|sycophan|"
                    r"\bwhy (?:this|it) matters\b|\brecall how\b", re.I)
STOP = set("""about after again also answer asked based because been before being both cards could does doesn't
every first from have here into just like made make many more most much never only other over same says some such
than that their them then there these they this those through very what when where which while will with would
your you're word without against come gets""".split())
def words(s):
    return {w for w in re.findall(r"[a-z][a-z'0-9.%-]*[a-z0-9%]", s.lower())}

def check_text(where, s):
    if LONG_DASH in s: problems.append(f'{where}: long dash')
    if re.search(r'https?://', s): problems.append(f'{where}: URL in text')
    if s != s.strip() or '  ' in s: problems.append(f'{where}: stray whitespace')
    m = BANNED.search(s)
    if m: problems.append(f'{where}: banned wording "{m.group(0)}"')

def check_card(w, front, back, hint):
    for s in (front, back, hint): check_text(w, s)
    if not (front.rstrip('"').endswith('?') or front.split()[0] in ('Name', 'Complete', 'Finish', 'Explain')):
        problems.append(f'{w}: front not a question: {front[:50]}')
    if front.split()[0] in YESNO:
        problems.append(f'{w}: yes/no question: {front[:50]}')
    if len(back.split()) > 25: problems.append(f'{w}: back {len(back.split())} words')
    if len(re.findall(r'[.!?](?:\s|$)', back)) > 2: problems.append(f'{w}: back has more than two sentences')
    if re.search(r',[^,.;]+,[^.;]* (?:and|or) ', re.sub(r'(\d),(\d)', r'\1\2', back)) or ';' in back:
        problems.append(f'{w}: back reads like a list: {back[:60]}')
    if re.match(r'(?:yes|no)\b', back, re.I): problems.append(f'{w}: yes/no back')
    if 'interpretability' in back.lower(): problems.append(f'{w}: jargon as the answer')
    if len(hint) > 60: problems.append(f'{w}: hint {len(hint)} chars')
    leak = {x for x in words(hint) & words(back) - words(front) if len(x) >= 4 and x not in STOP}
    leak |= set(re.findall(r'\d', hint)) & set(re.findall(r'\d', back))
    if leak: problems.append(f'{w}: hint gives away {sorted(leak)}')

for ch in chapters_src:
    meta = ch['meta']
    deck['chapters'].append(meta)
    cid = meta['id']
    check_text(f'{cid} summary', meta['summary'])
    base = len(deck['cards'])
    tiers = [('core', 'c', ch['core']), ('deeper', 'd', ch['deeper'])]
    keys = {}
    for tier, prefix, cards in tiers:
        for i, (front, back, hint, link) in enumerate(cards):
            w = f'{cid} {prefix}{i}'
            check_card(w, front, back, hint)
            keys[f'{prefix}{i}'] = len(deck['cards']) - base
            deck['cards'].append({"front": front, "back": back, "hint": hint, "referenceLink": link,
                                  "chapterId": cid, "tier": tier})
    n = len(keys)
    if not 6 <= len(ch['core']) <= 8: problems.append(f'{cid}: {len(ch["core"])} core cards (want 6 to 8)')
    if not ch['deeper']: problems.append(f'{cid}: no go-deeper cards')
    if not 10 <= n <= 20: problems.append(f'{cid}: {n} cards')
    if not 2 <= len(ch['notes']) <= 4: problems.append(f'{cid}: {len(ch["notes"])} notes')
    fronts = [c[0] for _, _, cs in tiers for c in cs]
    if len(set(fronts)) != len(fronts): problems.append(f'{cid}: duplicate card front')
    linked = set()
    for j, nt in enumerate(ch['notes']):
        wc = len(nt['text'].split())
        if not 150 <= wc <= 400: problems.append(f'{cid} note {j}: {wc} words')
        paras = nt['text'].split('\n\n')
        if len(paras) > 4: problems.append(f'{cid} note {j}: {len(paras)} paragraphs (max 4)')
        if len(paras[0].split()) > 70: problems.append(f'{cid} note {j}: first paragraph {len(paras[0].split())} words')
        check_text(f'{cid} note {j}', nt['text']); check_text(f'{cid} note {j} name', nt['name'])
        bad = [k for k in nt['cards'] if k not in keys]
        if bad: problems.append(f'{cid} note {j}: unknown card keys {bad}')
        if not 3 <= len(nt['cards']) <= 12: problems.append(f'{cid} note {j}: links {len(nt["cards"])} cards')
        linked |= set(nt['cards'])
        deck['sampleIdeas'].append({
            "name": nt['name'], "textDescription": nt['text'], "videoURL": None,
            "externalLinkURL": nt['link'],
            "linkedCardIndices": sorted(base + keys[k] for k in nt['cards'] if k in keys), "chapterId": cid})
    unlinked = [f'd{i}' for i in range(len(ch['deeper'])) if f'd{i}' not in linked]
    if unlinked: problems.append(f'{cid}: go-deeper cards not tied to a note: {unlinked}')
    alltext = ' '.join([meta['summary']] + [nt['text'] for nt in ch['notes']]
                       + [x for _, _, cs in tiers for c in cs for x in c[:3]])
    nc = len(re.findall(r'\bcheck it\b', alltext, re.I))
    if nc > 1: problems.append(f'{cid}: "check it" {nc} times (max 1)')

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
    print(f"{ch['meta']['order']}. {ch['meta']['title']}: {len(ch['core'])} core + {len(ch['deeper'])} deeper cards, "
          f"{len(ch['notes'])} notes, note words {[len(n['text'].split()) for n in ch['notes']]}")
print(f"total {len(deck['cards'])} cards, {len(deck['sampleIdeas'])} notes")
