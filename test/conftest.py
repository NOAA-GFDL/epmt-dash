"""Use a disposable EPMT database for dashboard tests."""

import epmt.epmt_settings as settings

settings.db_params = {"url": "sqlite:///:memory:", "echo": False}
