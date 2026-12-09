# Changelog

<!--
   You should *NOT* be adding new change log entries to this file.
   You should create a file in the news directory instead.
   For helpful instructions, please see:
   https://github.com/plone/plone.releaser/blob/master/ADD-A-NEWS-ITEM.rst
-->

<!-- towncrier release notes start -->

## 1.0.0a1 (2026-12-09)


### Breaking

- Removed the `initial` profile and its example content: the demo project of the repository holds them now. @ericof [#2](https://github.com/collective/collective-roadblock/issues/2)


### Feature

- Block anonymous access to the site when the `ENABLE_ROADBLOCK` environment variable is set, ported from next.plone.org. Extra paths can be allowed with `ROADBLOCK_ALLOW`. @ericof @fredvd 


### Bugfix

- Let CORS preflight requests through the roadblock, so a frontend on another origin keeps working for users who are logged in. @ericof
