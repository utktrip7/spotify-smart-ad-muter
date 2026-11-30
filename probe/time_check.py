import time

from audio.windows_audio import is_spotify_audible
from core.spotify_monitor import SpotifyMonitor
from platform_win.windows_window import get_spotify_title

monitor = SpotifyMonitor(get_spotify_title, is_spotify_audible)

start = time.perf_counter()
for _ in range(20):
    monitor.read_signals()
elapsed = time.perf_counter() - start

print(f"Average per check: {elapsed / 20 * 1000:.1f} ms")
