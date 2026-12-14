"""Tests for launching and serving the installed dashboard."""

from unittest.mock import patch

import pytest

from epmt_dash import app, init_app
from epmt_dash.__main__ import main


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
