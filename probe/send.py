import sys

from background.ipc import send_command

word = sys.argv[1] if len(sys.argv) > 1 else "status"
reply = send_command(word)
print(reply if reply is not None else "Muter is not running.")