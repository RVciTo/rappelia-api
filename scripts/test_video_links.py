#!/usr/bin/env python3
"""Tests for the video-link guard and the publish rule. Run: python3 scripts/test_video_links.py"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_video_only_diff as guard  # noqa: E402
import publish_videos as pub  # noqa: E402

LINK = 'https://www.youtube.com/shorts/nqeQqDyQssU'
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
    return guard.catalog_problems('decks', BASE, new)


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
        self.assertTrue(guard.catalog_problems('decks', old, BASE))

    def test_non_shorts_link_is_refused(self):
        self.assertTrue(changed(lambda d: d[0]['chapters'][0].update(videoURL='https://example.com/v')))

    def test_deck_added_is_refused(self):
        self.assertTrue(changed(lambda d: d.append({'stableId': 'x', 'chapters': []})))

    def test_other_file_is_refused(self):
        self.assertTrue(guard.file_problems({'rappelia/sample_decks.json', 'scripts/validate.py'}))
        self.assertEqual(guard.file_problems(set(guard.ALLOWED)), [])

    def test_published_link_removed_is_refused(self):
        self.assertTrue(guard.links_problems({'201-EN': LINK}, {}))
        self.assertTrue(guard.links_problems({}, {'201-EN': 'http://youtu.be/x'}))
        self.assertEqual(guard.links_problems({}, {'201-EN': LINK}), [])


class PublishRule(unittest.TestCase):
    def test_only_public_videos_are_linked(self):
        status = {'nqeQqDyQssU': 200, 'uCwmM6TxRNM': 403}.get
        new, added, _ = pub.decide({'201-EN': 'nqeQqDyQssU', '217-EN': 'uCwmM6TxRNM'}, {}, status)
        self.assertEqual(new, {'201-EN': LINK})
        self.assertEqual(added, ['201-EN'])

    def test_network_error_changes_nothing(self):
        new, added, warnings = pub.decide({'201-EN': 'nqeQqDyQssU'}, {}, lambda y: None)
        self.assertEqual((new, added), ({}, []))
        self.assertTrue(warnings)

    def test_link_no_longer_public_is_kept_and_reported(self):
        new, added, warnings = pub.decide({'201-EN': 'nqeQqDyQssU'}, {'201-EN': LINK}, lambda y: 403)
        self.assertEqual(new, {'201-EN': LINK})
        self.assertEqual(added, [])
        self.assertTrue(any('no longer public' in w for w in warnings))

    def test_replaced_video_moves_link_once_public(self):
        old = 'https://www.youtube.com/shorts/IH9ga4WraNQ'
        new, added, _ = pub.decide({'215-EN': '4OfVmdAzKYc'}, {'215-EN': old}, lambda y: 200)
        self.assertEqual(new['215-EN'], 'https://www.youtube.com/shorts/4OfVmdAzKYc')
        self.assertEqual(added, ['215-EN'])


if __name__ == '__main__':
    unittest.main(verbosity=1)
