import sys

import click

from background.ipc import send_command


@click.group()
def cli() -> None:
    """Spotify Smart Ad Muter."""


def _send(word: str, done_message: str) -> None:
    reply = send_command(word)
    if reply is None:
        click.echo("Muter is not running.")
        sys.exit(1)
    click.echo(done_message)


@cli.command()
def pause() -> None:
    """Stop muting ads."""
    _send("pause", "Ad muting paused.")


@cli.command()
def resume() -> None:
    """Start muting ads again."""
    _send("resume", "Ad muting resumed.")


@cli.command()
def status() -> None:
    """Show if the muter is running or paused."""
    reply = send_command("status")
    if reply is None:
        click.echo("Muter is not running.")
        sys.exit(1)
    click.echo(f"Muter is {reply}.")


@cli.command()
def run() -> None:
    """Run the muter in this window."""
    from background.runner import run_muter

    sys.exit(run_muter())


@cli.command()
def install() -> None:
    """Start the muter now and on every Windows login."""
    from platform_win.windows_startup import enable_autostart, start_background

    enable_autostart()
    if send_command("status") is None:
        start_background()
        click.echo("Installed. Muter started in the background.")
    else:
        click.echo("Installed. Muter is already running.")


@cli.command()
def uninstall() -> None:
    """Stop the muter and remove auto-start."""
    from platform_win.windows_startup import disable_autostart

    send_command("stop")
    disable_autostart()
    click.echo("Uninstalled. Muter stopped and auto-start removed.")
