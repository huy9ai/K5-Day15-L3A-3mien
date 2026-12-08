"""Điểm vào Vercel: dùng lại nguyên TutorHandler của frontend/server.py (không viết lại logic)."""
import os
import sys
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend"))

from server import TutorHandler  # noqa: E402


class handler(TutorHandler):  # Vercel Python runtime tìm class tên `handler`
    def parse_request(self):
        ok = super().parse_request()
        # vercel.json rewrite chuyển mọi đường dẫn về /api/index?__p=<đường dẫn gốc>
        p = parse_qs(urlparse(self.path).query).get("__p")
        if p:
            self.path = p[0]
        return ok
