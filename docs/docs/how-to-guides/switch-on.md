---
myst:
  html_meta:
    "description": "Switch the roadblock on in the backend and in the Volto server, with an environment variable."
    "property=og:description": "Switch the roadblock on in the backend and in the Volto server, with an environment variable."
    "property=og:title": "Switch the roadblock on"
    "keywords": "Plone, Volto, Roadblock, ENABLE_ROADBLOCK, environment variable, Docker"
---

# Switch the roadblock on

This guide shows you how to switch the roadblock on for a deployment.
Set the environment variable `ENABLE_ROADBLOCK` to `true` in the backend, and in the Volto server if you installed the Volto add-on.

(switch-on-backend-label)=

## Backend

Set `ENABLE_ROADBLOCK` in the environment of the Plone backend, then restart it.

```shell
ENABLE_ROADBLOCK=true make backend-start
```

The backend reads the variable once, at startup.
When the roadblock is on, it writes a banner to the log, followed by the list of paths anonymous visitors may still reach.

```text
2026-12-09 16:19:35 INFO [collective.roadblock:41][MainThread]
###############################
###############################
##     Roadblock enabled     ##
###############################
###############################
2026-12-09 16:19:35 INFO [collective.roadblock:42][MainThread] Anonymous users may reach: @identity-callback, @login, @login-providers, @site, @workflow
```

The roadblock covers every Plone site in the instance.

(switch-on-frontend-label)=

## Volto server

Set the same variable in the environment of the Volto server, then restart it.

```shell
ENABLE_ROADBLOCK=true pnpm start:prod
```

To switch the redirect on or off in the code of your project instead, set `enabled` in the Volto settings.
Refer to {ref}`frontend-settings-enabled-label`.

```{important}
The Volto server only redirects visitors to the login form.
The backend is what keeps the site closed.
Always switch the roadblock on in the backend.
```

(switch-on-compose-label)=

## Docker Compose

Set the variable on both services.

```yaml
services:
  backend:
    image: ghcr.io/my-organization/my-project-backend:latest
    environment:
      ENABLE_ROADBLOCK: "true"

  frontend:
    image: ghcr.io/my-organization/my-project-frontend:latest
    environment:
      ENABLE_ROADBLOCK: "true"
```

To control both services from one place, read the value from the environment of the deployment.

```yaml
    environment:
      ENABLE_ROADBLOCK: ${ENABLE_ROADBLOCK:-false}
```

(switch-on-off-label)=

## Switch the roadblock off

Remove `ENABLE_ROADBLOCK`, or set it to `false`, and restart the services.
No data changes when you switch the roadblock on or off.

```{seealso}
- {doc}`allow-anonymous-paths` to let anonymous visitors reach more of the site.
- {doc}`/reference/environment-variables` for the values the variables accept.
```
