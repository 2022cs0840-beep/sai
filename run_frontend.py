import http.server
import socketserver
import os

PORT = 3000
DIRECTORY = "frontend"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

print(f"Starting Frontend Server at http://localhost:{PORT}")
print(f"Serving directory: {os.path.abspath(DIRECTORY)}")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("Serving forever...")
    httpd.serve_forever()
