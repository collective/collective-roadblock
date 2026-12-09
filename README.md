# Roadblock 🚀

[![Built with Cookieplone](https://img.shields.io/badge/built%20with-Cookieplone-0083be.svg?logo=cookiecutter)](https://github.com/plone/cookieplone-templates/)
[![Black code style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![CI](https://github.com/collective/collective-roadblock/actions/workflows/main.yml/badge.svg)](https://github.com/collective/collective-roadblock/actions/workflows/main.yml)

Keep anonymous visitors out of a Plone site, switched on by an environment variable

## What it does 🚧

Roadblock keeps anonymous visitors out of a Plone site, for example while a new site is being built or a staging copy is online. It is off until you switch it on with an environment variable, so the same image can run with and without it.

It has two parts, which you can use together or on their own:

-   **`collective.roadblock`** (backend) is what keeps the site closed.
    When the roadblock is on, every anonymous request gets a `401 Unauthorized`, whether it goes through the REST API (`++api++`) or not.
    Anonymous visitors can still reach `@site`, `@workflow`, `@login`, `@login-providers` and `@identity-callback`, so the frontend can load and let them log in, also with [`pas.plugins.identity`](https://github.com/collective/pas-plugins-identity).
    Logged-in users are not affected.
-   **`@plone-collective/volto-roadblock`** (frontend) is a convenience.
    Volto's server sends anonymous visitors who open a page to the login form, with `return_url` set, so that they get back to the page once they log in, instead of seeing Volto's "Unauthorized" page.
    It only redirects browser page requests (`Accept: text/html`) and leaves images, files and API calls to the backend.

## Configuration ⚙️

### Backend

| Environment variable | Default | Meaning |
| --- | --- | --- |
| `ENABLE_ROADBLOCK` | `false` | Set to `true`, `yes`, `on` or `1` to keep anonymous visitors out of every Plone site in the instance. |
| `ROADBLOCK_ALLOW` | *(empty)* | Extra first path segments under the site that anonymous visitors may reach, separated by commas or spaces, for example `@users,@@site-logo` to allow password reset requests and the site logo. |

The backend reads both variables once at startup and logs a banner when the roadblock is on.
The package is included automatically through `plone.autoinclude`: you do not need to install a GenericSetup profile for the roadblock to work.

### Frontend

The Volto server reads the same `ENABLE_ROADBLOCK` variable at startup, so you can set it on both containers.
Projects can change the defaults in their configuration:

```js
config.settings.roadblock = {
  ...config.settings.roadblock,
  enabled: true, // undefined (default): read ENABLE_ROADBLOCK
  loginPath: '/login',
  allowedSegments: ['login', 'logout', 'passwordreset', 'static'],
  cookieName: 'auth_token',
};
```

The redirect only improves what visitors see: the backend is what enforces the roadblock, so always switch it on there.

## Credits 🙏

Érico Andrei ([@ericof](https://github.com/ericof)) is the initial author, and wrote the backend code for [next.plone.org](https://github.com/plone/next-plone-org) ([#72](https://github.com/plone/next-plone-org/issues/72)).

## Quick Start 🏁

### Prerequisites ✅

-   An [operating system](https://6.docs.plone.org/install/create-project-cookieplone.html#prerequisites-for-installation) that runs all the requirements mentioned.
-   [uv](https://6.docs.plone.org/install/create-project-cookieplone.html#uv)
-   [nvm](https://6.docs.plone.org/install/create-project-cookieplone.html#nvm)
-   [Node.js and pnpm](https://6.docs.plone.org/install/create-project.html#node-js) 24
-   [Make](https://6.docs.plone.org/install/create-project-cookieplone.html#make)
-   [Git](https://6.docs.plone.org/install/create-project-cookieplone.html#git)
-   [Docker](https://docs.docker.com/get-docker/) (optional)


### Installation 🔧

1.  Clone this repository, then change your working directory.

    ```shell
    git clone git@github.com:collective/collective-roadblock.git
    cd collective-roadblock
    ```

2.  Install this code base.
    The backend installation also creates the Plone site `volto`, with the demo content and the user `picard` (password `makeitso`).

    ```shell
    make install
    ```


### Fire Up the Servers 🔥

1.  Start the backend at http://localhost:8080/.

    ```shell
    make backend-start
    ```

2.  In a new shell session, start the Volto frontend at http://localhost:3000/.

    ```shell
    make volto-start
    ```

The roadblock is off.
Start both servers with `ENABLE_ROADBLOCK=true` to switch it on.

### Local Stack Deployment 📦

Deploy a local Docker Compose environment that includes the following.

- The backend and Volto images: the published ones, or built from this checkout when they cannot be pulled 🖼️
- A stack with a Traefik router and a ZEO database 🗃️
- The roadblock on: log in as `picard`, password `makeitso` 🚧
- Accessible at [http://collective-roadblock.localhost](http://collective-roadblock.localhost) 🌐

Run the following commands in a shell session.

```shell
make stack-create-site
make stack-start
```

To build the images from this checkout, run `make stack-build` first.

## Project structure 🏗️

This monorepo holds the two published packages and the projects that develop them.
`repository.toml` describes it for [repoplone](https://pypi.org/project/RepoPlone/).

- **packages/collective-roadblock**: the Plone add-on `collective.roadblock`, published to PyPI.
- **packages/volto-roadblock**: the Volto add-on `@plone-collective/volto-roadblock`, published to npm.
- **backend**: `demo`, the Plone project to develop and try `collective.roadblock`.
- **volto**: the Volto project to develop and try `@plone-collective/volto-roadblock`.
- **docs**: the documentation.

## Code quality assurance 🧐

To check your code against quality standards, run the following shell command.

```shell
make check
```

### Format the codebase

To format and rewrite the code base, ensuring it adheres to quality standards, run the following shell command.

```shell
make format
```

| Section | Tool | Description | Configuration |
| --- | --- | --- | --- |
| backend | Ruff | Python code formatting, imports sorting  | [`packages/collective-roadblock/pyproject.toml`](./packages/collective-roadblock/pyproject.toml), [`backend/pyproject.toml`](./backend/pyproject.toml) |
| backend | `zpretty` | XML and ZCML formatting  | -- |
| volto | ESLint | Fixes most common frontend issues | [`volto/.eslintrc.js`](./volto/.eslintrc.js) |
| volto | prettier | Format JS and Typescript code  | [`.prettierrc`](./.prettierrc) |
| volto | Stylelint | Format Styles (css, less, sass)  | [`volto/.stylelintrc`](./volto/.stylelintrc) |

Formatters can also be run within the `backend` or `volto` folders.

### Linting the codebase
or `lint`:

 ```shell
make lint
```

| Section | Tool | Description | Configuration |
| --- | --- | --- | --- |
| backend | Ruff | Checks code formatting, imports sorting  | [`packages/collective-roadblock/pyproject.toml`](./packages/collective-roadblock/pyproject.toml), [`backend/pyproject.toml`](./backend/pyproject.toml) |
| backend | Pyroma | Checks Python package metadata  | -- |
| backend | check-python-versions | Checks Python version information  | -- |
| backend | `zpretty` | Checks XML and ZCML formatting  | -- |
| volto | ESLint | Checks JS / Typescript lint | [`volto/.eslintrc.js`](./volto/.eslintrc.js) |
| volto | prettier | Check JS / Typescript formatting  | [`.prettierrc`](./.prettierrc) |
| volto | Stylelint | Check Styles (css, less, sass) formatting  | [`volto/.stylelintrc`](./volto/.stylelintrc) |

Linters can be run individually within the `backend` or `volto` folders.

## Internationalization 🌐

Generate translation files for Plone and Volto with ease:

```shell
make i18n
```

## Credits and acknowledgements 🙏

Generated using [Cookieplone (2.0.0b3)](https://github.com/plone/cookieplone) and [cookieplone-templates (21be72a)](https://github.com/plone/cookieplone-templates/commit/21be72a31b136cee68eb1a3879dfe590eecb1635) on 2026-12-07 16:07:42.078286. A special thanks to all contributors and supporters!
