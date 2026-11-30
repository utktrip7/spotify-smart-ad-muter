import threading

from background.manager import run_loop
from core.controller import MuteController
from core.detector import Signals


class FakeMonitor:
    def __init__(self, signals_list, stop):
        self._signals = list(signals_list)
        self._stop = stop

    def read_signals(self):
        signals = self._signals.pop(0)
        if not self._signals:
            self._stop.set()
        return signals


def test_ad_then_music_mutes_then_unmutes():
    paused = threading.Event()
    stop = threading.Event()
    calls = []

    def fake_set_mute(muted):
        calls.append(muted)
        return True

    monitor = FakeMonitor(
        [Signals("Scapia", True), Signals("Artist - Song", True)], stop
    )
    controller = MuteController(ad_confirm_count=1)
    run_loop(monitor, controller, fake_set_mute, paused, stop, interval=0.0)
    assert calls == [False, True, False]


def test_pause_while_muted_unmutes():
    paused = threading.Event()
    stop = threading.Event()
    calls = []

    def fake_set_mute(muted):
        calls.append(muted)
        if muted:
            paused.set()
        return True

    class AdMonitor:
        def read_signals(self):
            return Signals("Scapia", True)

    threading.Timer(0.3, stop.set).start()
    controller = MuteController(ad_confirm_count=1)
    run_loop(AdMonitor(), controller, fake_set_mute, paused, stop, interval=0.01)
    assert calls == [False, True, False]
