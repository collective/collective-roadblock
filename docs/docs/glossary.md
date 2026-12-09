---
myst:
  html_meta:
    "description": "Terms used in the Roadblock documentation."
    "property=og:description": "Terms used in the Roadblock documentation."
    "property=og:title": "Glossary"
    "keywords": "Plone, Volto, Roadblock, glossary, term, definition"
---

(glossary-label)=

# Glossary

```{glossary}
:sorted: true

Plone
    [Plone](https://plone.org/) is an open source content management system.

Volto
    [Volto](https://github.com/plone/volto) is the React frontend of Plone.

add-on
    An add-on extends Plone.
    A backend add-on is a Python package, and a Volto add-on is a JavaScript package.

roadblock
    The check that refuses requests from anonymous visitors to a Plone site, while `ENABLE_ROADBLOCK` is on.

allowed names
    The first path segments under the site that anonymous visitors may reach while the roadblock is on.

CORS preflight
    The `OPTIONS` request that a browser sends, without credentials, before a cross-origin request.

Markedly Structured Text
MyST
    [Markedly Structured Text (MyST)](https://myst-parser.readthedocs.io/en/latest/) is the flavor of Markdown this documentation is written in.
```
