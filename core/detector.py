from dataclasses import dataclass
from enum import Enum
from typing import Optional


class PlaybackState(Enum):
    MUSIC = "music"
    AD = "ad"
    PAUSED = "paused"
    LOADING = "loading"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class Signals:
    window_title: Optional[str]
    audio_playing: bool


GENERIC_TITLES = {"advertisement", "spotify", "spotify free", "spotify premium"}


def detect_state(signals: Signals) -> PlaybackState:
    title = signals.window_title

    if title is None:
        return PlaybackState.UNKNOWN

    clean = title.strip().lower()

    if clean in GENERIC_TITLES:
        if signals.audio_playing:
            return PlaybackState.LOADING
        return PlaybackState.PAUSED

    if not signals.audio_playing:
        return PlaybackState.PAUSED

    if " - " in title:
        return PlaybackState.MUSIC

    return PlaybackState.AD

def test_song_title_with_silence_is_paused():
    result = detect_state(Signals("Kesariya - Arijit Singh", False))
    assert result == PlaybackState.PAUSED


def test_no_title_is_unknown():
    result = detect_state(Signals(None, False))
    assert result == PlaybackState.UNKNOWN


def test_weird_title_is_unknown():
    result = detect_state(Signals("Some random window", True))
    assert result == PlaybackState.UNKNOWN


def test_title_ignores_capitals_and_spaces():
    result = detect_state(Signals("  ADVERTISEMENT  ", True))
    assert result == PlaybackState.AD
