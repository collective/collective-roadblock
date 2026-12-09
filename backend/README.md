# Roadblock: demo project

The `backend` component of this repository: `demo`, a Plone project to develop and try [`collective.roadblock`](../packages/collective-roadblock/).
It is not published.

`demo` installs the add-on, from `../packages/collective-roadblock`, and has two profiles:

- `demo:default` installs `collective.roadblock`.
- `demo:volto` imports the example content of the Volto site and creates the user `picard` (password `makeitso`), a plain member to log in with when the roadblock is on.

`make create-site` creates the Plone site `volto`, for the Volto frontend in `../volto`.

## Development

From the root of the repository:

```shell
make backend-install
make backend-start
```

The roadblock is off by default.
Start the backend with `ENABLE_ROADBLOCK=true make backend-start` to switch it on.

The virtual environment is in `.venv`, at the root of the repository.

`make test` runs the tests of the add-on, in `../packages/collective-roadblock/tests`, and those of the demo project, in `tests`.
