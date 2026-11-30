# Spotify Smart Ad Muter

Mutes only Spotify during ads on Windows. No GUI. It runs quietly in the background, mutes the ad, and brings the volume back when the music returns.

Tested on Spotify Free desktop.

## Setup (new users)

You need: a Windows laptop and the Spotify desktop app.

### Option 1 — One double-click (easiest)

1. Download this repo: click the green **Code** button → **Download ZIP**, then extract the zip.
2. Make sure Python is installed (from [python.org](https://www.python.org/downloads/) — tick **"Add Python to PATH"** while installing).
3. Double-click **`install.bat`**.

That's it. The bat file checks Python, installs the libraries the tool needs, and sets everything up. The muter starts now and on every login.

### Option 2 — Ready-made exe (no Python)

1. Download the zip from this repo's **Releases** page and extract it.
2. Keep both exes in the same folder: `spotify-ad-muter.exe` and `spotify-ad-muter-bg.exe`.
3. Open a terminal in that folder and run:

```
spotify-ad-muter.exe install
```

### Option 3 — Manual (Python commands)

```
pip install -r requirements.txt
python main.py install
```

## Commands

- `install` — start now and on every login
- `pause` — let ads play
- `resume` — mute ads again
- `status` — running or paused
- `uninstall` — stop and remove auto-start

With Python, run them like `python main.py pause`. With the exe, run them like `spotify-ad-muter.exe pause`.

## Build the exe (on Windows)

For developers who want to build the exes themselves:

```
pyinstaller --onefile --name spotify-ad-muter main.py
pyinstaller --onefile --noconsole --name spotify-ad-muter-bg background_main.py
```

Keep both exes in the same folder, then run `spotify-ad-muter.exe install`.

## How it works

Detection uses the Spotify window title plus audio level. When an ad is detected, only Spotify's volume is muted — the rest of your system sound is untouched.

## Limits

- A tiny part of an ad may play before it mutes.
- Tested only on Spotify Free desktop.
- The exe is unsigned, so Smart App Control may block it.
