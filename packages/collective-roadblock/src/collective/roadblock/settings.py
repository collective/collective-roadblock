"""Settings of the roadblock, read from the environment once at startup.

``ENABLE_ROADBLOCK``
    Set it to a true value (``true``, ``yes``, ``on``, ``1``) to keep
    anonymous visitors out of every Plone site in the instance.

``ROADBLOCK_ALLOW``
    Extra first path segments, under the site, that anonymous visitors may
    still reach, separated by commas or spaces. They are added to
    :data:`DEFAULT_ALLOW_LISTED`.
"""

from collective.roadblock import logger
from collective.roadblock.utils import asbool
from collective.roadblock.utils import aslist

import os


#: First path segments, under the site, that anonymous users may always reach:
#: what the frontend needs to load and to let a visitor log in, including the
#: federated login services of pas.plugins.identity (``@login-providers`` and
#: ``@identity-callback``).
DEFAULT_ALLOW_LISTED = frozenset((
    "@site",
    "@workflow",
    "@login",
    "@login-providers",
    "@identity-callback",
))

ENABLED: bool = asbool(os.getenv("ENABLE_ROADBLOCK", "false"))

ALLOW_LISTED: frozenset[str] = DEFAULT_ALLOW_LISTED | frozenset(
    aslist(os.getenv("ROADBLOCK_ALLOW"))
)

if ENABLED:
    core_msg = "##     Roadblock enabled     ##"
    borders = "#" * len(core_msg)
    logger.info(f"\n{borders}\n{borders}\n{core_msg}\n{borders}\n{borders}")
    logger.info("Anonymous users may reach: %s", ", ".join(sorted(ALLOW_LISTED)))
