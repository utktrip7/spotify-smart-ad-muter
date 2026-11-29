import time

from audio.windows_audio import is_spotify_audible

while True:
    print(is_spotify_audible())
    time.sleep(1)