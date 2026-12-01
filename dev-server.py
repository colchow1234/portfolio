#!/usr/bin/env python3
"""Local preview server that mimics the pretty-URL rewrites from vercel.json
(/home -> index.html, /credits -> credits.html), so nav links work the same
way locally as they do on the live site."""
import http.server
import socketserver
import sys

PORT = 8000

REWRITES = {
    '/home': '/index.html',
    '/credits': '/pages/credits.html',
    '/sketchbook': '/pages/sketchbook.html',
    '/films': '/pages/films.html',
    '/marketing': '/pages/marketing.html',
    '/photos': '/pages/photos.html',
    '/zetamac': '/pages/zetamac.html',
}

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in REWRITES:
            self.path = REWRITES[self.path]
        elif self.path.startswith('/projects/'):
            # /projects/two-man -> /pages/projects/two-man.html
            self.path = '/pages' + self.path + '.html'
        return super().do_GET()

    def log_message(self, format, *args):
        pass  # keep the terminal quiet

if __name__ == '__main__':
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            sys.exit(0)
