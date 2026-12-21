import unittest
import app


class Tests(unittest.TestCase):
    def test_success_and_exhaustion(self):
        from unittest.mock import Mock
        log = []
        fetch = Mock(side_effect=[TimeoutError(), TimeoutError(), 7])
        self.assertEqual(app.retry(fetch, delays=[1, 2], wait=log.append), 7)
        self.assertEqual(log, [1, 2])
        with self.assertRaises(TimeoutError):
            app.retry(Mock(side_effect=TimeoutError), delays=[], wait=log.append)
        with self.assertRaises(ValueError):
            app.retry(fetch, delays=[-1], wait=log.append)
        self.assertEqual(fetch.call_count, 3)
