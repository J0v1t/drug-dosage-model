"""Vercel entry point sharing the local server's simulation request handler."""
from app import Handler


class handler(Handler):
    def do_GET(self):
        self.reply(405, {"error": "Use POST to run a simulation."})

    def do_HEAD(self):
        self.send_response(405)
        self.end_headers()
