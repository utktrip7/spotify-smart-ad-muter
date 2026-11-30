import threading

import pytest

from background.ipc import CommandServer, send_command


def make_server():
    paused = threading.Event()
    stop = threading.Event()
    return CommandServer(paused, stop, port=0), paused, stop


def test_pause_resume_status():
    server, paused, stop = make_server()
    server.start()
    try:
        assert send_command("pause", server.port) == "paused"
        assert paused.is_set()
        assert send_command("status", server.port) == "paused"
        assert send_command("resume", server.port) == "resumed"
        assert not paused.is_set()
        assert send_command("status", server.port) == "running"
    finally:
        stop.set()
        server.close()


def test_stop_sets_stop_flag():
    server, paused, stop = make_server()
    server.start()
    try:
        assert send_command("stop", server.port) == "stopping"
        assert stop.is_set()
    finally:
        server.close()


def test_second_server_on_same_port_fails():
    server, paused, stop = make_server()
    try:
        with pytest.raises(OSError):
            CommandServer(threading.Event(), threading.Event(), port=server.port)
    finally:
        server.close()


def test_no_server_returns_none():
    server, paused, stop = make_server()
    port = server.port
    server.close()
    assert send_command("pause", port) is None