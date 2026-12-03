"""명령: python -m newsbot [learn|write|goodbad|serve|build-static]"""
import argparse
import json

from . import data, service


def main():
    ap = argparse.ArgumentParser(prog="newsbot", description="M-Robo 증권뉴스 봇 (2017, 다시 구현)")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("learn", help="예시 기사 묶음에서 배운 것 보기")
    w = sub.add_parser("write", help="공시 한 건을 기사로")
    w.add_argument("id", nargs="?", default=data.DISCLOSURES[0]["id"])
    w.add_argument("--version", type=int, default=3, choices=[1, 2, 3])
    sub.add_parser("goodbad", help="굿/배드 뉴스 판별 결과")
    s = sub.add_parser("serve", help="API 서버")
    s.add_argument("--port", type=int, default=8170)
    s.add_argument("--host", default="127.0.0.1")
    sub.add_parser("build-static", help="소개 페이지용 정적 API 사본 만들기")
    a = ap.parse_args()
    if a.cmd == "learn":
        m = service.model()
        print("배운 기사 %d편 · 금액 단위 %s" % (m["articles"], m["unit"]))
        print("자주 쓰는 항목:", ", ".join("%s(%d)" % (f["name"], f["count"]) for f in m["field_rank"]))
        for c in m["cuts"]:
            print("  증감률 %+.2f%% 이상이면 「%s」, 아래면 「%s」" % (c["at"], c["above"], c["below"]))
    elif a.cmd == "write":
        art = service.article(a.id, a.version)
        print(json.dumps(art, ensure_ascii=False, indent=1) if a.version == 1 else
              "\n".join([art.get("headline", "")] + art.get("paragraphs", [art.get("text", "")])))
    elif a.cmd == "goodbad":
        for j in service.goodbad()["items"]:
            print("%s %s %-8s CAR %+6.2f%%  t %+5.2f  → %s" % (j["date"], j["name"], j["type"], j["car"], j["t"], j["label_ko"]))
    elif a.cmd == "serve":
        from .server import serve
        serve(a.port, a.host)
    elif a.cmd == "build-static":
        from .static import build
        print("정적 API %d개 파일" % build())
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
