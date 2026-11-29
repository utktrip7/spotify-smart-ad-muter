import time

from audio.windows_audio import is_spotify_audible
from core.detector import detect_state
from core.spotify_monitor import SpotifyMonitor
from platform_win.windows_window import get_spotify_title

monitor = SpotifyMonitor(get_spotify_title, is_spotify_audible)

while True:
    signals = monitor.read_signals()
    state = detect_state(signals)
    print(state.name, "|", signals.window_title, "|", signals.audio_playing)
    time.sleep(1)