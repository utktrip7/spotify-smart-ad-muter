import time

import psutil
import win32gui
import win32process


def get_spotify_title():
    titles = []

    def check_window(hwnd, _):
        if not win32gui.IsWindowVisible(hwnd):
            return
        title = win32gui.GetWindowText(hwnd)
        if not title:
            return
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        try:
            name = psutil.Process(pid).name()
        except psutil.Error:
            return
        if name.lower() == "spotify.exe":
            titles.append(title)

    win32gui.EnumWindows(check_window, None)
    return titles[0] if titles else None


while True:
    print(get_spotify_title())
    time.sleep(1)