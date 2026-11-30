import time
from typing import Callable

from core.controller import Action, MuteController
from core.detector import detect_state
from core.spotify_monitor import SpotifyMonitor


def run_loop(
        monitor: SpotifyMonitor,
        controller: MuteController,
        set_mute: Callable[[bool], bool],
        interval: float = 1.0,
) -> None:
    try:
        while True:
            state = detect_state(monitor.read_signals())
            action = controller.update(state)
            if action == Action.MUTE:
                set_mute(True)
                print("Ad detected: Spotify muted")
            elif action == Action.UNMUTE:
                set_mute(False)
                print("Music is back: Spotify unmuted")
            time.sleep(interval)
    finally:
        if controller.we_muted:
            set_mute(False)
