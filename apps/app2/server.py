from http.server import HTTPServer, BaseHTTPRequestHandler
import socket

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        hostname = socket.gethostname()
        self.wfile.write(
            f"<h1> APP2 - container: {hostname} </h1>".encode()
        )

server = HTTPServer(('0.0.0.0', 8002), Handler)
server.serve_forever()
