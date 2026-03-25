from http.server import HTTPServer, BaseHTTPRequestHandler


class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.protocol_version = 'HTTP/1.1'
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write("Hello from Effective Mobile!\n".encode("utf-8"))


hostName = "0.0.0.0"
serverPort = 8080

webServer = HTTPServer((hostName, serverPort), MyHandler)
print(f"Server is running: http://{hostName}:{serverPort}")

try:
    webServer.serve_forever()
except KeyboardInterrupt:
    print("Server has stopped working")

webServer.server_close()
print("Server has stopped ...")
