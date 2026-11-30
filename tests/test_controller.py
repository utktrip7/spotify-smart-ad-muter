from core.controller import Action, MuteController
from core.detector import PlaybackState

AD = PlaybackState.AD
MUSIC = PlaybackState.MUSIC
PAUSED = PlaybackState.PAUSED
UNKNOWN = PlaybackState.UNKNOWN


def test_single_ad_flash_does_not_mute():
    controller = MuteController(ad_confirm_count=3)
    assert controller.update(AD) == Action.NONE
    assert controller.update(MUSIC) == Action.NONE


def test_three_ads_in_a_row_mute():
    controller = MuteController(ad_confirm_count=3)
    controller.update(AD)
    controller.update(AD)
    assert controller.update(AD) == Action.MUTE


def test_music_after_ad_unmutes():
    controller = MuteController(ad_confirm_count=1)
    controller.update(AD)
    assert controller.update(MUSIC) == Action.UNMUTE


def test_pause_during_ad_keeps_muted():
    controller = MuteController(ad_confirm_count=1)
    controller.update(AD)
    assert controller.update(PAUSED) == Action.NONE


def test_spotify_closed_while_muted_unmutes():
    controller = MuteController(ad_confirm_count=1)
    controller.update(AD)
    assert controller.update(UNKNOWN) == Action.UNMUTE


def test_loading_never_mutes():
    controller = MuteController(ad_confirm_count=1)
    assert controller.update(PlaybackState.LOADING) == Action.NONE


def test_reset_forgets_muted_state():
    controller = MuteController(ad_confirm_count=1)
    controller.update(AD)
    controller.reset()
    assert controller.we_muted is False
    assert controller.update(MUSIC) == Action.NONE
