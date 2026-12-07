# collective.roadblock

Keep anonymous visitors out of a Plone site, switched on by an environment variable

## Features

When the `ENABLE_ROADBLOCK` environment variable is set to a true value, every anonymous request to the site gets a `401 Unauthorized`, except for `@site`, `@workflow`, `@login`, `@login-providers` and `@identity-callback`, which the frontend needs to load and let visitors log in.
Add more allowed path segments with `ROADBLOCK_ALLOW` (comma- or space-separated).

See the [repository README](https://github.com/collective/collective-roadblock#readme) for the details and for the Volto add-on that goes with it.

## Installation

Install collective.roadblock with uv.

```shell
uv add collective.roadblock
```

Switch the roadblock on in the environment of your Plone instance.

```shell
ENABLE_ROADBLOCK=true
```

## Contribute

- [Issue tracker](https://github.com/collective/collective-roadblock/issues)
- [Source code](https://github.com/collective/collective-roadblock/)

### Prerequisites ✅

-   An [operating system](https://6.docs.plone.org/install/create-project-cookieplone.html#prerequisites-for-installation) that runs all the requirements mentioned.
-   [uv](https://6.docs.plone.org/install/create-project-cookieplone.html#uv)
-   [Make](https://6.docs.plone.org/install/create-project-cookieplone.html#make)
-   [Git](https://6.docs.plone.org/install/create-project-cookieplone.html#git)
-   [Docker](https://docs.docker.com/get-started/get-docker/) (optional)

### Installation 🔧

1.  Clone this repository.

    ```shell
    git clone git@github.com:collective/collective-roadblock.git
    cd collective-roadblock/backend
    ```

2.  Install this code base.

    ```shell
    make install
    ```


### Add features using `plonecli` or `bobtemplates.plone`

This package provides markers as strings (`<!-- extra stuff goes here -->`) that are compatible with [`plonecli`](https://github.com/plone/plonecli) and [`bobtemplates.plone`](https://github.com/plone/bobtemplates.plone).
These markers act as hooks to add all kinds of features through subtemplates, including behaviors, control panels, upgrade steps, or other subtemplates from `bobtemplates.plone`.
`plonecli` is a command line client for `bobtemplates.plone`, adding autocompletion and other features.

To add a feature as a subtemplate to your package, use the following command pattern.

```shell
make add <template_name>
```

For example, you can add a content type to your package with the following command.

```shell
make add content_type
```

You can add a behavior with the following command.

```shell
make add behavior
```

```{seealso}
You can check the list of available subtemplates in the [`bobtemplates.plone` `README.md` file](https://github.com/plone/bobtemplates.plone/?tab=readme-ov-file#provided-subtemplates).
See also the documentation of [Mockup and Patternslib](https://6.docs.plone.org/classic-ui/mockup.html) for how to build the UI toolkit for Classic UI.
```

## License

The project is licensed under GPLv2.

## Credits and acknowledgements 🙏

Generated using [Cookieplone (2.0.0b3)](https://github.com/plone/cookieplone) and [cookieplone-templates (21be72a)](https://github.com/plone/cookieplone-templates/commit/21be72a31b136cee68eb1a3879dfe590eecb1635) on 2026-12-07 16:07:42.078286. A special thanks to all contributors and supporters!
