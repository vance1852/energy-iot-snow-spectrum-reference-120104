import json
from pathlib import Path
import socket
from threading import Thread
import unittest

from read_input import read_input


class WireTest(unittest.TestCase):
    def test_loopback_stream_and_reconnect(self):
        """两次回环连接按原始字节传送合成设备回报。"""
        sessions = json.loads(Path("fixtures/wire.json").read_bytes())
        received = []
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen()
            listener.settimeout(3)

            def relay():
                for session in sessions:
                    connection, _ = listener.accept()
                    with connection:
                        for chunk in session:
                            connection.sendall(bytes.fromhex(chunk))

            worker = Thread(target=relay)
            worker.start()
            try:
                for _ in sessions:
                    with socket.create_connection(listener.getsockname(), timeout=3) as client:
                        with client.makefile("rb") as reader:
                            received.extend(json.loads(line) for line in reader)
            finally:
                worker.join(timeout=5)
            self.assertFalse(worker.is_alive())
        self.assertEqual(len(sessions), 2)
        self.assertTrue(all(frame["session"] == frame["record"]["device"] for frame in received))
        self.assertEqual([frame["record"] for frame in received], read_input()[1]["events"])
