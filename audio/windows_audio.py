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


def get_spotify_peak() -> Optional[float]:
    peak = None
    for session in _spotify_sessions():
        meter = session._ctl.QueryInterface(IAudioMeterInformation)
        value = meter.GetPeakValue()
        peak = value if peak is None else max(peak, value)
    return peak


AUDIBLE_THRESHOLD = 0.01


def is_spotify_audible() -> bool:
    peak = get_spotify_peak()
    return peak is not None and peak > AUDIBLE_THRESHOLD
