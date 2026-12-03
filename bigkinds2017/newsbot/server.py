"""HTTP API 서버 (표준 라이브러리만). 인증키: 헤더 X-API-Key 또는 쿼리 key."""
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from . import curation, service

ROUTES = [
    (r"^/api/v1/companies$", lambda m, q: service.companies()),
    (r"^/api/v1/disclosures$", lambda m, q: service.disclosures(q.get("code"))),
    (r"^/api/v1/learn$", lambda m, q: service.learn(int(q["n"]) if q.get("n", "").isdigit() else None)),
    (r"^/api/v1/articles/(D\d{11})$", lambda m, q: service.article(m.group(1), q.get("version", "3"))),
    (r"^/api/v1/articles/(D\d{11})/versions$", lambda m, q: service.versions(m.group(1))),
    (r"^/api/v1/curation/groups$", lambda m, q: curation.catalog()),
    (r"^/api/v1/curation/(D\d{11})$", lambda m, q: service.curation_bundle(m.group(1))),
    (r"^/api/v1/goodbad$", lambda m, q: service.goodbad()),
    (r"^/api/v1/goodbad/(D\d{11})$", lambda m, q: service.goodbad(m.group(1))),
    (r"^/api/v1/prices/(\d{6})$", lambda m, q: service.prices(m.group(1), q.get("days"))),
]


class Handler(BaseHTTPRequestHandler):
    server_version = "MRoboNewsBot/2017"

    def _send(self, code, body):
        raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        if u.path in ("/", "/health"):
            return self._send(200, {"service": "M-Robo 증권뉴스 봇 API (2017, 다시 구현)", "ok": True})
        key = self.headers.get("X-API-Key") or q.get("key")
        if key != service.API_KEY:
            return self._send(401, {"error": "인증키가 없거나 맞지 않습니다", "hint": "X-API-Key: " + service.API_KEY})
        for pat, fn in ROUTES:
            m = re.match(pat, u.path)
            if m:
                try:
                    body = fn(m, q)
                except (ValueError, KeyError) as e:
                    return self._send(400, {"error": "요청 값이 올바르지 않습니다", "detail": str(e)})
                return self._send(200, body) if body is not None else self._send(404, {"error": "찾는 자료가 없습니다"})
        return self._send(404, {"error": "없는 주소입니다"})

    def log_message(self, *a):
        pass


def make_server(port=8170, host="127.0.0.1"):
    return ThreadingHTTPServer((host, port), Handler)


def serve(port=8170, host="127.0.0.1"):
    srv = make_server(port, host)
    print("M-Robo 증권뉴스 봇 API: http://%s:%d  (X-API-Key: %s)" % (host, port, service.API_KEY))
    srv.serve_forever()
