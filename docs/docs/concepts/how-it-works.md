---
myst:
  html_meta:
    "description": "How Roadblock closes a Plone site to anonymous visitors with one traversal subscriber, and why the check waits for authentication."
    "property=og:description": "How Roadblock closes a Plone site to anonymous visitors with one traversal subscriber, and why the check waits for authentication."
    "property=og:title": "How the roadblock works"
    "keywords": "Plone, Zope, Volto, Roadblock, IBeforeTraverseEvent, post_traverse, traversal, authentication"
---

# How the roadblock works

Roadblock closes a Plone site to anonymous visitors from inside Plone.
This page explains where the check runs, why it waits for authentication, and what the Volto add-on adds.

(how-it-works-why-label)=

## Why not a password on the proxy

A common way to hide a staging site is HTTP basic authentication on the proxy in front of it.
It works, but it is a second login that knows nothing about Plone.
The people who test the site already have a Plone account.
The proxy cannot see that account.
Everyone ends up sharing one more password.

Roadblock asks a simpler question: does Plone know who you are?
If it does, you come in.
If it does not, you stop.
The answer is the same for every path under the site, with or without `++api++`.
It comes from the same users, groups, and login services the site already has.

(how-it-works-hook-label)=

## The hook

Zope publishes events for many moments in the life of a request and of the content.
Roadblock listens to one of them, `IBeforeTraverseEvent`.
Zope fires it when the publisher is about to traverse into a site, and the Plone site root is one.

Roadblock registers its subscriber for the site root only.
It runs once per request.
It does not run again for each segment of the path.
Paths outside the Plone site, such as the Zope root, never reach it.

(how-it-works-timing-label)=

## Why the check waits

The obvious version of the check asks, in the subscriber, whether the user is anonymous.
It does not work.
The event fires during traversal, and Zope authenticates the user after traversal.
At that moment, every visitor looks anonymous.

The subscriber therefore does not decide.
It registers a callback with `request.post_traverse`, and the publisher runs the callback once traversal and authentication are done.
The callback sees the real user.
It lets in anyone who is logged in, and raises `Unauthorized` for an anonymous visitor.
Under `++api++`, Zope turns that into a `401` response, in JSON.
For other requests, the login challenge of Plone answers instead, and sends the visitor to its login form.

A side effect of this order is that a name that does not exist answers with a `404`.
Traversal fails before the callback runs.

The event also fires outside of publishing, for example in test layers and scripts.
There, `post_traverse` refuses the callback, and Roadblock does nothing: no request is being published.

(how-it-works-doors-label)=

## The doors

A wall with no door is of no use.
An anonymous visitor must still be able to load the frontend and log in.
Roadblock lets a short list of names through: what Volto needs for its login form, and the login services of `pas.plugins.identity`.

The check looks at the first segment of the path under the site.
Three details make it work for Volto:

- Volto calls the backend through `++api++`.
  The first segment would always be `++api++`.
  Roadblock skips it.
- The site root has no segment at all.
  Roadblock treats it as an empty name, which is never on the list.
- Names match exactly.
  With a prefix match, `@login` would also open `@login-anything`.

Roadblock reads the physical path of the request.
Behind a proxy that rewrites the URL for a virtual host, the check behaves the same.

A browser that calls the backend from another origin sends a CORS preflight before the real request.
The preflight never carries credentials, even for a user who is logged in.
Roadblock lets preflights through.
Without that, the browser would drop the real request of every logged-in user.

(how-it-works-switch-label)=

## The switch

The roadblock is off until the environment variable `ENABLE_ROADBLOCK` switches it on.
The backend reads it once, at startup, into a module setting.
The subscriber reads that setting on every request.
Tests can then switch the roadblock on and off.

An environment variable keeps the decision out of the database and out of the image.
The same image runs a closed preproduction stack and an open production site.
Switching the roadblock off leaves no trace in the site.

(how-it-works-frontend-label)=

## The Volto add-on

The backend alone keeps the site closed.
A visitor who opens a page in Volto would then see Volto's "Unauthorized" page, with no obvious way in.

The Volto add-on runs in the Volto server.
It sends anonymous page requests to the login form, and keeps the page they asked for in `return_url`.
After the login, Volto takes the visitor back to that page.
It looks only at browser page requests.
Images, files, and API calls go on to the backend, which answers them.

The add-on is a convenience.
It reads the expiry date of the authentication cookie, but not its signature.
A forged cookie gets past the redirect, and then the backend refuses every request it makes.

```{seealso}
Érico Andrei, [Using IBeforeTraverseEvent as a roadblock](https://ericof.com/en/posts/2026/using-ibeforetraverseevent-as-a-roadblock), the blog post that tells how this add-on came to be.
```
