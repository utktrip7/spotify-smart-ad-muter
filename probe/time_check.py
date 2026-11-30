import time

from audio.windows_audio import is_spotify_audible
from platform_win.windows_window import get_spotify_title


def average_ms(function, runs=20):
    start = time.perf_counter()
    for _ in range(runs):
        function()
    return (time.perf_counter() - start) / runs * 1000


print(f"Title check: {average_ms(get_spotify_title):.1f} ms")
print(f"Sound check: {average_ms(is_spotify_audible):.1f} ms")