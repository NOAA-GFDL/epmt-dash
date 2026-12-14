"""Command-line entry point for the EPMT dashboard."""

import argparse


def main(argv=None):
    parser = argparse.ArgumentParser(prog='epmt_dash', description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    gui = commands.add_parser('gui', help='start the dashboard')
    gui.add_argument('--host', default='127.0.0.1', help='address to bind (default: %(default)s)')
    gui.add_argument('--port', type=int, default=8050, help='port to bind (default: %(default)s)')
    args = parser.parse_args(argv)

    from . import app, init_app

    init_app()
    app.run(host=args.host, port=args.port)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
