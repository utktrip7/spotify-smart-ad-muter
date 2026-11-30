import threading
from typing import Callable

from core.controller import Action, MuteController
from core.detector import detect_state
from core.spotify_monitor import SpotifyMonitor


def run_loop(
        monitor: SpotifyMonitor,
        controller: MuteController,
        set_mute: Callable[[bool], bool],
        paused: threading.Event,
        stop: threading.Event,
        interval: float = 0.05,
) -> None:
    set_mute(False)
    try:
        while not stop.is_set():
            if paused.is_set():
                if controller.we_muted:
                    set_mute(False)
                controller.reset()
            else:
                state = detect_state(monitor.read_signals())
                action = controller.update(state)
                if action == Action.MUTE:
                    set_mute(True)
                    print("Ad detected: Spotify muted")
                elif action == Action.UNMUTE:
                    set_mute(False)
                    print("Music is back: Spotify unmuted")
            stop.wait(interval)
    finally:
        if controller.we_muted:
            set_mute(False)
