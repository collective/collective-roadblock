---
myst:
  html_meta:
    "description": "The settings of the Volto add-on of Roadblock, in config.settings.roadblock."
    "property=og:description": "The settings of the Volto add-on of Roadblock, in config.settings.roadblock."
    "property=og:title": "Volto settings"
    "keywords": "Plone, Volto, Roadblock, settings, config.settings.roadblock, Express middleware"
---

# Volto settings

The Volto add-on `@plone-collective/volto-roadblock` keeps its settings in `config.settings.roadblock`.
A project changes them in its own configuration, after the add-on is loaded.

```js
config.settings.roadblock = {
  ...config.settings.roadblock,
  loginPath: '/login',
};
```

| Setting | Type | Default |
| --- | --- | --- |
| `enabled` | `boolean` or `undefined` | `undefined` |
| `loginPath` | `string` | `'/login'` |
| `allowedSegments` | `string[]` | `['login', 'logout', 'passwordreset', 'static']` |
| `cookieName` | `string` | `'auth_token'` |

(frontend-settings-enabled-label)=

## `enabled`

Whether the redirect is on.
`true` switches it on and `false` switches it off, whatever the environment says.
`undefined` reads the `ENABLE_ROADBLOCK` environment variable of the Volto server at startup.

(frontend-settings-login-path-label)=

## `loginPath`

The path of the login form.
The Volto server redirects anonymous page requests to it, under Volto's `subpathPrefix` when the project sets one.

(frontend-settings-allowed-segments-label)=

## `allowedSegments`

Path segments of the Volto routes that anonymous visitors may open without a redirect.
A path is allowed when any of its segments is in the list.
`/login`, `/en/login`, and `/passwordreset/<token>` match the defaults.

(frontend-settings-cookie-name-label)=

## `cookieName`

The name of the cookie that holds the authentication token.
A request whose cookie holds a token that has not expired passes without a redirect.
The Volto server reads the expiry date of the token.
It does not check the signature: the backend checks it on every request.

(frontend-settings-middleware-label)=

## Express middleware

The add-on adds an Express middleware with the `id` `roadblock` at the start of `config.settings.expressMiddleware`.
It runs only in the Volto server.
