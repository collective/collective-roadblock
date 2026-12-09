"""Helpers to read the add-on's settings from the environment."""

from collections.abc import Iterable


truthy = frozenset(("t", "true", "y", "yes", "on", "1"))


def asbool(s: str | bool | None) -> bool:
    """Return whether ``s`` is a truthy value.

    :param s: A boolean, or a string such as ``"true"``, ``"on"`` or ``"1"``.
    :returns: ``True`` for a truthy string or ``True``; ``False`` otherwise.
    """
    if s is None:
        return False
    if isinstance(s, bool):
        return s
    return str(s).strip().lower() in truthy


def aslist(s: str | None) -> Iterable[str]:
    """Split a comma- or whitespace-separated string into its items.

    :param s: The string, such as ``"@users, @@site-logo"``.
    :returns: The non-empty items.
    """
    if not s:
        return ()
    return tuple(item for item in s.replace(",", " ").split() if item)
