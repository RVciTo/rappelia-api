#!/usr/bin/env python3
"""Build the French deck ai_literacy_course_fr into rappelia/sample_decks.json and sample_decks_v2.json.

Usage: python3 courses/ai_literacy_fr/build.py [--partial]   (then python3 scripts/validate.py)

Source: chapters/chNN_<id>.py, one file per chapter, same shape as courses/ai_literacy/chapters
(CHAPTER = {"meta", "core", "deeper", "notes"}), written in French by the French copywriter,
never translated line by line from the English file. Build order is file order; append, never
insert (card indices of users who imported the deck would shift). Display order is `order`.

The chapter `id` and `order` come from the English deck (ai_literacy_course), so the two decks
always agree; a chapter file gives `title`, `summary`, `durationSeconds` (the length of the French
render, never the English one) and, when it differs from the `-FR` rule, `videoId`. The v2 deck takes the English course's `minAppVersion`.
Without --partial the build refuses to run unless all 18 chapters are present.
The English course is read, never written.
"""
import json, re, sys
import importlib.util
from pathlib import Path

HERE = Path(__file__).parent
REPO = HERE.parent.parent
FLAT = REPO / 'rappelia' / 'sample_decks.json'
V2 = REPO / 'rappelia' / 'sample_decks_v2.json'
PARTIAL = '--partial' in sys.argv
LONG_DASH = chr(0x2014)
EN_ID, FR_ID = 'ai_literacy_course', 'ai_literacy_course_fr'
sys.path.insert(0, str(HERE.parent))
from videos import video_url  # noqa: E402  (courses/videos.py: links of published Shorts)

def load(path):
    return json.load(open(path, encoding='utf-8'))

en = next(d for d in load(V2) if d['stableId'] == EN_ID)
en_ch = {c['id']: c for c in en['chapters']}

deck = {
    "stableId": FR_ID,
    "name": "Culture IA",
    "description": "Comprendre comment l'IA fonctionne vraiment, une courte vidéo à la fois : prédiction, hallucinations, tokens, pièges, biais et ce qu'il y a dedans.",
    "color": "indigo",
    "category": "Technology",
    "language": "fr",
    "difficulty": "Débutant",
    "tags": ["ia", "culture ia", "chatbots", "esprit critique", "cours video"],
    "chapters": [], "cards": [], "sampleIdeas": [],
}

problems = []
YEAR = re.compile(r"\b(?:19|20)\d\d\b")
BANNED = re.compile(r"\bla vidéo\b|\bà l'écran\b|\bchapitre\b|sycophan", re.I)

def check_text(w, s):
    if LONG_DASH in s: problems.append(f'{w}: tiret long')
    if re.search(r'https?://', s): problems.append(f'{w}: URL dans le texte')
    if s != s.strip() or '  ' in s: problems.append(f'{w}: espaces en trop')
    m = BANNED.search(s)
    if m: problems.append(f'{w}: formule interdite "{m.group(0)}"')

files = sorted((HERE / 'chapters').glob('ch[0-9][0-9]_*.py'))
for f in files:
    spec = importlib.util.spec_from_file_location(f.stem, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ch = m.CHAPTER
    cid = ch['meta']['id']
    if cid not in en_ch:
        problems.append(f'{f.name}: id {cid} absent du cours anglais'); continue
    e = en_ch[cid]
    meta = {"id": cid, "order": e['order'], "title": ch['meta']['title'],
            "videoId": ch['meta'].get('videoId') or e['videoId'].replace('-EN', '-FR'),
            "videoURL": video_url(ch['meta'].get('videoId') or e['videoId'].replace('-EN', '-FR'), 'FR'),
            "durationSeconds": ch['meta'].get('durationSeconds'), "summary": ch['meta']['summary']}
    if meta['videoId'].isdigit():  # bare number: no rendered video, so no length to show
        del meta['durationSeconds']
    elif not meta['durationSeconds']:
        problems.append(f'{cid}: durationSeconds manquant (durée du rendu français)')
    deck['chapters'].append(meta)
    check_text(f'{cid} résumé', meta['summary']); check_text(f'{cid} titre', meta['title'])
    base = len(deck['cards']); keys = {}
    for tier, prefix in (('core', 'c'), ('deeper', 'd')):
        for i, (front, back, hint, link) in enumerate(ch[tier]):
            w = f'{cid} {prefix}{i}'
            for s in (front, back, hint): check_text(w, s)
            if not link.startswith('https://'): problems.append(f'{w}: lien source manquant')
            if len(hint) > 60: problems.append(f'{w}: indice {len(hint)} signes')
            if len(back.split()) > 30: problems.append(f'{w}: réponse de {len(back.split())} mots')
            keys[f'{prefix}{i}'] = len(deck['cards']) - base
            deck['cards'].append({"front": front, "back": back, "hint": hint, "referenceLink": link,
                                  "chapterId": cid, "tier": tier})
    n = len(keys)
    if not 6 <= len(ch['core']) <= 8: problems.append(f'{cid}: {len(ch["core"])} cartes core (6 à 8)')
    if not 10 <= n <= 18: problems.append(f'{cid}: {n} cartes (10 à 18)')
    if not 2 <= len(ch['notes']) <= 4: problems.append(f'{cid}: {len(ch["notes"])} notes (2 à 4)')
    fronts = [c[0] for t in ('core', 'deeper') for c in ch[t]]
    if len(set(fronts)) != len(fronts): problems.append(f'{cid}: question en double')
    linked = set()
    for j, nt in enumerate(ch['notes']):
        paras = nt['text'].split('\n\n')
        src = paras.pop() if paras[-1].startswith('Sources : ') else ''
        if not src: problems.append(f'{cid} note {j}: pas de paragraphe final "Sources : "')
        elif nt['link'] not in src: problems.append(f'{cid} note {j}: Sources sans le lien de la note')
        body = '\n\n'.join(paras)
        if not 120 <= len(body.split()) <= 400: problems.append(f'{cid} note {j}: {len(body.split())} mots')
        if YEAR.search(body): problems.append(f'{cid} note {j}: année dans le corps (la mettre dans Sources)')
        if len(paras) > 4: problems.append(f'{cid} note {j}: {len(paras)} paragraphes (4 max)')
        check_text(f'{cid} note {j}', body); check_text(f'{cid} note {j} titre', nt['name'])
        bad = [k for k in nt['cards'] if k not in keys]
        if bad: problems.append(f'{cid} note {j}: cartes inconnues {bad}')
        if not 3 <= len(nt['cards']) <= 12: problems.append(f'{cid} note {j}: {len(nt["cards"])} cartes liées')
        linked |= set(nt['cards'])
        deck['sampleIdeas'].append({
            "name": nt['name'], "textDescription": nt['text'], "videoURL": None,
            "externalLinkURL": nt['link'],
            "linkedCardIndices": sorted(base + keys[k] for k in nt['cards'] if k in keys), "chapterId": cid})
    unl = [f'd{i}' for i in range(len(ch['deeper'])) if f'd{i}' not in linked]
    if unl: problems.append(f'{cid}: cartes "pour aller plus loin" sans note: {unl}')

built = {c['id'] for c in deck['chapters']}
if not PARTIAL and built != set(en_ch):
    problems.append(f'chapitres manquants: {sorted(set(en_ch) - built)}')
if not deck['chapters']:
    problems.append('aucun chapitre dans chapters/')
if problems:
    print('\n'.join(problems)); sys.exit(1)

for path, with_min in ((FLAT, False), (V2, True)):
    decks = load(path)
    d = dict(deck)
    if with_min and en.get('minAppVersion'): d['minAppVersion'] = en['minAppVersion']
    idx = [i for i, x in enumerate(decks) if x['stableId'] == FR_ID]
    if idx: decks[idx[0]] = d
    else: decks.append(d)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(json.dumps(decks, ensure_ascii=False, indent=2))
print(f"{len(deck['chapters'])} chapitres, {len(deck['cards'])} cartes, {len(deck['sampleIdeas'])} notes")
