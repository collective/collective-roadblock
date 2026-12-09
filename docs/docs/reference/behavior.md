---
myst:
  html_meta:
    "description": "Which requests the roadblock lets through and how the backend and the Volto server answer the others."
    "property=og:description": "Which requests the roadblock lets through and how the backend and the Volto server answer the others."
    "property=og:title": "Requests and responses"
    "keywords": "Plone, Volto, Roadblock, 401, allow list, CORS, redirect"
---

# Requests and responses

This page lists which requests pass the roadblock and what the others receive, while the roadblock is on.
With the roadblock off, nothing changes for any request.

(behavior-backend-label)=

## Backend

The backend checks every request to a Plone site, after Zope has authenticated the user.

| Request | Response |
| --- | --- |
| From a logged-in user | Passes. |
| Anonymous, first segment in the allowed names | Passes. |
| Anonymous, CORS preflight | Passes. |
| Anonymous, any other path in the site, including the site root | Refused. See {ref}`behavior-refused-label`. |
| Anonymous, a name that does not exist in the site | `404 Not Found`. Traversal fails before the roadblock runs. |
| Outside any Plone site, such as the Zope root | Passes. The roadblock does not apply. |

(behavior-refused-label)=

## Refused requests

A refused request never reaches the content.
The response depends on the kind of request.

| Request | Response |
| --- | --- |
| Under `++api++`, or with `Accept: application/json` | `401 Unauthorized`, with a JSON body. |
| Any other request | The login challenge of Plone answers, usually with a `302 Found` to `acl_users/credentials_cookie_auth/require_login`, with the path in `came_from`. |

The roadblock itself sends no redirect.

(behavior-allowed-label)=

## Allowed names

Anonymous visitors may always reach these names.
They are what a frontend needs to load and to log a visitor in, including the login services of [pas.plugins.identity](https://github.com/collective/pas-plugins-identity).

- `@site`
- `@workflow`
- `@login`
- `@login-providers`
- `@identity-callback`

`ROADBLOCK_ALLOW` adds more names.
Refer to {ref}`environment-variables-roadblock-allow-label`.

(behavior-segment-label)=

## First segment

The backend compares the first segment of the path under the site with the allowed names.
It reads the physical path of the request.
A virtual host rewrite does not change the result.
It skips `++api++` and `index_html`.
The comparison is exact.

| Path under the site | First segment |
| --- | --- |
| (the site root) | empty, never allowed |
| `/index_html` | empty, never allowed |
| `/++api++/@site` | `@site` |
| `/++api++/news/@breadcrumbs` | `news` |
| `/news/index_html` | `news` |

(behavior-preflight-label)=

## CORS preflight

A CORS preflight is an `OPTIONS` request with both an `Origin` and an `Access-Control-Request-Method` header.
Browsers send it without credentials before a cross-origin request.
The backend lets it pass.
Any other anonymous `OPTIONS` request does not pass.

(behavior-frontend-label)=

## Volto server

The Volto server redirects a request to the login form when all of these are true:

- The method is `GET` or `HEAD`.
- The `Accept` header contains `text/html`.
- No segment of the path is in `allowedSegments`.
- The request has no authentication cookie holding a token that has not expired.

The redirect is a `302 Found` to the login form, with the path and query of the request in `return_url`.
A request for `/` goes to the login form without `return_url`.
Volto takes the visitor back to `return_url` after the login.

The Volto server lets every other request through, including images, files, and API calls.
The backend answers them.
