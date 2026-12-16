"""Local preview server: synthetic locale endpoint, no outgoing requests."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
import functools,webbrowser,sys
ROOT=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0]=="/api/locale":
            self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Cache-Control","no-store");self.end_headers();self.wfile.write(b'{"country":null}');return
        super().do_GET()
if __name__=="__main__":
    if not (ROOT/"dist/index.html").exists():raise SystemExit("Run python scripts/build.py first")
    port=8000
    server=ThreadingHTTPServer(("127.0.0.1",port),functools.partial(Handler,directory=str(ROOT/"dist")))
    url=f"http://127.0.0.1:{port}/"
    print("Prometei portfolio:",url,"(Ctrl+C to stop)")
    if "--no-browser" not in sys.argv:webbrowser.open(url)
    try:server.serve_forever()
    except KeyboardInterrupt:server.server_close()
