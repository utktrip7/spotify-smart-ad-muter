import time
from typing import Optional

from pycaw.pycaw import AudioUtilities, IAudioMeterInformation


def _spotify_sessions():
    sessions = []
    for session in AudioUtilities.GetAllSessions():
        process = session.Process
        if process and process.name().lower() == "spotify.exe":
            sessions.append(session)
    return sessions


def set_spotify_mute(muted: bool) -> bool:
    sessions = _spotify_sessions()
    for session in sessions:
        session.SimpleAudioVolume.SetMute(1 if muted else 0, None)
    return len(sessions) > 0


_cached_meters = []
_last_refresh = 0.0


def _refresh_meters() -> None:
    global _cached_meters, _last_refresh
    _cached_meters = [
        session._ctl.QueryInterface(IAudioMeterInformation)
        for session in _spotify_sessions()
    ]
    _last_refresh = time.monotonic()


def get_spotify_peak() -> Optional[float]:
    wait = 5.0 if _cached_meters else 1.0
    if time.monotonic() - _last_refresh > wait:
        _refresh_meters()
    try:
        values = [meter.GetPeakValue() for meter in _cached_meters]
    except Exception:
        _refresh_meters()
        return None
    return max(values) if values else None


AUDIBLE_THRESHOLD = 0.01


def is_spotify_audible() -> bool:
    peak = get_spotify_peak()
    return peak is not None and peak > AUDIBLE_THRESHOLD
