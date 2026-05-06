#!/usr/bin/env python3
"""Launch the PPT Editor in the default browser.

Usage:
    python serve.py [port]

Default port: 8080. Opens http://localhost:<port> automatically.
"""
import http.server
import socketserver
import os
import sys
import webbrowser
import threading

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, format, *args):
        pass  # suppress logs

def open_browser():
    webbrowser.open(f'http://localhost:{PORT}')

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f'PPT Editor running at http://localhost:{PORT}')
    print('Press Ctrl+C to stop.')
    threading.Timer(1.0, open_browser).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')
