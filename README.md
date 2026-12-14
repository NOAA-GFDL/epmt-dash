# epmt-dash

Fork of <https://gitlab.com/minimal-metrics-llc/epmt/epmt-dash>.

This EPMT Workflow GUI currently works with EPMT using Pony and sqlite.

Install the dashboard and its dependencies from this checkout:

```sh
python -m pip install .
epmt_dash gui
```

For development, use `python -m pip install -e .` instead. Use a Python
version supported by the installed EPMT release.

The dashboard uses EPMT's database configuration and listens on
`http://127.0.0.1:8050` by default. Pass `--host` and `--port` after `gui`
to change the listening address. The existing `epmt gui` command remains
available in EPMT distributions that vendor the dashboard.

Once running, the dashboard displays the main job table.

Job graphs are currently displayed with jobid:

<http://asus:8050/graph?jobid=1234059&groupby=exename>

Make and run the EPMT Workflow GUI.

make build && make run

Visit <http://localhost:8050>.

Make build uses the Dockerfiles/Dockerfile.epmt-interface to build the container

The container is tagged with epmt-interface:latest

Make Run mounts container port 8050 to local 8050

Mounts volume parent directory (EPMT) to container /home

Mounts volume current directory (Dash) to container /home/dash

Testing:

ui $ make dash-test

docker-compose up test

ui_dash_1 is up-to-date

Starting ui_test_1 ... done

Attaching to ui_test_1

test_1  | test_case_1 (__main__.TestTemplate)

test_1  | Find and click Recent Jobs tab ... ok

....

test_1  |

test_1  | ----------------------------------------------------------------------

test_1  | Ran 12 tests in 91.517s

test_1  |

test_1  | OK

ui_test_1 exited with code 0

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
