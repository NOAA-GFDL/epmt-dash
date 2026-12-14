"""Tests for launching the dashboard from the command line."""

import importlib
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from types import ModuleType
import unittest
from unittest.mock import Mock, call, patch


class TestCLI(unittest.TestCase):
    def setUp(self):
        # Load the CLI without bringing up Dash or connecting to an EPMT database.
        package = ModuleType('_dashboard_cli_test')
        package.__path__ = [str(Path(__file__).resolve().parents[1])]
        self.dashboard = Mock()
        package.app = self.dashboard.app
        package.init_app = self.dashboard.init_app
        modules = patch.dict(sys.modules, {package.__name__: package})
        modules.start()
        self.addCleanup(modules.stop)
        self.cli = importlib.import_module(f'{package.__name__}.__main__')

    def test_gui_initializes_before_starting_the_server(self):
        self.assertEqual(self.cli.main(['gui']), 0)
        self.assertEqual(self.dashboard.mock_calls, [
            call.init_app(),
            call.app.run(host='127.0.0.1', port=8050),
        ])

    def test_gui_accepts_a_bind_address_and_port(self):
        self.assertEqual(self.cli.main(['gui', '--host', '0.0.0.0', '--port', '8080']), 0)
        self.dashboard.app.run.assert_called_once_with(host='0.0.0.0', port=8080)

    def test_help_does_not_initialize_the_dashboard(self):
        help_text = StringIO()
        with redirect_stdout(help_text), self.assertRaises(SystemExit) as exit_context:
            self.cli.main(['gui', '--help'])
        self.assertEqual(exit_context.exception.code, 0)
        self.assertIn('--port', help_text.getvalue())
        self.assertEqual(self.dashboard.mock_calls, [])
