---
myst:
  html_meta:
    "description": "Roadblock keeps anonymous visitors out of a Plone site, switched on by an environment variable."
    "property=og:description": "Roadblock keeps anonymous visitors out of a Plone site, switched on by an environment variable."
    "property=og:title": "Roadblock"
    "keywords": "Plone, Volto, add-on, Roadblock, anonymous, staging, environment variable"
---

# Roadblock

Roadblock keeps anonymous visitors out of a Plone site, switched on by an environment variable.
It is meant for sites that must be online but not public yet.
Examples are a new site under construction, a staging copy, or a preproduction stack for testers.

When the roadblock is on, the site refuses every request from visitors who are not logged in.
The REST API answers `401 Unauthorized`.
Other pages send the visitor to the login form.
The few endpoints a frontend needs to show its login form stay open.
Users who log in, with any account Plone knows, use the site as usual.
The roadblock is off until you set `ENABLE_ROADBLOCK`.
The same container image can run with and without it.

Roadblock has two packages:

`collective.roadblock`
:   The Plone add-on that keeps the site closed.
    Install it in the backend.

`@plone-collective/volto-roadblock`
:   The Volto add-on that sends anonymous visitors to the login form, and back to the page they asked for once they log in.
    It is optional.
    The backend enforces the roadblock on its own.

Roadblock supports Plone 6.1 and 6.2, with Volto 19.

(index-start-label)=

## Where to start

- To see the roadblock at work before you install it, follow the tutorial {doc}`tutorials/try-the-demo`.
- To add Roadblock to your project, read {doc}`how-to-guides/install`, then {doc}`how-to-guides/switch-on`.
- To look up an environment variable or a setting, go to {doc}`reference/index`.
- To understand how the roadblock decides who gets in, read {doc}`concepts/how-it-works`.

```{toctree}
:caption: Tutorials
:maxdepth: 2
:hidden: true

tutorials/index
```

```{toctree}
:caption: How-to guides
:maxdepth: 2
:hidden: true

how-to-guides/index
```

```{toctree}
:caption: Reference
:maxdepth: 2
:hidden: true

reference/index
```

```{toctree}
:caption: Concepts
:maxdepth: 2
:hidden: true

concepts/index
```

```{toctree}
:caption: Appendices
:maxdepth: 2
:hidden: true

contributing
glossary
genindex
```
