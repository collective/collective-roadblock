"""Tests for reading the settings from the environment."""

from collective.roadblock import settings
from collective.roadblock.utils import asbool
from collective.roadblock.utils import aslist

import importlib
import pytest


@pytest.mark.parametrize(
    "value,expected",
    (
        (None, False),
        (True, True),
        (False, False),
        ("", False),
        ("false", False),
        ("0", False),
        ("true", True),
        (" Yes ", True),
        ("on", True),
        ("1", True),
    ),
)
def test_asbool(value, expected: bool):
    assert asbool(value) is expected


@pytest.mark.parametrize(
    "value,expected",
    (
        (None, ()),
        ("", ()),
        ("@users", ("@users",)),
        ("@users, @@site-logo", ("@users", "@@site-logo")),
        (" @users  @@site-logo ,", ("@users", "@@site-logo")),
    ),
)
def test_aslist(value, expected: tuple[str, ...]):
    assert aslist(value) == expected


class TestSettings:
    """The settings module reads the environment when it is imported."""

    @pytest.fixture(autouse=True)
    def _reload(self, monkeypatch):
        yield
        monkeypatch.undo()
        importlib.reload(settings)

    def test_defaults(self, monkeypatch):
        monkeypatch.delenv("ENABLE_ROADBLOCK", raising=False)
        monkeypatch.delenv("ROADBLOCK_ALLOW", raising=False)
        importlib.reload(settings)
        assert settings.ENABLED is False
        assert settings.ALLOW_LISTED == settings.DEFAULT_ALLOW_LISTED

    def test_from_environment(self, monkeypatch):
        monkeypatch.setenv("ENABLE_ROADBLOCK", "true")
        monkeypatch.setenv("ROADBLOCK_ALLOW", "@users,@@site-logo")
        importlib.reload(settings)
        assert settings.ENABLED is True
        assert settings.DEFAULT_ALLOW_LISTED | {
            "@users",
            "@@site-logo",
        } == settings.ALLOW_LISTED
