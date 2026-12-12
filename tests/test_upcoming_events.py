from unittest import TestCase

from scripts.update_site import upcoming_events


class UpcomingEventsTest(TestCase):
    christmas = {
        "date": "2026-12-24",
        "href": "/contents/1128983",
        "title": "2026/12/24(木)・25(金)『Appare! CHRISTMAS 2026』開催決定！",
    }
    single_day = {"date": "2026-12-24", "href": "/contents/1", "title": "単日公演"}

    def test_christmas_stays_through_last_day(self):
        for today in ("2026-12-23", "2026-12-24", "2026-12-25"):
            with self.subTest(today=today):
                events = upcoming_events([self.christmas, self.christmas], today)
                self.assertEqual(len(events), 1)
                self.assertEqual(events[0]["date"], "2026-12-24")
                self.assertEqual(events[0]["endDate"], "2026-12-25")
                self.assertEqual(events[0]["url"], "https://appare-official.jp/contents/1128983")
        self.assertEqual(upcoming_events([self.christmas], "2026-12-26"), [])

    def test_single_day_keeps_existing_cutoff_and_shape(self):
        events = upcoming_events([self.single_day], "2026-12-24")
        self.assertEqual(len(events), 1)
        self.assertNotIn("endDate", events[0])
        self.assertEqual(upcoming_events([self.single_day], "2026-12-25"), [])

    def test_changed_start_date_does_not_inherit_old_end_date(self):
        rescheduled = {**self.christmas, "date": "2026-12-23"}
        self.assertEqual(upcoming_events([rescheduled], "2026-12-24"), [])
