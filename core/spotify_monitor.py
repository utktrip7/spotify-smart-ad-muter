from typing import Callable, Optional

from core.detector import Signals


class SpotifyMonitor:
    def __init__(
        self,
        read_title: Callable[[], Optional[str]],
        read_audible: Callable[[], bool],
    ) -> None:
        self._read_title = read_title
        self._read_audible = read_audible

    def read_signals(self) -> Signals:
        try:
            title = self._read_title()
            audible = self._read_audible()
        except Exception:
            return Signals(window_title=None, audio_playing=False)
        return Signals(window_title=title, audio_playing=audible)