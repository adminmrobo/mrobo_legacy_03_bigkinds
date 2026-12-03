"""서버와 정적 사본이 함께 쓰는 응답 만들기."""
from . import curation, data, eventstudy, learner, writer

API_KEY = "demo-key-bigkinds"
_MODEL = None


def model():
    global _MODEL
    if _MODEL is None:
        _MODEL = learner.learn()
    return _MODEL


def companies():
    return {"items": data.COMPANIES}


def disclosures(code=None):
    items = [dict(d) for d in data.DISCLOSURES if not code or d["code"] == code]
    for d in items:
        d["name"] = data.BY_CODE[d["code"]]["name"]
    return {"items": items}


def learn(n=None):
    m = learner.learn_partial(n) if n else model()
    return dict(m, corpus=[{"headline": a["headline"], "body": a["body"], "meta": a["meta"]}
                           for a in data.CORPUS[: (n or len(data.CORPUS))]])


def article(did, version=3):
    d = data.DISC_BY_ID.get(did)
    if not d:
        return None
    return writer.write(d, int(version), model())


def versions(did):
    d = data.DISC_BY_ID.get(did)
    return None if not d else {"id": did, "versions": [writer.write(d, v, model()) for v in (1, 2, 3)]}


def curation_bundle(did):
    d = data.DISC_BY_ID.get(did)
    return None if not d else curation.bundle(d, model())


def goodbad(did=None):
    if did:
        d = data.DISC_BY_ID.get(did)
        return None if not d else eventstudy.judge(d)
    return {"items": [{k: v for k, v in j.items() if k != "path"} for j in eventstudy.all_judgements()]}


def prices(code, days=None):
    rows = data.PRICES.get(code)
    if rows is None:
        return None
    return {"code": code, "items": rows[-int(days):] if days else rows}
