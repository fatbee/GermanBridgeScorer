#!/usr/bin/env python3
"""
Simple HTTP server for testing PWA locally
Run this to test the PWA on your local network
"""

import http.server
import socketserver
import socket
import os

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add headers for PWA
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

def get_local_ip():
    """Get local IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def main():
    # Change to script directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    local_ip = get_local_ip()
    
    print("🚀 Starting German Bridge Scorer PWA Server...\n")
    print("=" * 60)
    print(f"📱 Server running on port {PORT}")
    print("=" * 60)
    print("\n🌐 Access URLs:")
    print(f"\n   Local:    http://localhost:{PORT}/GermanBridge.html")
    print(f"   Network:  http://{local_ip}:{PORT}/GermanBridge.html")
    print("\n📱 To test PWA on mobile:")
    print(f"   1. Make sure your phone is on the same WiFi")
    print(f"   2. Open: http://{local_ip}:{PORT}/GermanBridge.html")
    print(f"   3. In Chrome, tap 'Add to Home screen'")
    print("\n⚠️  Note: PWA install may not work on localhost")
    print("   For full PWA features, deploy to HTTPS server")
    print("   (GitHub Pages, Netlify, etc.)")
    print("\n" + "=" * 60)
    print("Press Ctrl+C to stop the server")
    print("=" * 60 + "\n")
    
    try:
        with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Goodbye!")
    except OSError as e:
        if "address already in use" in str(e).lower():
            print(f"\n❌ Error: Port {PORT} is already in use!")
            print(f"   Try a different port or stop the other server.")
        else:
            print(f"\n❌ Error: {e}")

if __name__ == '__main__':
    main()

