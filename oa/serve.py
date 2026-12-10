"""Tiny stdlib server for the static dashboard, bound to 127.0.0.1 only.

    python3 -m oa.serve [--port 8765]
"""
import argparse
import functools
import http.server
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def make_server(directory, port):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=directory)
    return http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)


def serve(directory, port):
    httpd = make_server(directory, port)
    print(f"Dashboard: http://127.0.0.1:{port}/  (Ctrl-C to stop)", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--dir", default=os.path.join(ROOT, "out", "dashboard"))
    a = ap.parse_args()
    serve(a.dir, a.port)
