---
myst:
  html_meta:
    "description": "Run the Roadblock demo site with Docker, meet the roadblock as an anonymous visitor, and log in past it."
    "property=og:description": "Run the Roadblock demo site with Docker, meet the roadblock as an anonymous visitor, and log in past it."
    "property=og:title": "Try the demo site"
    "keywords": "Plone, Volto, Roadblock, tutorial, demo, Docker"
---

# Try the demo site

In this tutorial, we will run the Roadblock demo site on your computer and visit it as an anonymous visitor.
We will then log in as the demo user `picard` and reach the site.
At the end, we will switch the roadblock off and see the site open to everyone.

(try-the-demo-prerequisites-label)=

## Prerequisites

You need:

- [Docker](https://docs.docker.com/get-docker/), with Docker Compose.
- [Git](https://git-scm.com/).
- [Make](https://www.gnu.org/software/make/).
- [uv](https://docs.astral.sh/uv/), to read the settings of the repository.
- Port 80 free on your computer.

(try-the-demo-get-label)=

## Get the code

Clone the repository, and change into its folder.

```shell
git clone https://github.com/collective/collective-roadblock.git
cd collective-roadblock
```

(try-the-demo-create-label)=

## Create the site

Create the Plone site of the demo.

```shell
make stack-create-site
```

The first run downloads the container images, or builds them from the code when they cannot be downloaded.
This can take a few minutes.

The command creates a Plone site with some example content.
It also creates the user `picard`, with the password `makeitso`.

(try-the-demo-start-label)=

## Start the stack

Start the demo stack.

```shell
make stack-start
```

The stack runs a Plone backend, a Volto frontend, and a Traefik proxy.
The roadblock is on in both the backend and the frontend.

(try-the-demo-visit-label)=

## Visit the site as an anonymous visitor

Open `http://collective-roadblock.localhost` in your browser.

Notice that you do not see the home page.
Volto sends you to the login form, at `/login`.

Now ask the backend directly for the home page, as an anonymous visitor.

```shell
curl -i http://collective-roadblock.localhost/++api++/
```

The backend answers with `HTTP/1.1 401 Unauthorized`.
The roadblock is closed.

(try-the-demo-login-label)=

## Log in

In the login form, enter `picard` as the login name and `makeitso` as the password.
Then select {guilabel}`Login`.

You should now see the home page of the demo site, titled Roadblock.

`picard` is a plain member of the site.
The roadblock lets in any user who is logged in.

Ask the backend for the home page again, this time as `picard`.

```shell
curl -i -u picard:makeitso http://collective-roadblock.localhost/++api++/
```

The backend now answers with `HTTP/1.1 200 OK`.

(try-the-demo-off-label)=

## Switch the roadblock off

Restart the stack with the roadblock off.

```shell
ENABLE_ROADBLOCK=false make stack-start
```

Open a private window of your browser, and go to `http://collective-roadblock.localhost` again.
You see the home page without logging in.
The site is open to everyone.

(try-the-demo-stop-label)=

## Stop the stack

Stop the demo stack.

```shell
make stack-stop
```

You have now seen the roadblock close a site to anonymous visitors and let a logged-in user through.

```{seealso}
- {doc}`/how-to-guides/install` to add Roadblock to your own project.
- {doc}`/concepts/how-it-works` to learn how the roadblock decides who gets in.
```
