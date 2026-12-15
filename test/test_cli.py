"""Tests for launching and serving the installed dashboard."""

from datetime import datetime
from json import dumps
from unittest.mock import patch

import pytest
from epmt.orm import Job, db_session, orm_create, orm_delete, orm_get
from plotly.utils import PlotlyJSONEncoder

from epmt_dash import app, init_app
from epmt_dash.__main__ import main
from epmt_dash.index import display_page


@pytest.mark.parametrize(
    ("args", "host", "port"),
    [
        (["gui"], "127.0.0.1", 8050),
        (["gui", "--host", "0.0.0.0", "--port", "8080"], "0.0.0.0", 8080),
    ],
)
def test_gui_bind_address(args, host, port):
    with patch.object(app, "run") as run:
        assert main(args) == 0
    run.assert_called_once_with(host=host, port=port)


def test_gui_help(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["gui", "--help"])
    assert exc_info.value.code == 0
    assert "--port" in capsys.readouterr().out


def test_dashboard_serves_layout_and_assets():
    init_app()
    with app.server.test_client() as client:
        assert b"EPMT Job Display" in client.get("/").data
        assert b"page-content" in client.get("/_dash-layout").data
        assert client.get("/assets/bWLwgP.css").status_code == 200


def test_dashboard_home_shows_current_name_and_issue_tracker():
    page = display_page("/", "http://localhost/")
    rendered = dumps(page, cls=PlotlyJSONEncoder)

    assert "Experiment Process and Metadata Tool" in rendered
    assert "https://github.com/NOAA-GFDL/epmt-dash/issues" in rendered


@db_session
def create_table_jobs(jobids):
    for day, jobid in enumerate(jobids, start=1):
        orm_create(
            Job, jobid=jobid, start=datetime(2026, 1, day),
            end=datetime(2026, 1, day, 1), tags={"op": "copy"},
            info_dict={"post_processed": 1, "status": {"exit_code": 0}},
            proc_sums={"usertime": 1, "systemtime": 0, "write_bytes": 0, "read_bytes": 0},
        )


@db_session
def clear_table_jobs(jobids):
    for jobid in jobids:
        orm_delete(orm_get(Job, jobid))


@pytest.fixture
def table_jobs():
    jobids = ["table-a", "table-b", "table-c"]
    create_table_jobs(jobids)
    yield
    clear_table_jobs(jobids)


@pytest.mark.parametrize(
    ("query", "expected"),
    [
        ("", ["table-c", "table-b", "table-a"]),
        ("?jobid=table-a,table-c", ["table-c", "table-a"]),
        ("?jobid=unknown-job", ["No Jobs "]),
    ],
)
def test_jobs_route_displays_matching_rows(table_jobs, query, expected):
    page = display_page("/jobs", f"http://localhost/jobs{query}")
    table = page.children[0].children[0].children[0]

    assert [row["job id"] for row in table.data] == expected
