from core.detector import Signals
from core.spotify_monitor import SpotifyMonitor


def test_reads_title_and_audio():
    monitor = SpotifyMonitor(lambda: "Artist - Song", lambda: True)
    assert monitor.read_signals() == Signals("Artist - Song", True)


def test_error_gives_safe_signals():
    def broken():
        raise RuntimeError("boom")

    monitor = SpotifyMonitor(broken, lambda: True)
    assert monitor.read_signals() == Signals(None, False)