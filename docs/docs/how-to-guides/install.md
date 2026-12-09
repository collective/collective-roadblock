---
myst:
  html_meta:
    "description": "Install the Roadblock add-ons in the backend and the Volto frontend of a Plone project."
    "property=og:description": "Install the Roadblock add-ons in the backend and the Volto frontend of a Plone project."
    "property=og:title": "Install Roadblock"
    "keywords": "Plone, Volto, Roadblock, install, add-on"
---

# Install Roadblock

This guide shows you how to install Roadblock in a Plone project.
Install the backend add-on first.
The Volto add-on is optional.

(install-backend-label)=

## Install the backend add-on

Add `collective.roadblock` to the dependencies of your backend package, in its {file}`pyproject.toml`.

```toml
[project]
dependencies = [
    "collective.roadblock",
]
```

Then install the dependencies of your project again.
In a project created with Cookieplone, run the following command in the {file}`backend` folder.

```shell
make install
```

Restart the backend.

Plone loads the configuration of `collective.roadblock` through `plone.autoinclude`.
The roadblock works without installing a GenericSetup profile.
To list the add-on as installed in {menuselection}`Site Setup --> Add-ons`, install its profile there.
You can also add `profile-collective.roadblock:default` to the dependencies in the {file}`metadata.xml` of your own profile.

(install-frontend-label)=

## Install the Volto add-on

Add `@plone-collective/volto-roadblock` to the dependencies of your Volto project.
In a project created with Cookieplone, run the following command in the {file}`frontend` folder.

```shell
pnpm --filter <your-project-package> add @plone-collective/volto-roadblock
```

Add the add-on to the `addons` list of your project, in its {file}`package.json` or {file}`volto.config.js`.

```js
const addons = ['@plone-collective/volto-roadblock'];
```

Restart the Volto server.

The add-on registers an Express middleware in the Volto server.
It does nothing in the browser.

(install-next-label)=

## Switch it on

Both add-ons do nothing until you switch the roadblock on.
Refer to {doc}`switch-on`.
