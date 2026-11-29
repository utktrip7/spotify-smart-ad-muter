from core.detector import PlaybackState, Signals, detect_state


def test_generic_title_with_sound_is_ad():
    result = detect_state(Signals("Advertisement", True))
    assert result == PlaybackState.AD


def test_generic_title_with_silence_is_paused():
    result = detect_state(Signals("Advertisement", False))
    assert result == PlaybackState.PAUSED


def test_song_title_with_sound_is_music():
    result = detect_state(Signals("Kesariya - Arijit Singh", True))
    assert result == PlaybackState.MUSIC


def test_song_title_with_silence_is_paused():
    result = detect_state(Signals("Kesariya - Arijit Singh", False))
    assert result == PlaybackState.PAUSED


def test_no_title_is_unknown():
    result = detect_state(Signals(None, False))
    assert result == PlaybackState.UNKNOWN


def test_advertiser_name_with_sound_is_ad():
    result = detect_state(Signals("Scapia", True))
    assert result == PlaybackState.AD


def test_advertiser_name_with_silence_is_paused():
    result = detect_state(Signals("Scapia", False))
    assert result == PlaybackState.PAUSED


def test_title_ignores_capitals_and_spaces():
    result = detect_state(Signals("  ADVERTISEMENT  ", True))
    assert result == PlaybackState.AD
