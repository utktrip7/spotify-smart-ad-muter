from platform_win.windows_startup import (
    build_launch_command,
    disable_autostart,
    enable_autostart,
    is_autostart_enabled,
)

print("Command:", build_launch_command())
print("Before:", is_autostart_enabled())
enable_autostart()
print("After enable:", is_autostart_enabled())
disable_autostart()
print("After disable:", is_autostart_enabled())
