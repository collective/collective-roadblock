---
myst:
  html_meta:
    "description": "The environment variables that Roadblock reads in the Plone backend and the Volto server."
    "property=og:description": "The environment variables that Roadblock reads in the Plone backend and the Volto server."
    "property=og:title": "Environment variables"
    "keywords": "Plone, Volto, Roadblock, ENABLE_ROADBLOCK, ROADBLOCK_ALLOW, environment variables"
---

# Environment variables

Roadblock reads its settings from environment variables, once, when the process starts.
A change takes effect after a restart.

| Variable | Read by | Default |
| --- | --- | --- |
| `ENABLE_ROADBLOCK` | Plone backend, Volto server | `false` |
| `ROADBLOCK_ALLOW` | Plone backend | empty |

(environment-variables-enable-roadblock-label)=

## `ENABLE_ROADBLOCK`

Switches the roadblock on.

Values
:   `true`, `t`, `yes`, `y`, `on`, or `1` switch it on, in any letter case.
    Any other value, or no value, leaves it off.

Backend
:   When on, the backend refuses anonymous requests to every Plone site in the instance, except for the names in {ref}`behavior-allowed-label`.
    It logs a banner at startup.

Volto server
:   When on, the Volto server redirects anonymous page requests to the login form.
    The `enabled` Volto setting takes precedence over this variable.
    Refer to {ref}`frontend-settings-enabled-label`.

(environment-variables-roadblock-allow-label)=

## `ROADBLOCK_ALLOW`

Adds names that anonymous visitors may reach while the roadblock is on.

Values
:   Names separated by commas, spaces, or both, such as `@users,@@site-logo` or `@users @@site-logo`.
    Empty items are ignored.

Matching
:   Each name must match the first path segment under the site exactly.
    Refer to {ref}`behavior-segment-label`.

Backend only
:   The Volto server does not read this variable.
    To open Volto routes, use the `allowedSegments` Volto setting.
    Refer to {ref}`frontend-settings-allowed-segments-label`.

The names add to the default names.
You cannot remove a default name.
