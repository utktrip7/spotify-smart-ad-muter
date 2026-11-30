# Spotify Smart Ad Muter

Mutes only Spotify during ads on Windows. No GUI.

## Commands
- `install`: start now and on every login
- `pause`: let ads play
- `resume`: mute ads again
- `status`: running or paused
- `uninstall`: stop and remove auto-start

## Use with Python
```
pip install -r requirements.txt
python main.py install
```

## Build the exe (on Windows)
```
pyinstaller --onefile --name spotify-ad-muter main.py
pyinstaller --onefile --noconsole --name spotify-ad-muter-bg background_main.py
```
Keep both exes in the same folder, then run `spotify-ad-muter.exe install`.

## Limits
- Detection uses the Spotify window title plus audio level. A tiny part of an ad may play before it mutes.
- Tested only on Spotify Free desktop.
- The exe is unsigned, so Smart App Control may block it.