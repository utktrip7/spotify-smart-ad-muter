import time

from audio.windows_audio import get_spotify_peak, set_spotify_mute

print("Peak now:", get_spotify_peak())
print("Muting for 5 seconds...")
print("Found Spotify:", set_spotify_mute(True))
time.sleep(2)
print("Peak while muted:", get_spotify_peak())
time.sleep(3)
set_spotify_mute(False)
print("Unmuted.")