# Changelog

<!-- You should *NOT* be adding new change log entries to this file.
     You should create a file in the news directory instead.
     For helpful instructions, please see:
     https://6.docs.plone.org/contributing/index.html#contributing-change-log-label
-->

<!-- towncrier release notes start -->

## 1.0.0-alpha.1 (2026-12-09)


### Feature

- Send anonymous visitors to the login form, and back, when the `ENABLE_ROADBLOCK` environment variable is set. @fredvd 


### Internal

- Moved the add-on to `packages/volto-roadblock`, outside the Volto app, with its own README. @ericof [#2](https://github.com/collective/collective-roadblock/issues/2)
