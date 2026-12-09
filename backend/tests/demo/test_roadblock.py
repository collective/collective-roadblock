"""The roadblock in the demo site: anonymous visitors out, picard in."""

from . import PAGE
from . import PASSWORD
from . import USERNAME
from . import VOLTO_PROFILE
from collections.abc import Callable
from collective.roadblock import settings
from pytest_plone.fixtures.requests import RelativeSession

import pytest


#: Paths of the demo site, as ``(path, through the REST API)``.
PATHS = (
    ("", True),
    ("", False),
    (PAGE, True),
    (PAGE, False),
    ("@navigation", True),
    ("@search", True),
)


@pytest.fixture
def roadblock(monkeypatch: pytest.MonkeyPatch) -> Callable[[bool], None]:
    """Return a function that enables or disables the roadblock.

    :param monkeypatch: pytest's monkeypatch fixture.
    :returns: Function taking whether the roadblock is enabled.
    """

    def func(enabled: bool) -> None:
        monkeypatch.setattr(settings, "ENABLED", enabled)

    return func


def _get(session: RelativeSession, path: str) -> int:
    """Return the status code of a GET request, without following redirects.

    :param session: Session to send the request with.
    :param path: Path under the session's base URL.
    :returns: The response's status code.
    """
    return session.get(f"/{path}", allow_redirects=False).status_code


@pytest.mark.portal(profiles=[VOLTO_PROFILE])
class TestRoadblockEnabled:
    @pytest.fixture(autouse=True)
    def _setup(self, committed_portal, roadblock) -> None:
        roadblock(True)

    @pytest.mark.parametrize("path,api", PATHS)
    def test_anonymous_blocked(self, request_factory, path: str, api: bool):
        session = request_factory(api=api)
        assert _get(session, path) == 401

    @pytest.mark.parametrize("path,api", PATHS)
    def test_picard_reaches(self, request_factory, path: str, api: bool):
        session = request_factory(basic_auth=(USERNAME, PASSWORD), api=api)
        assert _get(session, path) == 200

    def test_wrong_password_blocked(self, request_factory):
        session = request_factory(basic_auth=(USERNAME, "engage"))
        assert _get(session, PAGE) == 401

    def test_picard_logs_in(self, request_factory):
        """The login endpoint stays open, and gives picard a token."""
        session = request_factory()
        response = session.post(
            "/@login", json={"login": USERNAME, "password": PASSWORD}
        )
        assert response.status_code == 200
        token = response.json()["token"]
        session.headers["Authorization"] = f"Bearer {token}"
        assert _get(session, PAGE) == 200


@pytest.mark.portal(profiles=[VOLTO_PROFILE])
class TestRoadblockDisabled:
    @pytest.fixture(autouse=True)
    def _setup(self, committed_portal, roadblock) -> None:
        roadblock(False)

    @pytest.mark.parametrize("path,api", PATHS)
    def test_anonymous_reaches(self, request_factory, path: str, api: bool):
        session = request_factory(api=api)
        assert _get(session, path) == 200
