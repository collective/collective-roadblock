"""Block anonymous access to the site when the roadblock is enabled."""

from collective.roadblock import logger
from collective.roadblock import settings
from plone import api
from Products.CMFPlone.Portal import PloneSite
from zExceptions import Unauthorized
from zope.traversing.interfaces import IBeforeTraverseEvent
from ZPublisher.HTTPRequest import HTTPRequest


#: Path segments that do not name an item: the REST API traverser and the
#: default view.
IGNORED_SEGMENTS = frozenset(("++api++", "index_html"))


def roadblock(obj: PloneSite, event: IBeforeTraverseEvent) -> None:
    """Check the request once traversal is over, if the roadblock is enabled.

    The event also fires outside publishing (test layers and scripts notify
    it on their own request), where there is no traversal to hook into.

    :param obj: The Plone site being traversed.
    :param event: The before-traverse event.
    """
    if not settings.ENABLED:
        return
    request: HTTPRequest = event.request
    try:
        request.post_traverse(reject_anonymous, (obj, request))
    except RuntimeError:
        # Not inside publishing traversal: nothing is being published.
        return


def first_segment(portal: PloneSite, request: HTTPRequest) -> str:
    """Return the first path segment, under the site, of the published object.

    :param portal: The Plone site.
    :param request: The current request.
    :returns: The segment, or an empty string for the site itself.
    """
    portal_path = portal.getPhysicalPath()
    physical_path = request.physicalPathFromURL(request["URL"])
    names = [
        name
        for name in physical_path[len(portal_path) :]
        if name not in IGNORED_SEGMENTS
    ]
    return names[0] if names else ""


def is_cors_preflight(request: HTTPRequest) -> bool:
    """Return whether the request is a CORS preflight.

    Browsers send the preflight of a cross-origin request without
    credentials, even for a user who is logged in. Refusing it makes the
    browser drop the request it announces.

    :param request: The current request.
    :returns: ``True`` for an ``OPTIONS`` request with the CORS headers.
    """
    return (
        request.method == "OPTIONS"
        and bool(request.getHeader("Origin"))
        and bool(request.getHeader("Access-Control-Request-Method"))
    )


def reject_anonymous(portal: PloneSite, request: HTTPRequest) -> None:
    """Refuse the request if it comes from an anonymous user.

    CORS preflights pass: they carry no credentials and return no content.

    :param portal: The Plone site.
    :param request: The current request.
    :raises Unauthorized: The user is anonymous and the path is not allowed.
    """
    if not api.user.is_anonymous():
        return
    if is_cors_preflight(request):
        return
    segment = first_segment(portal, request)
    if segment in settings.ALLOW_LISTED:
        return
    logger.debug("Anonymous access to %s blocked", request["URL"])
    raise Unauthorized("Anonymous rejected")
