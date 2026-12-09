# Change log

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->
## 1.0.0a1 (2026-12-09)

### collective.roadblock


#### Breaking

- Removed the `initial` profile and its example content: the demo project of the repository holds them now. @ericof [#2](https://github.com/collective/collective-roadblock/issues/2)


#### Feature

- Block anonymous access to the site when the `ENABLE_ROADBLOCK` environment variable is set, ported from next.plone.org. Extra paths can be allowed with `ROADBLOCK_ALLOW`. @ericof @fredvd 


#### Bugfix

- Let CORS preflight requests through the roadblock, so a frontend on another origin keeps working for users who are logged in. @ericof

### @plone-collective/volto-roadblock


#### Feature

- Send anonymous visitors to the login form, and back, when the `ENABLE_ROADBLOCK` environment variable is set. @fredvd 


#### Internal

- Moved the add-on to `packages/volto-roadblock`, outside the Volto app, with its own README. @ericof [#2](https://github.com/collective/collective-roadblock/issues/2)

### Project


#### Feature

- Initial release: backend and Volto add-on in one repository. @fredvd 


#### Internal

- Used the repository layout for monorepo add-ons of repoplone 2: the published packages in `packages/`, the `backend` demo project and the `volto` app as components. The demo creates the user `picard`, and the local stack uses the published images, built only when they cannot be pulled. The acceptance tests moved from Cypress to Playwright and run in CI. @ericof [#2](https://github.com/collective/collective-roadblock/issues/2)
- Published both packages from GitHub Actions with trusted publishing: the Release workflow uploads to PyPI and npm when a GitHub release is published, with no token stored in the repository. @ericof [#3](https://github.com/collective/collective-roadblock/issues/3)


#### Documentation

- Documented Roadblock for integrators: installation, switching it on, environment variables, Volto settings, and how it works. @ericof [#2](https://github.com/collective/collective-roadblock/issues/2)
