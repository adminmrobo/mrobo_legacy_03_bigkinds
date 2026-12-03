"""기능 1 — 증권 기사 작성을 위한 데이터 큐레이션.

기자가 공시 한 건으로 기사를 쓸 때 필요한 재료를 한 번에 묶어 보낸다.
분류(당시 발표 자료의 다섯 묶음) → 핵심 숫자와 증감 → 같은 묶음 회사와의 비교 → 시세 → 굿/배드 판별 → 추천 제목.
"""
from . import data
from .eventstudy import judge
from .learner import learn
from .writer import LABEL, change, eok, v3, _price_ctx

GROUPS = [
    {"key": "earnings", "name": "실적발표", "items": ["사업 실적"]},
    {"key": "ownership", "name": "지배·소유구조", "items": ["지분율 변동", "계열회사", "합병·분할"]},
    {"key": "capital", "name": "투자·자본의 변동", "items": ["채권 발행", "자본 변동"]},
    {"key": "events", "name": "중요 사건", "items": ["배당·자사주", "소송", "특허·계약", "최대주주 변경"]},
    {"key": "management", "name": "경영활동", "items": ["사업·투자 결정"]},
]
TYPE_GROUP = {"EARNINGS": ("earnings", "사업 실적"), "STAKE": ("ownership", "지분율 변동")}


def margin(x):
    return x["op"] / x["sales"] * 100 if x["sales"] else None


def bundle(d, model=None):
    model = model or learn()
    co = data.BY_CODE[d["code"]]
    gkey, item = TYPE_GROUP[d["type"]]
    out = {"id": d["id"], "date": d["date"], "title": d["title"],
           "company": {k: co[k] for k in ("code", "name", "market", "size", "sector")},
           "group": next(g["name"] for g in GROUPS if g["key"] == gkey), "item": item,
           "sources": ["전자공시 " + d["id"] + " (예시)", "거래소 일봉 (시뮬레이션)", "학습 기사 묶음 " + str(model["articles"]) + "편"]}
    if d["type"] == "EARNINGS":
        facts = []
        for k in ("sales", "op", "net"):
            w, r = change(k, d["cur"][k], d["prev"][k], model)
            facts.append({"field": LABEL[k], "cur": d["cur"][k], "prev": d["prev"][k], "cur_text": eok(d["cur"][k]),
                          "rate": None if r is None else round(r, 1), "word": w})
        out["facts"] = facts
        mine = margin(d["cur"])
        peers = [margin(x["cur"]) for x in data.DISCLOSURES if x["type"] == "EARNINGS" and x["id"] != d["id"]]
        avg = sum(peers) / len(peers)
        out["compare"] = {"what": "영업이익률(영업이익 ÷ 매출액)", "mine": round(mine, 1), "peer_avg": round(avg, 1),
                          "peers": len(peers), "note": "같은 기간 실적을 낸 다른 예시 기업 평균과 비교"}
    else:
        out["facts"] = [{"field": "지분율", "holder": d["holder"], "role": d["role"], "before": d["before"],
                         "after": d["after"], "diff_pp": round(d["after"] - d["before"], 2), "reason": d["reason"],
                         "shares": d["shares"]}]
    px = _price_ctx(d)
    out["market"] = {"close": px["close"], "change_pct": round(px["chg"], 2), "volume_x5d": round(px["vol_x"], 2)}
    j = judge(d)
    out["goodbad"] = {"label": j["label"], "label_ko": j["label_ko"], "car": j["car"], "t": j["t"]}
    out["suggested_headline"] = v3(d, model)["headline"]
    return out


def catalog():
    return {"groups": GROUPS, "covered": [{"type": t, "group": g, "item": i} for t, (g, i) in TYPE_GROUP.items()]}
