#!/usr/bin/env python3
"""CheerpJ 로컬 미리보기 서버 — HTTP Range 요청(206 Partial Content) 지원.

기본 `python3 -m http.server`는 Range 헤더를 지원하지 않아 CheerpJ가 대용량 JAR을
불러오지 못한다. 이 스크립트는 표준 라이브러리만으로 Range를 처리한다.

사용법:
    python3 web/serve.py                # http://127.0.0.1:8765/
    python3 web/serve.py 8912           # 포트 지정
"""
import argparse
import os
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

RANGE_RE = re.compile(r"^bytes=(\d*)-(\d*)$")


class RangeRequestHandler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def send_head(self):
        path = self.translate_path(self.path)
        if os.path.isdir(path) or not os.path.exists(path):
            return super().send_head()

        range_header = self.headers.get("Range")
        if not range_header:
            return super().send_head()

        m = RANGE_RE.match(range_header.strip())
        if not m:
            self.send_error(416, "Requested Range Not Satisfiable")
            return None

        size = os.path.getsize(path)
        start_s, end_s = m.group(1), m.group(2)
        if start_s == "" and end_s == "":
            self.send_error(416, "Requested Range Not Satisfiable")
            return None
        if start_s == "":
            length = int(end_s)
            start = max(0, size - length)
            end = size - 1
        else:
            start = int(start_s)
            end = int(end_s) if end_s else size - 1

        if start >= size or start > end:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None

        end = min(end, size - 1)
        length = end - start + 1
        f = open(path, "rb")
        f.seek(start)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path))
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(length))
        self.send_header("Last-Modified", self.date_time_string(os.fstat(f.fileno()).st_mtime))
        self.end_headers()
        self._range_remaining = length
        return f

    def copyfile(self, source, outputfile):
        remaining = getattr(self, "_range_remaining", None)
        self._range_remaining = None
        if remaining is None:
            return super().copyfile(source, outputfile)
        bufsize = 64 * 1024
        while remaining > 0:
            chunk = source.read(min(bufsize, remaining))
            if not chunk:
                break
            outputfile.write(chunk)
            remaining -= len(chunk)


def main():
    parser = argparse.ArgumentParser(description="Range-capable local preview server for Mercury Web Runner")
    parser.add_argument("port", nargs="?", type=int, default=8765)
    parser.add_argument("--bind", default="127.0.0.1")
    parser.add_argument("--dir", default=str(Path(__file__).resolve().parent / "site"))
    args = parser.parse_args()

    site = Path(args.dir).resolve()
    if not (site / "index.html").exists():
        raise SystemExit(f"사이트 디렉터리가 비어 있습니다: {site}\n먼저 `bash web/assemble.sh`를 실행하세요.")

    handler = lambda *a, **kw: RangeRequestHandler(*a, directory=str(site), **kw)
    server = ThreadingHTTPServer((args.bind, args.port), handler)
    print(f"Serving {site} at http://{args.bind}:{args.port}/ (Range supported)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
