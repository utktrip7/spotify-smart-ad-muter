from enum import Enum

from core.detector import PlaybackState


class Action(Enum):
    MUTE = "mute"
    UNMUTE = "unmute"
    NONE = "none"


class MuteController:
    def __init__(self, ad_confirm_count: int = 3) -> None:
        self._ad_confirm_count = ad_confirm_count
        self._ad_streak = 0
        self._we_muted = False

    def reset(self) -> None:
        self._ad_streak = 0
        self._we_muted = False

    def update(self, state: PlaybackState) -> Action:
        if state == PlaybackState.AD:
            self._ad_streak += 1
            if not self._we_muted and self._ad_streak >= self._ad_confirm_count:
                self._we_muted = True
                return Action.MUTE
            return Action.NONE

        self._ad_streak = 0

        if self._we_muted and state in (PlaybackState.MUSIC, PlaybackState.UNKNOWN):
            self._we_muted = False
            return Action.UNMUTE
        return Action.NONE

    @property
    def we_muted(self) -> bool:
        return self._we_muted
