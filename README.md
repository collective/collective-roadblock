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
    Anonymous visitors can still reach `@site`, `@workflow`, `@login`, `@login-providers` and `@identity-callback`, so the frontend can load and let them log in, also with [`pas.plugins.identity`](https://github.com/plone/pas.plugins.identity).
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
-   [Docker](https://docs.docker.com/get-started/get-docker/) (optional)


### Installation 🔧

1.  Clone this repository, then change your working directory.

    ```shell
    git clone git@github.com:collective/collective-roadblock.git
    cd collective-roadblock
    ```

2.  Install this code base.

    ```shell
    make install
    ```


### Fire Up the Servers 🔥

1.  Create a new Plone site on your first run.

    ```shell
    make backend-create-site
    ```

2.  Start the backend at http://localhost:8080/.

    ```shell
    make backend-start
    ```

3.  In a new shell session, start the frontend at http://localhost:3000/.

    ```shell
    make frontend-start
    ```

Voila! Your Plone site should be live and kicking! 🎉

### Local Stack Deployment 📦

Deploy a local Docker Compose environment that includes the following.

- Docker images for Backend and Frontend 🖼️
- A stack with a Traefik router and a PostgreSQL database 🗃️
- Accessible at [http://collective-roadblock.localhost](http://collective-roadblock.localhost) 🌐

Run the following commands in a shell session.

```shell
make stack-create-site
make stack-start
```

And... you're all set! Your Plone site is up and running locally! 🚀

## Project structure 🏗️

This monorepo consists of the following distinct sections:

- **backend**: Houses the API and Plone installation, utilizing pip instead of buildout, and includes a policy package named collective.roadblock.
- **frontend**: Contains the React (Volto) package.
- **devops**: Encompasses Docker stack, Ansible playbooks, and cache settings.
- **docs**: Scaffold for writing documentation for your project.

### Why this structure? 🤔

- All necessary codebases to run the site are contained within the repository (excluding existing add-ons for Plone and React).
- Specific GitHub Workflows are triggered based on changes in each codebase (refer to .github/workflows).
- Simplifies the creation of Docker images for each codebase.
- Demonstrates Plone installation/setup without buildout.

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
| backend | Ruff | Python code formatting, imports sorting  | [`backend/pyproject.toml`](./backend/pyproject.toml) |
| backend | `zpretty` | XML and ZCML formatting  | -- |
| frontend | ESLint | Fixes most common frontend issues | [`frontend/.eslintrc.js`](.frontend/.eslintrc.js) |
| frontend | prettier | Format JS and Typescript code  | [`frontend/.prettierrc`](.frontend/.prettierrc) |
| frontend | Stylelint | Format Styles (css, less, sass)  | [`frontend/.stylelintrc`](.frontend/.stylelintrc) |

Formatters can also be run within the `backend` or `frontend` folders.

### Linting the codebase
or `lint`:

 ```shell
make lint
```

| Section | Tool | Description | Configuration |
| --- | --- | --- | --- |
| backend | Ruff | Checks code formatting, imports sorting  | [`backend/pyproject.toml`](./backend/pyproject.toml) |
| backend | Pyroma | Checks Python package metadata  | -- |
| backend | check-python-versions | Checks Python version information  | -- |
| backend | `zpretty` | Checks XML and ZCML formatting  | -- |
| frontend | ESLint | Checks JS / Typescript lint | [`frontend/.eslintrc.js`](.frontend/.eslintrc.js) |
| frontend | prettier | Check JS / Typescript formatting  | [`frontend/.prettierrc`](.frontend/.prettierrc) |
| frontend | Stylelint | Check Styles (css, less, sass) formatting  | [`frontend/.stylelintrc`](.frontend/.stylelintrc) |

Linters can be run individually within the `backend` or `frontend` folders.

## Internationalization 🌐

Generate translation files for Plone and Volto with ease:

```shell
make i18n
```

## Credits and acknowledgements 🙏

Generated using [Cookieplone (2.0.0b3)](https://github.com/plone/cookieplone) and [cookieplone-templates (21be72a)](https://github.com/plone/cookieplone-templates/commit/21be72a31b136cee68eb1a3879dfe590eecb1635) on 2026-12-07 16:07:42.078286. A special thanks to all contributors and supporters!
