from .app import app


def init_app():
    """Configure the dashboard and register callbacks using EPMT."""
    from .index import init_app as configure_dashboard

    configure_dashboard()
