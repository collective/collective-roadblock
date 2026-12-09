from . import PAGE
from . import PASSWORD
from . import USERNAME
from . import VOLTO_PROFILE
from plone import api

import pytest


@pytest.mark.portal(profiles=[VOLTO_PROFILE])
class TestVoltoProfile:
    @pytest.fixture(autouse=True)
    def _setup(self, portal) -> None:
        self.portal = portal

    def test_profile_version(self, profile_last_version):
        """The volto profile is installed."""
        assert profile_last_version(VOLTO_PROFILE) == "1000"

    def test_site_title(self):
        """The site root data is imported with the example content."""
        assert self.portal.title == "Roadblock"

    def test_example_content(self):
        """The example content is imported."""
        content = self.portal[PAGE]
        assert content.portal_type == "Document"
        assert api.content.get_state(content) == "published"


@pytest.mark.portal(profiles=[VOLTO_PROFILE])
class TestVoltoProfileUser:
    @pytest.fixture(autouse=True)
    def _setup(self, portal) -> None:
        self.portal = portal
        self.user = api.user.get(username=USERNAME)

    def test_user_created(self):
        """The volto profile creates the user picard."""
        assert self.user is not None

    @pytest.mark.parametrize(
        "name,expected",
        [
            ("fullname", "Jean-Luc Picard"),
            ("email", "picard@example.com"),
        ],
    )
    def test_user_properties(self, name: str, expected: str):
        assert self.user.getProperty(name) == expected

    def test_user_roles(self):
        """picard is a plain member: the roadblock lets in any known user."""
        roles = api.user.get_roles(user=self.user)
        assert "Member" in roles
        assert "Manager" not in roles

    def test_user_password(self):
        """picard logs in with the password from principals.json."""
        acl_users = api.portal.get_tool("acl_users")
        assert acl_users.authenticate(USERNAME, PASSWORD, self.portal.REQUEST)
