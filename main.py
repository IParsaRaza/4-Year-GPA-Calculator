from http.server import HTTPServer, SimpleHTTPRequestHandler
import os

class MyHTTPRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def do_GET(self):
        if self.path == '/' or self.path == '':
            self.path = '/index.html'
        return super().do_GET()

def run_server():
    server_address = ('0.0.0.0', 5000)
    httpd = HTTPServer(server_address, MyHTTPRequestHandler)
    print("Server running at http://0.0.0.0:5000/")
    print("Access your GPA calculator in the browser!")
    httpd.serve_forever()

if __name__ == '__main__':
    run_server()