"""Preview the guide on your own machine. Only the guide is served."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def make_handler(page):
    class Guide(BaseHTTPRequestHandler):
        def do_GET(self):
            self.serve_page(write_body=True)

        def do_HEAD(self):
            self.serve_page(write_body=False)

        def serve_page(self, write_body):
            if self.path not in {"/", "/OpenAI_API_Guide.html"}:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            if write_body:
                self.wfile.write(page)

        def log_message(self, *args):
            pass

    return Guide


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000,
                        help="Use 0 to choose an available port automatically.")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("Choose a port from 0 to 65535.")
    page = Path(__file__).with_name("OpenAI_API_Guide.html").read_bytes()
    try:
        with ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(page)) as server:
            print(f"Open http://127.0.0.1:{server.server_port}/ in your browser.")
            print("Press Ctrl+C here to stop. No API key is needed.")
            server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    except OSError:
        raise SystemExit("Local preview unavailable. Try --port 0 or open the HTML directly.")


if __name__ == "__main__":
    main()
