epmt-dash
=========
fork of https://gitlab.com/minimal-metrics-llc/epmt/epmt-dash

This EPMT Workflow GUI currently works with EPMT using Pony and sqlite.  

The dashboard has its own `gui` command. Run it as a module from the parent
directory of the checkout, with EPMT and the dashboard dependencies installed:

```sh
python -m epmt-dash gui
```

This example assumes the checkout directory is named `epmt-dash`. The
dashboard uses EPMT's database configuration and listens on
`http://127.0.0.1:8050` by default. Pass `--host` and `--port` after `gui`
to change the listening address. The existing `epmt gui` command remains
available in EPMT distributions that vendor the dashboard.

Once running, the dashboard displays the main job table.

Job graphs are currently displayed with jobid 

http://asus:8050/graph?jobid=1234059&groupby=exename


Make and run the EPMT Workflow GUI.

make build && make run

Visit:
    http://localhost:8050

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


Unit Testing with pytest:
make unit-test

The launcher tests can run without connecting to EPMT:

```sh
python -m unittest discover -s test -p 'test_cli.py'
```