# Roadblock (@plone-collective/volto-roadblock)

Keep anonymous visitors out of a Plone site, switched on by an environment variable

[![npm](https://img.shields.io/npm/v/@plone-collective/volto-roadblock)](https://www.npmjs.com/package/@plone-collective/volto-roadblock)
[![CI](https://github.com/collective/collective-roadblock/actions/workflows/main.yml/badge.svg)](https://github.com/collective/collective-roadblock/actions/workflows/main.yml)


## Features

When the `ENABLE_ROADBLOCK` environment variable of the Volto server is set to a true value, anonymous visitors who open a page are sent to the login form, and back to the page once they log in.
Pair it with the [`collective.roadblock`](https://pypi.org/project/collective.roadblock/) backend add-on, which is what actually keeps them out.

- Only browser page requests (`Accept: text/html`) are redirected. Images, files, and API calls go on to the backend.
- The login form, logout, and password reset routes stay open.
- A visitor with an authentication cookie that has not expired is not redirected.

## Installation

Add `@plone-collective/volto-roadblock` to the dependencies of your Volto project, in its `package.json`.

```json
"dependencies": {
    "@plone-collective/volto-roadblock": "*"
}
```

Add it to the add-ons of your project, in `volto.config.js`.

```javascript
const addons = ['@plone-collective/volto-roadblock'];
```

Then start the Volto server with the roadblock on.

```shell
ENABLE_ROADBLOCK=true pnpm start:prod
```

## Settings

The add-on keeps its settings in `config.settings.roadblock`.
Projects can change them after the add-on is loaded.

```javascript
config.settings.roadblock = {
  ...config.settings.roadblock,
  enabled: true, // undefined (default): read ENABLE_ROADBLOCK
  loginPath: '/login',
  allowedSegments: ['login', 'logout', 'passwordreset', 'static'],
  cookieName: 'auth_token',
};
```

The [documentation](https://github.com/collective/collective-roadblock/tree/main/docs/docs) describes every setting and how the roadblock works.

## Development

This add-on is developed in the [collective-roadblock](https://github.com/collective/collective-roadblock) repository, next to the backend add-on.
Its [contributing guide](https://github.com/collective/collective-roadblock/blob/main/docs/docs/contributing.md) explains how to install, run, and test it.

## License

The project is licensed under the MIT license.
