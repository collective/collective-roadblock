from collective.roadblock import PACKAGE_NAME

import pytest


class TestSetupInstall:
    def test_addon_installed(self, installer):
        """Test if collective.roadblock is installed."""
        assert installer.is_product_installed(PACKAGE_NAME) is True

    def test_browserlayer(self, browser_layers):
        """Test that IBrowserLayer is registered."""
        from collective.roadblock.interfaces import IBrowserLayer

        assert IBrowserLayer in browser_layers

    def test_latest_version(self, profile_last_version):
        """Test latest version of default profile."""
        assert profile_last_version(f"{PACKAGE_NAME}:default") == "1000"

    @pytest.mark.parametrize(
        "name,registered",
        [
            ("default", True),
            ("uninstall", True),
            ("initial", False),
        ],
    )
    def test_profile_registered(self, setup_tool, name: str, registered: bool):
        """The add-on ships no example content: it has no ``initial`` profile."""
        profile_ids = {info["id"] for info in setup_tool.listProfileInfo()}
        assert (f"{PACKAGE_NAME}:{name}" in profile_ids) is registered
