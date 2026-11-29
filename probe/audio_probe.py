import time

from pycaw.pycaw import AudioUtilities, IAudioMeterInformation


def get_spotify_peak():
    peak = None
    for session in AudioUtilities.GetAllSessions():
        process = session.Process
        if process and process.name().lower() == "spotify.exe":
            meter = session._ctl.QueryInterface(IAudioMeterInformation)
            value = meter.GetPeakValue()
            peak = value if peak is None else max(peak, value)
    return peak


while True:
    print(get_spotify_peak())
    time.sleep(1)