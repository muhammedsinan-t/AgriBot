"""
A simple zero-dependency HTTP server for AgriBot.
Serves static HTML/CSS/JS files and provides a REST API for the chat interaction.
"""
import http.server
import socketserver
import json
import os
import sys
import io

# Force UTF-8 encoding for standard output to support emojis on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)

# Ensure the parent directory is in the path to import chatbot
sys.path.append(os.path.dirname(__file__))

from chatbot.processor import clean_input
from chatbot.matcher import get_response

PORT = 8080
# Define exactly where our web files are
WEB_DIR = os.path.join(os.path.dirname(__file__), 'web')

class AgriBotHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Serve files from the WEB_DIR
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def do_POST(self):
        """Handle incoming chat messages via API."""
        if self.path == '/api/chat':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                # Parse JSON request
                data = json.loads(post_data.decode('utf-8'))
                user_message = data.get('message', '')
                
                # Apply chatbot logic
                cleaned_text = clean_input(user_message)
                reply = get_response(cleaned_text)
                
                # Create JSON response
                response_data = {'reply': reply}
                
                # Send the response headers and payload
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response_data).encode('utf-8'))
                
            except Exception as e:
                print(f"Server error: {e}")
                self.send_response(500)
                self.end_headers()
                self.wfile.write(b'{"error": "Server Error"}')
        else:
            self.send_response(404)
            self.end_headers()

    # Mute standard logging to keep terminal clean
    def log_message(self, format, *args):
        pass

def run_server():
    # Passing PORT to ensure it uses 8080 instead of a random port
    with socketserver.TCPServer(("", PORT), AgriBotHandler) as httpd:
        assigned_port = httpd.server_address[1]
        print(f"\n======================================================")
        print(f" 🌱 AgriBot Web Server is successfully running!")
        print(f" 🚜 Open your browser and go to: http://localhost:{assigned_port}")
        print(f"======================================================\n")
        print("Press Ctrl+C to stop the server.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server. Goodbye! 🌾")

if __name__ == '__main__':
    run_server()
