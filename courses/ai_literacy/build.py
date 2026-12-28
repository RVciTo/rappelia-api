#!/usr/bin/env python3
"""Build the ai_literacy_course deck and write it into rappelia/sample_decks.json.

Usage: python3 courses/ai_literacy/build.py   (then python3 scripts/validate.py)

The chapter files in chapters/chNN_<id>.py are the source; the deck in
sample_decks.json is generated from them, so edit a chapter file, never the JSON.
Notes link cards by their index inside the chapter; this script turns them into
deck-wide indices. Chapters build in file order and append to the end of the
arrays: add a new chapter as the next chNN file, never insert one in the middle
(that would shift the card indices of every chapter after it for users who
already imported the deck). For the same reason a go-deeper card written after
publication goes in the chapter's `added` list with its own fixed deck position.
Display order is the chapter's `order` field.
Each chapter lists its cards in two tiers: `core` (6 to 8 plain cards on the video's idea,
its key example and what to do) and `deeper` (cards drawn from the notes). Notes link
cards by key: `c0`, `c1`... for core, `d0`, `d1`... for deeper. Core cards come first
in the deck, and every card carries `"tier": "core"` or `"tier": "deeper"`.
The script also enforces the editorial limits of README section 3.3 and the card and
note hygiene of the 2026-12-15 panel read and its round 2 re-read (reads/2026-12-15-deck-words/READ.md):
core order and no quote-recall core card, hints with no shared word and no number of any kind,
one strawberry split, and a plain note body with a closing "Sources: " paragraph that holds the links.
"""
import itertools, json, re, sys, importlib.util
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
your you're word without against come gets think""".split())
def words(s):
    return {w for w in re.findall(r"[a-z][a-z'0-9.%-]*[a-z0-9%]", s.lower())}

# Round 3 (reads/2026-12-15-deck-words/READ.md, QA on PR 12): a hint nudges recall, it never holds the
# answer. It may share no content word with the back (compared by stem, so "billions" matches "billion"),
# and it holds no number in any form: no digit, no number word, no fraction, no quantifier
# ("About one in five" for 20.8%, "Nearly every one" for 89 of 91, "All or nothing" for "Every time").
NUMWORDS = set("""zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen
sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred hundreds thousand
thousands million millions billion billions trillion trillions dozen dozens half halves third thirds quarter quarters
fifth fifths tenth tenths twice double doubled triple tripled percent""".split())
QUANT = set("""all every each none nothing most nearly almost always never everyone everything nobody majority
minority handful few several""".split())
def stem(x):
    x = x.strip("'")
    for suf in ("'s", 'ing', 'ed', 'es', 's', 'ly'):
        if x.endswith(suf) and len(x) - len(suf) >= 4:
            x = x[:-len(suf)]; break
    return x[:6]
def hint_leaks(hint, back):
    out = []
    hw = re.findall(r"[a-z][a-z']*", hint.lower())
    if re.search(r'\d', hint): out.append(f'hint holds a digit: "{hint}"')
    q = sorted(set(hw) & (NUMWORDS | QUANT))
    if q: out.append(f'hint holds a number or quantity word {q}: "{hint}"')
    bs = {stem(x) for x in re.findall(r"[a-z][a-z']*", back.lower()) if len(x) >= 4 and x not in STOP}
    shared = sorted({x for x in hw if len(x) >= 4 and x not in STOP and stem(x) in bs})
    if shared: out.append(f'hint shares {shared} with the back: "{hint}"')
    return out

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
    problems.extend(f'{w}: {p}' for p in hint_leaks(hint, back))

# Round 3: a core card tests the idea, never who said it; no year in a core card.
QUOTE_RECALL = re.compile(r"\baccording to\b|\bwho said\b|\bin (?:his|her|their) (?:own )?words\b|\bquote\b|"
                          r"^what did (?:the |an? )?[A-Z][^?]*\b(?:say|write|warn|call|describe)\b", re.I)
YEAR = re.compile(r"\b(?:19|20)\d\d\b")
# One spelling of the strawberry split everywhere; the chunk is pictured, then named "token".
CANON_SPLIT = '"st", "raw", "berry"'
OTHER_SPLIT = re.compile(r'"straw"|\bst, raw, berry\b|\bst/raw/berry\b|"st" \+')
WORD_PIECE = re.compile(r"\bword[- ]pieces?\b", re.I)
# Notes keep a plain body; people, years and paper titles go to a closing "Sources:" line with links.
PEOPLE = re.compile(r"\b(?:Amodei|Douthat|Holtzman|Guzdial|Feucht|Petrov|Yennie|Dodge|Casper|Sharma|Nelson F|"
                    r"Eykholt|Goodfellow|Shlens|Szegedy|Buolamwini|Gebru|Raji|Kojima|Greshake|Kramer|Rosenworcel|"
                    r"Liang|Shumailov|Brynjolfsson|Danielle Li|Raymond|Cunningham|Bereska|Gavves|Castel|Schwartz|"
                    r"Ziwei)\b|\band colleagues\b|\bet al\b")
GENERIC_CHECK = re.compile(r"\b(?:check|confirm|verify|find)\b[^.]*\b(?:source|yourself|elsewhere|somewhere else)\b", re.I)
generic_core = []
# The app derives a catalog card's id from its position, so a published card never moves. A go-deeper card
# written after publication sits under its chapter's `added` as (position, front, back, hint, link) and takes
# exactly that position in the deck; all other cards fill the remaining positions in file order.
FIRST_ADDED = 452  # cards published before the first `added` one
reserved = {}
for ch in chapters_src:
    for i, c in enumerate(ch.get('added', []), len(ch['deeper'])):
        where = f"{ch['meta']['id']} d{i}"
        if c[0] < FIRST_ADDED: problems.append(f'{where}: position clash: {c[0]} is below {FIRST_ADDED}, a published place')
        if c[0] in reserved: problems.append(f'{where}: position clash: {c[0]} is already taken by {reserved[c[0]]}')
        reserved[c[0]] = where
total = sum(len(ch['core']) + len(ch['deeper']) + len(ch.get('added', [])) for ch in chapters_src)
for pos, where in reserved.items():
    if pos >= total: problems.append(f'{where}: position gap: {pos} in a deck of {total} cards')
free = (i for i in itertools.count() if i not in reserved)
placed = {}
current = next((d['cards'] for d in json.load(open(DECKS, encoding='utf-8')) if d.get('stableId') == deck['stableId']), [])
# Chapters whose Short gives one message and no tip (Hervé, 22 Dec 2026): no "what to do" card.
NO_ADVICE = {'shown_thoughts', 'poison_250', 'half_new_articles', 'collapse_not_destiny', 'agent_task_length',
             'ai_energy_per_prompt'}
# Chapters whose Short's one message is a trend over years: the years stay in the text.
YEAR_OK = {'half_new_articles', 'agent_task_length'}
# The "what to do" card: the learner's own move, third in the core at most.
ACTION = re.compile(r"\b(?:what should you|how should you|what can you do|how can you|what question should you|"
                    r"how much (?:weight|access) should|what should decide)\b", re.I)

sys.path.insert(0, str(HERE.parent))
from videos import video_url  # noqa: E402  (courses/videos.py: links of published Shorts)

for ch in chapters_src:
    meta = ch['meta']
    meta['videoURL'] = video_url(meta['videoId'], 'EN') or meta.get('videoURL')
    deck['chapters'].append(meta)
    cid = meta['id']
    check_text(f'{cid} summary', meta['summary'])
    if OTHER_SPLIT.search(meta['summary']): problems.append(f'{cid} summary: strawberry split not spelled {CANON_SPLIT}')
    acts = [i for i, c in enumerate(ch['core']) if ACTION.search(c[0])]
    if not acts and cid not in NO_ADVICE: problems.append(f'{cid}: no "what to do" card in the core')
    elif acts and acts[0] > 2: problems.append(f'{cid}: first "what to do" card is core card {acts[0] + 1} (third at most)')
    added = ch.get('added', [])
    tiers = [('core', 'c', ch['core']), ('deeper', 'd', ch['deeper']), ('deeper', 'd', added)]
    keys = {}
    for tier, prefix, cards in tiers:
        first = len(ch['deeper']) if cards is added else 0
        for i, row in enumerate(cards, first):
            front, back, hint, link = row[-4:]
            w = f'{cid} {prefix}{i}'
            check_card(w, front, back, hint)
            if tier == 'core':
                if QUOTE_RECALL.search(front): problems.append(f'{w}: core card recalls a quote or a speaker: {front[:60]}')
                if cid not in YEAR_OK and YEAR.search(front + ' ' + back): problems.append(f'{w}: year in a core card')
                if GENERIC_CHECK.search(back): generic_core.append(w)
            for x in (front, back, hint):
                if OTHER_SPLIT.search(x): problems.append(f'{w}: strawberry split not spelled {CANON_SPLIT}')
                if WORD_PIECE.search(x): problems.append(f'{w}: "word piece" (picture the chunk, then say token)')
            card = {"front": front, "back": back, "hint": hint, "referenceLink": link, "chapterId": cid, "tier": tier}
            pos = row[0] if cards is added else next(free)
            # An added card may not take the place the current deck gives to another chapter's card.
            if cards is added and pos < len(current) and current[pos]['chapterId'] != cid:
                problems.append(f"{w}: position clash: {pos} holds a {current[pos]['chapterId']} card in {DECKS.name}")
            keys[f'{prefix}{i}'] = pos
            placed[pos] = card
    n = len(keys)
    if not 6 <= len(ch['core']) <= 8: problems.append(f'{cid}: {len(ch["core"])} core cards (want 6 to 8)')
    if not ch['deeper']: problems.append(f'{cid}: no go-deeper cards')
    if not 10 <= n <= 20: problems.append(f'{cid}: {n} cards')
    if not 2 <= len(ch['notes']) <= 4: problems.append(f'{cid}: {len(ch["notes"])} notes')
    fronts = [c[-4] for _, _, cs in tiers for c in cs]
    if len(set(fronts)) != len(fronts): problems.append(f'{cid}: duplicate card front')
    linked = set()
    for j, nt in enumerate(ch['notes']):
        paras = nt['text'].split('\n\n')
        src = paras.pop() if paras[-1].startswith('Sources: ') else ''
        if not src: problems.append(f'{cid} note {j}: no closing "Sources: " line')
        elif nt['link'] not in src: problems.append(f'{cid} note {j}: Sources line lacks the note link')
        if LONG_DASH in src: problems.append(f'{cid} note {j}: long dash in Sources')
        body = '\n\n'.join(paras)
        wc = len(body.split())
        if not 100 <= wc <= 400: problems.append(f'{cid} note {j}: {wc} words')
        if cid not in YEAR_OK and YEAR.search(body): problems.append(f'{cid} note {j}: year in the body (move it to Sources): {YEAR.search(body).group(0)}')
        if PEOPLE.search(body): problems.append(f'{cid} note {j}: person or citation in the body: {PEOPLE.search(body).group(0)}')
        if OTHER_SPLIT.search(body): problems.append(f'{cid} note {j}: strawberry split not spelled {CANON_SPLIT}')
        if WORD_PIECE.search(body) and cid != 'fifteen_trillion': problems.append(f'{cid} note {j}: "word piece"')
        if len(paras) > 4: problems.append(f'{cid} note {j}: {len(paras)} paragraphs (max 4)')
        if len(paras[0].split()) > 70: problems.append(f'{cid} note {j}: first paragraph {len(paras[0].split())} words')
        check_text(f'{cid} note {j}', body); check_text(f'{cid} note {j} name', nt['name'])
        bad = [k for k in nt['cards'] if k not in keys]
        if bad: problems.append(f'{cid} note {j}: unknown card keys {bad}')
        if not 3 <= len(nt['cards']) <= 12: problems.append(f'{cid} note {j}: links {len(nt["cards"])} cards')
        linked |= set(nt['cards'])
        deck['sampleIdeas'].append({
            "name": nt['name'], "textDescription": nt['text'], "videoURL": None,
            "externalLinkURL": nt['link'],
            "linkedCardIndices": sorted(keys[k] for k in nt['cards'] if k in keys), "chapterId": cid})
    unlinked = [f'd{i}' for i in range(len(ch['deeper']) + len(added)) if f'd{i}' not in linked]
    if unlinked: problems.append(f'{cid}: go-deeper cards not tied to a note: {unlinked}')
    alltext = ' '.join([meta['summary']] + [nt['text'] for nt in ch['notes']]
                       + [x for _, _, cs in tiers for c in cs for x in c[-4:-1]])
    nc = len(re.findall(r'\bcheck it\b', alltext, re.I))
    if nc > 1: problems.append(f'{cid}: "check it" {nc} times (max 1)')

if len(generic_core) > 1: problems.append(f'generic "check the source" card in the core of {generic_core} (once in the course)')
links = [s['externalLinkURL'] for s in deck['sampleIdeas']]
for u in set(links):
    if links.count(u) > 1: problems.append(f'duplicate externalLinkURL {u}')

if problems:
    print('\n'.join(problems)); sys.exit(1)
deck['cards'] = [placed[i] for i in range(total)]

decks = json.load(open(DECKS, encoding='utf-8'))
idx = [i for i, d in enumerate(decks) if d.get('stableId') == deck['stableId']]
if idx: decks[idx[0]] = deck
else: decks.append(deck)
with open(DECKS, 'w', encoding='utf-8') as f:
    f.write(json.dumps(decks, ensure_ascii=False, indent=2))
for ch in chapters_src:
    print(f"{ch['meta']['order']}. {ch['meta']['title']}: {len(ch['core'])} core + {len(ch['deeper']) + len(ch.get('added', []))} deeper cards, "
          f"{len(ch['notes'])} notes, note words {[len(n['text'].split()) for n in ch['notes']]}")
print(f"total {len(deck['cards'])} cards, {len(deck['sampleIdeas'])} notes")
