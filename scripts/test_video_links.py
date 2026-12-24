#!/usr/bin/env python3
"""Tests for the video-link guard and the publish rule. Run: python3 scripts/test_video_links.py"""
import contextlib
import copy
import datetime as dt
import io
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_video_only_diff as guard  # noqa: E402
import publish_videos as pub  # noqa: E402

LINK = 'https://www.youtube.com/shorts/nqeQqDyQssU'
IDS = {'201-EN': 'nqeQqDyQssU'}
BASE = [{
    'stableId': 'ai_literacy_course',
    'chapters': [{'id': 'next_word', 'order': 1, 'title': 'Next word', 'videoId': '201-nextWord-EN',
                  'videoURL': None, 'durationSeconds': 40, 'summary': 'S'}],
    'cards': [{'id': 'c1', 'front': 'Q?', 'back': 'A.', 'chapterId': 'next_word'}],
    'sampleIdeas': [{'name': 'N', 'textDescription': 'T', 'videoURL': None, 'chapterId': 'next_word'}],
}]


def changed(fn):
    new = copy.deepcopy(BASE)
    fn(new)
    return guard.catalog_problems('decks', BASE, new, IDS)


class Guard(unittest.TestCase):
    def test_chapter_link_added_is_accepted(self):
        self.assertEqual(changed(lambda d: d[0]['chapters'][0].update(videoURL=LINK)), [])

    def test_no_change_is_accepted(self):
        self.assertEqual(changed(lambda d: None), [])

    def test_card_text_change_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['cards'][0].update(back='Other.')))

    def test_note_video_change_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['sampleIdeas'][0].update(videoURL=LINK)))

    def test_duration_change_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(durationSeconds=41)))

    def test_link_with_title_change_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(videoURL=LINK, title='New')))

    def test_link_removed_is_refused(self):
        old = copy.deepcopy(BASE)
        old[0]['chapters'][0]['videoURL'] = LINK
        self.assertTrue(guard.catalog_problems('decks', old, BASE, IDS))

    def test_non_shorts_link_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(videoURL='https://example.com/v')))

    def test_deck_added_is_refused(self):
        self.assertTrue(changed(lambda d: d.append({'stableId': 'x', 'chapters': []})))

    def test_other_file_is_refused(self):
        self.assertTrue(guard.file_problems({'rappelia/sample_decks.json', 'scripts/validate.py'}))
        self.assertEqual(guard.file_problems(set(guard.ALLOWED)), [])

    def test_published_link_removed_is_refused(self):
        self.assertTrue(guard.links_problems({'201-EN': LINK}, {}, IDS))
        self.assertTrue(guard.links_problems({}, {'201-EN': 'http://youtu.be/x'}, IDS))
        self.assertEqual(guard.links_problems({}, {'201-EN': LINK}, IDS), [])

    def test_number_turned_boolean_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(order=True)))
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(durationSeconds=40.0)))

    def test_link_with_trailing_newline_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(videoURL=LINK + '\n')))
        self.assertTrue(guard.links_problems({}, {'201-EN': LINK + '\n'}, IDS))

    def test_unmapped_shorts_id_is_refused(self):
        other = 'https://www.youtube.com/shorts/dQw4w9WgXcQ'
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(videoURL=other)))
        self.assertTrue(guard.links_problems({}, {'201-EN': other}, IDS))


JSON_OK = json.dumps({'author_name': 'Rappelia', 'title': 't'})


def verdicts(table):
    return lambda k, yid: table[yid]


class Classify(unittest.TestCase):
    def test_public_needs_json_and_exact_channel(self):
        self.assertEqual(pub.classify(200, JSON_OK, 'Rappelia'), 'public')

    def test_consent_page_is_an_error(self):
        html = '<!DOCTYPE html><html><title>Before you continue to YouTube</title></html>'
        self.assertTrue(pub.classify(200, html, 'Rappelia').startswith('error'))

    def test_wrong_channel_is_an_error(self):
        other = json.dumps({'author_name': 'Rick Astley'})
        self.assertTrue(pub.classify(200, other, 'Rappelia').startswith('error'))
        self.assertTrue(pub.classify(200, JSON_OK, 'Rappelia FR').startswith('error'))

    def test_statuses(self):
        for status in (401, 403, 404):
            self.assertEqual(pub.classify(status, '', 'Rappelia'), 'not_public')
        for status in (429, 500, 503, None, 302):
            self.assertTrue(pub.classify(status, '', 'Rappelia').startswith('error'))


class PublishRule(unittest.TestCase):
    def test_only_public_videos_are_linked(self):
        v = verdicts({'nqeQqDyQssU': 'public', 'uCwmM6TxRNM': 'not_public'})
        new, added, notes, errors = pub.decide({'201-EN': 'nqeQqDyQssU', '217-EN': 'uCwmM6TxRNM'}, {}, v)
        self.assertEqual((new, added, errors), ({'201-EN': LINK}, ['201-EN'], []))
        self.assertIn('not public yet: 217-EN uCwmM6TxRNM', notes)

    def test_error_is_reported(self):
        for v in ('error: HTTP 429', 'error: network error', 'error: HTTP 503'):
            new, added, _, errors = pub.decide({'201-EN': 'nqeQqDyQssU'}, {}, lambda k, y: v)
            self.assertTrue(errors)

    def test_link_no_longer_public_is_kept_and_reported(self):
        new, added, notes, errors = pub.decide({'201-EN': 'nqeQqDyQssU'}, {'201-EN': LINK}, lambda k, y: 'not_public')
        self.assertEqual((new, added, errors), ({'201-EN': LINK}, [], []))
        self.assertTrue(any('no longer public' in n for n in notes))

    def test_replaced_video_moves_link_once_public(self):
        old = 'https://www.youtube.com/shorts/IH9ga4WraNQ'
        new, added, _, _ = pub.decide({'215-EN': '4OfVmdAzKYc'}, {'215-EN': old}, lambda k, y: 'public')
        self.assertEqual(new['215-EN'], 'https://www.youtube.com/shorts/4OfVmdAzKYc')

    def test_canary_is_one_linked_video_per_language(self):
        pubd = {'201-EN': LINK, '202-EN': 'https://www.youtube.com/shorts/0Prl2oLwCCg'}
        self.assertEqual(pub.canaries(pubd, {'201-EN': 'nqeQqDyQssU', '202-EN': '0Prl2oLwCCg'}), {'EN': '201-EN'})
        self.assertEqual(pub.canaries({}, {'201-EN': 'nqeQqDyQssU'}), {})

    def test_overdue_after_seven_days(self):
        planned = {'224-EN': '2027-01-12'}
        self.assertEqual(pub.overdue(['224-EN'], planned, dt.date(2027, 1, 19)), [])
        self.assertEqual(pub.overdue(['224-EN'], planned, dt.date(2027, 1, 20)), ['224-EN (planned 2027-01-12)'])
        self.assertEqual(pub.overdue(['218-EN'], planned, dt.date(2030, 1, 1)), [])


class Run(unittest.TestCase):
    """main() with YouTube stubbed: a blocked runner or a bad answer ends red and writes nothing."""

    def run_with(self, answer):
        before = pub.PUBLISHED.read_bytes()
        real = pub.fetch_oembed
        pub.fetch_oembed = answer
        try:
            with contextlib.redirect_stdout(io.StringIO()) as out:
                code = pub.main()
        finally:
            pub.fetch_oembed = real
        self.assertEqual(pub.PUBLISHED.read_bytes(), before)
        return code, out.getvalue()

    def test_blocked_runner_fails(self):
        for answer in ((403, ''), (429, ''), (None, ''), (200, '<html>consent</html>')):
            code, out = self.run_with(lambda yid, a=answer: a)
            self.assertEqual(code, 1, answer)
            self.assertIn('YouTube is not answering this runner', out)

    def test_one_error_after_canary_fails(self):
        linked = {u.rsplit('/', 1)[1] for u in json.loads(pub.PUBLISHED.read_text()).values()}

        def answer(yid):
            if yid in linked:
                lang = 'Rappelia'
                for k, v in json.loads(pub.IDS.read_text())['videos'].items():
                    if v == yid and k.endswith('FR'):
                        lang = 'Rappelia FR'
                return 200, json.dumps({'author_name': lang})
            return (429, '') if yid == 'SbUhPGNrcpA' else (403, '')
        code, out = self.run_with(answer)
        self.assertEqual(code, 1)
        self.assertIn('nothing written', out)


if __name__ == '__main__':
    unittest.main(verbosity=1)
