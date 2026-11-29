from pycaw.pycaw import AudioUtilities


def _spotify_volume_controls():
    controls = []
    for session in AudioUtilities.GetAllSessions():
        process = session.Process
        if process and process.name().lower() == "spotify.exe":
            controls.append(session.SimpleAudioVolume)
    return controls


def set_spotify_mute(muted: bool) -> bool:
    controls = _spotify_volume_controls()
    for control in controls:
        control.SetMute(1 if muted else 0, None)
    return len(controls) > 0