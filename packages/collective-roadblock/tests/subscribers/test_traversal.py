"""Tests for the roadblock that keeps anonymous users out of the site."""

from collections.abc import Callable
from collections.abc import Generator
from collective.roadblock import settings
from collective.roadblock.subscribers import traversal
from plone import api
from plone.app.testing import logout
from pytest_plone.fixtures.requests import RelativeSession
from zExceptions import Unauthorized

import pytest
import transaction


#: Paths, under the site, that anonymous users may reach with the roadblock
#: enabled: through the REST API, as the frontend calls them.
ALLOWED = ("@site", "@workflow", "@login", "@login-providers", "@identity-callback")

#: Headers of a browser's CORS preflight.
PREFLIGHT_HEADERS = {
    "Origin": "http://localhost:3000",
    "Access-Control-Request-Method": "GET",
}

#: Paths that anonymous users can reach while the roadblock is disabled, and
#: that it blocks, as ``(path, through the REST API)``.
BLOCKED = (
    ("", True),
    ("", False),
    ("@navigation", True),
    ("@breadcrumbs", True),
    ("@search", True),
    ("a-page", True),
    ("a-page", False),
    ("a-page/@breadcrumbs", True),
)


@pytest.fixture
def page(functional_portal) -> Generator[None]:
    """Create a published page, ``a-page``, and remove it after the test.

    :param functional_portal: The functional Plone site.
    :returns: Generator yielding nothing.
    """
    with api.env.adopt_roles(["Manager"]):
        content = api.content.create(
            container=functional_portal, type="Document", id="a-page", title="A page"
        )
        api.content.transition(content, to_state="published")
    transaction.commit()
    yield
    with api.env.adopt_roles(["Manager"]):
        api.content.delete(content)
    transaction.commit()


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


class TestRoadblockDisabled:
    """With the roadblock disabled, anonymous users reach the site."""

    @pytest.fixture(autouse=True)
    def _setup(self, roadblock, page):
        roadblock(False)

    @pytest.mark.parametrize("path,api", BLOCKED)
    def test_anonymous_reaches(self, request_factory, path: str, api: bool):
        session = request_factory(api=api)
        assert _get(session, path) == 200


class TestRoadblockEnabled:
    """With the roadblock enabled, only allow-listed paths stay open."""

    @pytest.fixture(autouse=True)
    def _setup(self, roadblock, page):
        roadblock(True)

    @pytest.mark.parametrize("path,api", BLOCKED)
    def test_anonymous_blocked(self, request_factory, path: str, api: bool):
        session = request_factory(api=api)
        assert _get(session, path) == 401

    @pytest.mark.parametrize("path", ALLOWED)
    def test_anonymous_allowed(self, request_factory, roadblock, path: str):
        """An allow-listed path answers as it does with the roadblock off."""
        session = request_factory()
        enabled = _get(session, path)
        roadblock(False)
        assert enabled == _get(session, path)
        assert enabled != 401

    def test_extra_allowed(self, request_factory, monkeypatch):
        """A segment added through ``ROADBLOCK_ALLOW`` stays open."""
        monkeypatch.setattr(
            settings, "ALLOW_LISTED", settings.ALLOW_LISTED | {"a-page"}
        )
        session = request_factory(api=True)
        assert _get(session, "a-page") == 200
        assert _get(session, "@navigation") == 401

    def test_cors_preflight(self, request_factory):
        """A CORS preflight is not refused.

        Other ``OPTIONS`` requests are covered by :class:`TestRejectAnonymous`:
        over HTTP, traversal answers them with a 404 before the roadblock runs.
        """
        session = request_factory()
        response = session.options(
            "/a-page", headers=PREFLIGHT_HEADERS, allow_redirects=False
        )
        assert response.status_code != 401

    @pytest.mark.parametrize("path,api", BLOCKED)
    def test_manager_reaches(self, request_factory, path: str, api: bool):
        session = request_factory(role="Manager", api=api)
        assert _get(session, path) == 200


class TestFirstSegment:
    """The path segment the roadblock checks."""

    @pytest.mark.parametrize(
        "suffix,expected",
        (
            ("", ""),
            ("/index_html", ""),
            ("/++api++", ""),
            ("/++api++/@site", "@site"),
            ("/++api++/a-page/@breadcrumbs", "a-page"),
            ("/a-page/index_html", "a-page"),
        ),
    )
    def test_first_segment(self, portal, http_request, suffix: str, expected: str):
        http_request["URL"] = f"{portal.absolute_url()}{suffix}"
        assert traversal.first_segment(portal, http_request) == expected


class TestRejectAnonymous:
    """The check run once traversal is over."""

    @pytest.fixture(autouse=True)
    def _setup(self, portal, http_request):
        self.portal = portal
        self.request = http_request

    def _check(self, name: str) -> None:
        self.request["URL"] = f"{self.portal.absolute_url()}/++api++/{name}"
        traversal.reject_anonymous(self.portal, self.request)

    @pytest.mark.parametrize("name", ALLOWED)
    def test_anonymous_allowed(self, name: str):
        logout()
        self._check(name)

    @pytest.mark.parametrize("name", ("@login-anything", "@site-anything", "@sit"))
    def test_allow_list_is_exact(self, name: str):
        """A name that only starts like an allow-listed one is blocked."""
        logout()
        with pytest.raises(Unauthorized):
            self._check(name)

    def test_authenticated_passes(self):
        self._check("@navigation")

    def _set_request(self, method: str, headers: dict[str, str]) -> None:
        self.request.method = method
        self.request.environ["REQUEST_METHOD"] = method
        for name, value in headers.items():
            key = "HTTP_" + name.upper().replace("-", "_")
            self.request.environ[key] = value

    def test_cors_preflight_passes(self):
        """A CORS preflight carries no credentials: it is let through."""
        logout()
        self._set_request("OPTIONS", PREFLIGHT_HEADERS)
        self._check("@navigation")

    @pytest.mark.parametrize(
        "method,headers",
        (
            ("OPTIONS", {}),
            ("OPTIONS", {"Origin": "http://localhost:3000"}),
            ("GET", PREFLIGHT_HEADERS),
        ),
    )
    def test_not_a_preflight_blocked(self, method: str, headers: dict[str, str]):
        """Only an OPTIONS request with both CORS headers is a preflight."""
        logout()
        self._set_request(method, headers)
        with pytest.raises(Unauthorized):
            self._check("@navigation")
