# epmt-dash

Dashboard for the Experiment Process and Metadata Tool (EPMT).
Report dashboard bugs and request features in
[GitHub Issues](https://github.com/NOAA-GFDL/epmt-dash/issues).

Install the dashboard and its dependencies from this checkout:

```sh
python -m pip install .
epmt_dash gui
```

For development, use `python -m pip install -e .` instead. Use a Python
version supported by the installed EPMT release.

The dashboard uses EPMT's database configuration and listens on
`http://127.0.0.1:8050` by default. Pass `--host` and `--port` after `gui`
to change the listening address.

If EPMT and the dashboard run in separate processes, point both at the same
database using `EPMT_DB_URL`. An in-memory SQLite database cannot be shared
between processes. For example, to view jobs already stored in a file-backed
SQLite database, use:

```sh
export EPMT_DB_URL="sqlite:///$HOME/path/to/epmt.sqlite"
epmt_dash gui
```

The job table shows post-processed jobs. Use `/jobs?jobid=JOB_ID` to filter it
by job ID.

## Testing

Install the test dependencies and run pytest with coverage:

```sh
python -m pip install -e '.[test]'
make unit-test
```

Package CI saves the Python 3.11 wheel's branch coverage as the
`coverage-python-3.11` artifact in GitHub Actions. The XML uses paths relative
to the checkout so coverage can be matched to source files.

Codecov uploads are off by default. After activating the repository in
Codecov, configure the `CODECOV_TOKEN` Actions secret if required, then set the
`EPMT_DASH_CODECOV_UPLOAD` Actions variable to `true`. Public fork PRs use
tokenless uploads.

## TestPyPI

Pushing an `X.Y.Z` tag to `NOAA-GFDL/epmt-dash` builds and checks the wheel and
source distribution, then publishes them to TestPyPI. The tag must match the
version in `pyproject.toml`. Before the first tag, register a TestPyPI trusted
publisher for `epmt-dash` with owner `NOAA-GFDL`, repository `epmt-dash`,
workflow `testpypi.yml`, and GitHub environment `testpypi`. No API token is
needed. This workflow does not publish to production PyPI.
