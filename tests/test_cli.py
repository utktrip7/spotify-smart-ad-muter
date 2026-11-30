from click.testing import CliRunner

from cli import commands


def test_pause_when_muter_running(monkeypatch):
    monkeypatch.setattr(commands, "send_command", lambda word: "paused")
    result = CliRunner().invoke(commands.cli, ["pause"])
    assert result.exit_code == 0
    assert "paused" in result.output


def test_resume_when_muter_running(monkeypatch):
    monkeypatch.setattr(commands, "send_command", lambda word: "resumed")
    result = CliRunner().invoke(commands.cli, ["resume"])
    assert result.exit_code == 0
    assert "resumed" in result.output


def test_pause_when_muter_not_running(monkeypatch):
    monkeypatch.setattr(commands, "send_command", lambda word: None)
    result = CliRunner().invoke(commands.cli, ["pause"])
    assert result.exit_code == 1
    assert "not running" in result.output


def test_help_lists_all_commands():
    result = CliRunner().invoke(commands.cli, ["--help"])
    assert result.exit_code == 0
    for name in ("pause", "resume", "run", "install", "uninstall"):
        assert name in result.output


def test_status_running(monkeypatch):
    monkeypatch.setattr(commands, "send_command", lambda word: "running")
    result = CliRunner().invoke(commands.cli, ["status"])
    assert result.exit_code == 0
    assert "running" in result.output


def test_status_when_not_running(monkeypatch):
    monkeypatch.setattr(commands, "send_command", lambda word: None)
    result = CliRunner().invoke(commands.cli, ["status"])
    assert result.exit_code == 1
    assert "not running" in result.output
