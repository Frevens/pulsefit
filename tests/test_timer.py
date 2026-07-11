import unittest

from app.services.timer_engine import build_countdown_sequence, build_timer_sequence, cancel_timer, is_timer_running, start_timer


class TimerTests(unittest.TestCase):
    def test_build_timer_sequence_counts_from_zero_to_limit(self):
        self.assertEqual(build_timer_sequence(3), [0, 1, 2, 3])

    def test_build_timer_sequence_includes_preparation_countdown(self):
        self.assertEqual(build_timer_sequence(3, 2), [2, 1, 0, 0, 1, 2, 3])

    def test_cancel_timer_stops_a_running_timer(self):
        class DummyRoot:
            def __init__(self):
                self.scheduled = []
                self.canceled = []
                self._id = 1

            def after(self, delay, callback, *args):
                self.scheduled.append((delay, callback, args))
                self._id += 1
                return self._id - 1

            def after_cancel(self, job_id):
                self.canceled.append(job_id)

        root = DummyRoot()
        start_timer(3, lambda value: None, root)

        self.assertTrue(is_timer_running(root))
        cancel_timer(root)
        self.assertFalse(is_timer_running(root))
        self.assertEqual(root.canceled, [1])

    def test_build_timer_sequence_handles_negative_values(self):
        self.assertEqual(build_timer_sequence(-2), [0])

    def test_build_countdown_sequence_counts_down_to_zero(self):
        self.assertEqual(build_countdown_sequence(3), [3, 2, 1, 0])


if __name__ == "__main__":
    unittest.main()
