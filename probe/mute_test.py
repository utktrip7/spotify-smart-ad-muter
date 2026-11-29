import time

from audio.windows_audio import set_spotify_mute

print("Muting Spotify for 5 seconds...")
print("Found Spotify:", set_spotify_mute(True))
time.sleep(5)
set_spotify_mute(False)
print("Unmuted.")