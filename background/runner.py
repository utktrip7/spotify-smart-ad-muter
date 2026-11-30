import threading


def run_muter() -> int:
    from audio.windows_audio import is_spotify_audible, set_spotify_mute
    from background.ipc import CommandServer
    from background.manager import run_loop
    from core.controller import MuteController
    from core.spotify_monitor import SpotifyMonitor
    from platform_win.windows_window import get_spotify_title

    paused = threading.Event()
    stop = threading.Event()

    try:
        server = CommandServer(paused, stop)
    except OSError:
        print("Muter is already running.")
        return 1

    monitor = SpotifyMonitor(get_spotify_title, is_spotify_audible)
    controller = MuteController(ad_confirm_count=1)

    server.start()
    print("Ad muter running. Press Ctrl+C to stop.")
    try:
        run_loop(monitor, controller, set_spotify_mute, paused, stop)
    except KeyboardInterrupt:
        pass
    finally:
        stop.set()
        server.close()
    return 0
