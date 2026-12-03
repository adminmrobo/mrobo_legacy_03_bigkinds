"""GitHub Pages용 정적 API 사본(api/v1/)을 만든다 — 소개 페이지가 이 파일들을 읽는다."""
import json
import os

from . import curation, data, service

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _w(rel, obj):
    p = os.path.join(ROOT, "api", "v1", rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    return 1


def build():
    n = _w("companies.json", service.companies())
    n += _w("disclosures.json", service.disclosures())
    n += _w("learn.json", service.learn())
    for k in (3, 6, 9, 12, 15):
        n += _w("learn/n%d.json" % k, service.learn(k))
    n += _w("curation/groups.json", curation.catalog())
    n += _w("goodbad.json", service.goodbad())
    for d in data.DISCLOSURES:
        n += _w("articles/%s/versions.json" % d["id"], service.versions(d["id"]))
        n += _w("curation/%s.json" % d["id"], service.curation_bundle(d["id"]))
        n += _w("goodbad/%s.json" % d["id"], service.goodbad(d["id"]))
    for c in data.COMPANIES:
        n += _w("prices/%s.json" % c["code"], service.prices(c["code"]))
    n += _w("market.json", {"days": data.DAYS, "index": data.INDEX})
    return n
