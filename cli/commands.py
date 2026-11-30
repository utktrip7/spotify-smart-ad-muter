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
def run() -> None:
    """Run the muter in this window."""
    from background.runner import run_muter

    sys.exit(run_muter())
