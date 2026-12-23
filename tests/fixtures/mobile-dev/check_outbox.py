import unittest

from outbox import flush


class OutboxTests(unittest.TestCase):
    def test_reconnect_after_offline(self):
        def offline(item):
            raise ConnectionError("unavailable before transmission")

        queue = ["first", "second"]
        with self.assertRaises(ConnectionError):
            flush(queue, offline)
        self.assertEqual(queue, ["first", "second"])
        sent = []
        flush(queue, sent.append)
        self.assertEqual(sent, ["first", "second"])
        self.assertEqual(queue, [])
