import socket
import threading
from typing import Optional

HOST = "127.0.0.1"
DEFAULT_PORT = 47653


class CommandServer:
    def __init__(
        self,
        paused: threading.Event,
        stop: threading.Event,
        port: int = DEFAULT_PORT,
    ) -> None:
        self._paused = paused
        self._stop = stop
        self._socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._socket.bind((HOST, port))
        self._socket.listen()
        self._socket.settimeout(0.5)
        self.port = self._socket.getsockname()[1]
        self._thread = threading.Thread(target=self._serve, daemon=True)

    def start(self) -> None:
        self._thread.start()

    def close(self) -> None:
        self._socket.close()

    def _serve(self) -> None:
        while not self._stop.is_set():
            try:
                conn, _ = self._socket.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            with conn:
                conn.settimeout(1.0)
                try:
                    word = conn.recv(64).decode().strip().lower()
                    conn.sendall(self._handle(word).encode())
                except OSError:
                    continue

    def _handle(self, word: str) -> str:
        if word == "pause":
            self._paused.set()
            return "paused"
        if word == "resume":
            self._paused.clear()
            return "resumed"
        if word == "status":
            return "paused" if self._paused.is_set() else "running"
        if word == "stop":
            self._stop.set()
            return "stopping"
        return "unknown command"


def send_command(word: str, port: int = DEFAULT_PORT) -> Optional[str]:
    try:
        with socket.create_connection((HOST, port), timeout=2) as conn:
            conn.sendall(word.encode())
            return conn.recv(64).decode()
    except OSError:
        return None