"""Loopback HTTP source for the DuckDB end-to-end example."""

import json
from collections.abc import Iterator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

POSTS = [
    {"id": 1, "userId": 10, "title": "First post", "body": "A post with a comment"},
    {"id": 2, "userId": 20, "title": "Second post", "body": "A post without comments"},
]
COMMENTS = [
    {"id": 1, "postId": 1, "name": "First reply", "email": "reader@example.test", "body": "Hello"},
]
ROUTES = {
    "/posts": POSTS,
    "/comments": COMMENTS,
    "/posts/1/comments": COMMENTS,
    "/posts/2/comments": [],
}


class FixtureHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        rows = ROUTES.get(self.path)
        if rows is None:
            self.send_error(404)
            return
        payload = json.dumps(rows).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


@contextmanager
def serve_rest_fixture() -> Iterator[str]:
    with ThreadingHTTPServer(("127.0.0.1", 0), FixtureHandler) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/"
        finally:
            server.shutdown()
            thread.join()
