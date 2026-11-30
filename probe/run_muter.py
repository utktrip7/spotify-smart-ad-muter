import threading

from audio.windows_audio import is_spotify_audible, set_spotify_mute
from background.manager import run_loop
from core.controller import MuteController
from core.spotify_monitor import SpotifyMonitor
from platform_win.windows_window import get_spotify_title

monitor = SpotifyMonitor(get_spotify_title, is_spotify_audible)
controller = MuteController(ad_confirm_count=1)
paused = threading.Event()
stop = threading.Event()

print("Ad muter running. Press Ctrl+C to stop.")
run_loop(monitor, controller, set_spotify_mute, paused, stop)