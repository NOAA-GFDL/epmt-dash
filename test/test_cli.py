"""Tests for launching the dashboard from the command line."""

from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import Mock, call, patch

import epmt_dash
from epmt_dash import __main__ as cli


class TestCLI(unittest.TestCase):
    def setUp(self):
        self.dashboard = Mock()
        dashboard = patch.multiple(
            epmt_dash, app=self.dashboard.app, init_app=self.dashboard.init_app,
        )
        dashboard.start()
        self.addCleanup(dashboard.stop)

    def test_gui_initializes_before_starting_the_server(self):
        self.assertEqual(cli.main(['gui']), 0)
        self.assertEqual(self.dashboard.mock_calls, [
            call.init_app(),
            call.app.run(host='127.0.0.1', port=8050),
        ])

    def test_gui_accepts_a_bind_address_and_port(self):
        self.assertEqual(cli.main(['gui', '--host', '0.0.0.0', '--port', '8080']), 0)
        self.dashboard.app.run.assert_called_once_with(host='0.0.0.0', port=8080)

    def test_help_does_not_initialize_the_dashboard(self):
        help_text = StringIO()
        with redirect_stdout(help_text), self.assertRaises(SystemExit) as exit_context:
            cli.main(['gui', '--help'])
        self.assertEqual(exit_context.exception.code, 0)
        self.assertIn('--port', help_text.getvalue())
        self.assertEqual(self.dashboard.mock_calls, [])
