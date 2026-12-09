---
myst:
  html_meta:
    "description": "Let anonymous visitors reach more paths of a Plone site while the roadblock is on."
    "property=og:description": "Let anonymous visitors reach more paths of a Plone site while the roadblock is on."
    "property=og:title": "Let anonymous visitors reach more paths"
    "keywords": "Plone, Volto, Roadblock, ROADBLOCK_ALLOW, allow list, password reset, acceptance tests"
---

# Let anonymous visitors reach more paths

This guide shows you how to open more paths of the site to anonymous visitors while the roadblock is on.
The backend reads them from the environment variable `ROADBLOCK_ALLOW`.

(allow-anonymous-paths-backend-label)=

## Add paths in the backend

Set `ROADBLOCK_ALLOW` to the names you want to open, separated by commas or spaces.
Each name is the first path segment under the site, such as `@users` for `/@users/picard/reset-password`.
Then restart the backend.

```shell
ENABLE_ROADBLOCK=true ROADBLOCK_ALLOW="@users,@@site-logo" make backend-start
```

The names add to the ones that are always open.
The backend log lists them all at startup.

The roadblock compares names exactly.
`@users` opens `/@users/picard/reset-password`.
It does not open `/@users-anything`.

```{warning}
An open name opens everything under it.
`ROADBLOCK_ALLOW=news` opens the `news` folder and every item in it to anonymous visitors.
```

(allow-anonymous-paths-examples-label)=

## Common cases

Password reset
:   Volto sends the reset request to `@users`.
    Add `@users`.

Site logo on the login page
:   Volto loads the site logo from `@@site-logo`.
    Add `@@site-logo`.

Acceptance tests
:   Acceptance tests, with Playwright or Cypress, reset the test database through the `RobotRemote` endpoint of the acceptance backend, as an anonymous user.
    Add `RobotRemote` to the environment of the acceptance backend.

(allow-anonymous-paths-frontend-label)=

## Add routes in the Volto server

If you installed the Volto add-on, it sends anonymous visitors to the login form for every page but a few routes.
To let anonymous visitors open more Volto routes without a redirect, add their path segments to `allowedSegments` in your project's configuration.

```js
config.settings.roadblock = {
  ...config.settings.roadblock,
  allowedSegments: [...config.settings.roadblock.allowedSegments, 'register'],
};
```

A route that the Volto server lets through still needs the backend to answer its requests.
Open the matching names in the backend too.

```{seealso}
- {ref}`environment-variables-roadblock-allow-label` for the format of `ROADBLOCK_ALLOW`.
- {ref}`behavior-allowed-label` for the names that are always open.
```
