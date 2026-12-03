"""증권뉴스 봇 1차·2차·3차 — 같은 공시로 세 버전이 어떻게 다르게 쓰는지 재현한다.

1차(초기 트위터 뉴스봇): 기사 학습 전. 숫자를 그대로 이어 붙여 문법 오류와 그래프 오류가 난다.
2차: 기사 학습 중반. 조사·단위·부호와 그래프 축을 바로잡았다.
3차: 기사 학습 뒤. 실제 증권 기사 형식(제목·리드·본문·주가 반응)과 지분율 공시 기사까지.
"""
import datetime as dt

from . import data
from .learner import learn, word_for

LABEL = {"sales": "매출액", "op": "영업이익", "net": "당기순이익"}
LOSS = {"op": "영업손실", "net": "당기순손실", "sales": "매출액"}


def has_batchim(word):
    import re as _re
    word = _re.sub(r"\([^)]*\)$", "", word)  # 괄호 속 말은 읽지 않으므로 조사는 그 앞말에 맞춘다
    for ch in reversed(word):
        if "가" <= ch <= "힣":
            return (ord(ch) - 0xAC00) % 28 != 0
        if ch.isdigit():
            return ch in "013678"  # 영·일·삼·육·칠·팔
    return False


def josa(word, pair):
    """pair: '은는' '이가' '을를' '과와' 처럼 받침 있을 때 / 없을 때 순서."""
    return word + (pair[0] if has_batchim(word) else pair[1])


def eok(m):
    """백만 원 → 억 원 표기. 1억 원 미만이나 100억 원 미만은 소수 한 자리."""
    v = m / 100
    if abs(v) >= 100:
        return "{:,.0f}억원".format(v)
    return "{:,.1f}억원".format(v).replace(".0억", "억")


def rate(cur, prev):
    if prev == 0:
        return None
    return (cur - prev) / abs(prev) * 100


def kdate(s):
    d = dt.date.fromisoformat(s)
    return "{}년 {}월 {}일".format(d.year, d.month, d.day)


def mdate(s):
    d = dt.date.fromisoformat(s)
    return "{}월 {}일".format(d.month, d.day)


def change(metric, cur, prev, model):
    """(낱말, 증감률) — 부호가 바뀌면 흑자전환·적자전환·적자지속을 먼저 본다."""
    if prev < 0 <= cur:
        return "흑자전환", None
    if prev >= 0 > cur:
        return "적자전환", None
    if prev < 0 and cur < 0:
        return "적자지속", None
    r = rate(cur, prev)
    return word_for(r, model), r


def _price_ctx(d):
    rows = data.PRICES[d["code"]]
    i = next(k for k, r in enumerate(rows) if r["date"] == d["date"])
    day, prev = rows[i], rows[i - 1]
    avg5 = sum(r["volume"] for r in rows[i - 5:i]) / 5
    return {"close": day["close"], "chg": (day["close"] - prev["close"]) / prev["close"] * 100,
            "vol_x": day["volume"] / avg5, "window": rows[i - 15:i + 6]}


# ---------------------------------------------------------------- 1차
def v1(d):
    co = data.BY_CODE[d["code"]]["name"]
    if d["type"] != "EARNINGS":
        return {"version": 1, "id": d["id"], "supported": False,
                "text": "1차 버전에는 지분 공시를 쓰는 틀이 없습니다.", "issues": [], "charts": []}
    dn = d["cur"]["net"] - d["prev"]["net"]
    ds = d["cur"]["sales"] - d["prev"]["sales"]
    w1 = "증가하였고" if dn > 0 else "감소하였고"
    w2 = "증가하였습니다" if ds > 0 else "감소하였습니다"
    text = ("{}은(는) {}에 {}(를) 공시하였습니다. 순이익은 전년대비 {}백만원을 {}, 매출액은 {}백만원만큼 {}."
            .format(co, kdate(d["date"]), "분기보고서", dn, w1, ds, w2))
    tweet = text if len(text) <= 140 else text[:139] + "…"
    issues = [
        {"kind": "문법", "what": "「은(는)」「(를)」처럼 조사를 둘 다 적었다", "fix": "받침을 보고 하나만 고른다"},
        {"kind": "문법", "what": "「…백만원을 증가하였고」 — 증가는 목적어를 받지 않는다", "fix": "「…늘었다」 또는 「…증가했다」"},
        {"kind": "단위", "what": "{}백만원처럼 큰 숫자를 백만 원 단위로 그대로 썼다".format(ds), "fix": "억 원으로 바꿔 읽기 쉽게"},
    ]
    if (dn < 0) or (ds < 0):
        issues.append({"kind": "부호", "what": "줄어든 값을 음수 그대로 쓰고 「감소」까지 붙여 두 번 뒤집었다",
                       "fix": "크기만 쓰고 방향은 낱말로"})
    if d["prev"]["net"] < 0 <= d["cur"]["net"] or d["prev"]["net"] >= 0 > d["cur"]["net"]:
        issues.append({"kind": "의미", "what": "순이익 부호가 바뀌었는데 흑자전환·적자전환을 말하지 않았다",
                       "fix": "부호가 바뀌면 전환을 먼저 쓴다"})
    if len(text) > 140:
        issues.append({"kind": "형식", "what": "트위터 140자를 넘어 문장이 잘렸다", "fix": "제목과 본문을 나눈다"})
    vals = [d["cur"]["sales"], d["prev"]["sales"]]
    charts = [
        {"type": "bar", "title": "매출액 (백만원)", "labels": ["올해", "작년"], "values": vals,
         "ymin": round(min(vals) * 0.97), "error": "세로축이 0이 아닌 값에서 시작해 차이가 실제보다 크게 보인다"},
        {"type": "pie", "title": "실적 구성(?)", "labels": ["매출액", "영업이익", "순이익"],
         "values": [d["cur"]["sales"], d["cur"]["op"], d["cur"]["net"]],
         "error": "매출·이익은 서로 나눠 가지는 몫이 아니라 원그래프로 그릴 수 없다(손실이면 조각이 사라진다)"},
    ]
    return {"version": 1, "id": d["id"], "supported": True, "tweet": tweet, "text": text, "issues": issues, "charts": charts}


# ---------------------------------------------------------------- 2차
def v2(d):
    co = data.BY_CODE[d["code"]]["name"]
    if d["type"] != "EARNINGS":
        return {"version": 2, "id": d["id"], "supported": False,
                "text": "2차 버전에는 아직 지분 공시를 쓰는 틀이 없습니다.", "issues": [], "charts": []}
    c, p = d["cur"], d["prev"]
    parts = []
    for k in ("sales", "op", "net"):
        if c[k] < 0:
            parts.append("{} {}".format(LOSS[k], eok(-c[k])))
        else:
            parts.append("{} {}".format(LABEL[k], eok(c[k])))
    s1 = "{} {} {} 보고서를 공시했다. {}{} 기록했다.".format(josa(co, "은는"), mdate(d["date"]), d["period"],
                                                     ", ".join(parts[:-1]) + ", ", josa(parts[-1], "을를"))
    cmp_ = []
    for k in ("sales", "op", "net"):
        if p[k] < 0 or c[k] < 0:
            cmp_.append("{}은 부호가 바뀌어 증감률을 구하지 않았다".format(LABEL[k]) if (p[k] < 0) != (c[k] < 0)
                        else "{}은 적자가 이어졌다".format(LABEL[k]))
        else:
            r = rate(c[k], p[k])
            cmp_.append("{} {:.1f}% {}".format(josa(LABEL[k], "은는"), abs(r), "증가했다" if r >= 0 else "감소했다"))
    s2 = "전년 동기와 비교하면 " + ", ".join(x.rstrip("다") + "고" if i < len(cmp_) - 1 else x for i, x in enumerate(cmp_)) + "."
    charts = [{"type": "group", "title": "영업실적 비교 (억원)", "labels": [LABEL[k] for k in ("sales", "op", "net")],
               "series": [{"name": "2016년 3분기", "values": [p[k] / 100 for k in ("sales", "op", "net")]},
                          {"name": "2017년 3분기", "values": [c[k] / 100 for k in ("sales", "op", "net")]}]}]
    return {"version": 2, "id": d["id"], "supported": True,
            "headline": "{} {} 보고서 발표".format(co, d["period"]),
            "paragraphs": [s1, s2],
            "issues": [{"kind": "남은 점", "what": "제목이 「보고서 발표」뿐이라 무엇이 중요한지 알 수 없다", "fix": "3차: 가장 중요한 숫자를 제목에"},
                       {"kind": "남은 점", "what": "증감 폭이 커도 작아도 같은 「증가」", "fix": "3차: 학습한 낱말(급증·소폭 증가)"},
                       {"kind": "남은 점", "what": "시장이 이 소식을 어떻게 받아들였는지 없다", "fix": "3차: 주가·거래량 문단"}],
            "charts": charts}


# ---------------------------------------------------------------- 3차
def _focus(d, model):
    """학습한 항목 순위대로 보되, 부호가 바뀐 항목이 있으면 그것을 제목에 올린다."""
    order = [f["field"] for f in model["field_rank"] if f["field"] in LABEL]
    for k in order:
        if (d["prev"][k] < 0) != (d["cur"][k] < 0):
            return k
    return order[0]


def v3(d, model=None):
    model = model or learn()
    if d["type"] == "STAKE":
        return stake_v3(d)
    co = data.BY_CODE[d["code"]]["name"]
    c, p = d["cur"], d["prev"]
    k = _focus(d, model)
    w, r = change(k, c[k], p[k], model)
    amt = eok(abs(c[k]))
    if w == "흑자전환":
        head = "{}, {} {} 흑자전환… {}".format(co, d["period"][6:], LABEL[k], amt)
        lead = "{} {} {} {}{} 기록해 흑자로 돌아섰다고 {} 공시했다. 전년 동기에는 {} {}{} 냈다.".format(
            josa(co, "은는"), d["period"], LABEL[k], amt, "을", mdate(d["date"]), LOSS[k], eok(-p[k]), "을")
    elif w == "적자전환":
        head = "{}, {} {} 적자전환".format(co, d["period"][6:], LABEL[k])
        lead = "{} {} {} {}{} 내 적자로 돌아섰다고 {} 공시했다. 전년 동기에는 {} {}{} 거뒀다.".format(
            josa(co, "은는"), d["period"], LOSS[k], amt, "을", mdate(d["date"]), LABEL[k], eok(p[k]), "을")
    elif w == "적자지속":
        smaller = abs(c[k]) < abs(p[k])
        head = "{}, {} {} 지속… 적자 폭은 {}".format(co, d["period"][6:], LOSS[k], "줄어" if smaller else "커져")
        lead = "{} {} {} {}{} 내 적자가 이어졌다. 전년 동기 {} {}보다 적자 폭은 {}.".format(
            josa(co, "은는"), d["period"], LOSS[k], amt, "을", LOSS[k], eok(-p[k]), "줄었다" if smaller else "커졌다")
    else:
        head = "{}, {} {} {:.1f}% {}… {}".format(co, d["period"][6:], LABEL[k], abs(r), w, amt)
        verb = "늘었다고" if r >= 0 else "줄었다고"
        lead = "{} {} {}{} {}{} 전년 동기보다 {:.1f}% {} {} 공시했다.".format(
            josa(co, "은는"), d["period"], LABEL[k], "이" if has_batchim(LABEL[k]) else "가", amt, "으로", abs(r), verb, mdate(d["date"]))
    rest = []
    for m in ("sales", "op", "net"):
        if m == k:
            continue
        wm, rm = change(m, c[m], p[m], model)
        if rm is None:
            desc = {"흑자전환": "흑자 전환했다", "적자전환": "적자 전환했다", "적자지속": "적자가 이어졌다"}[wm]
            rest.append("{} {}으로 {}".format(josa(LOSS[m] if c[m] < 0 else LABEL[m], "은는"), eok(abs(c[m])), desc))
        else:
            rest.append("{} {}으로 {:.1f}% {}".format(josa(LABEL[m], "은는"), eok(c[m]), abs(rm), "늘었다" if rm >= 0 else "줄었다"))
    body2 = "같은 기간 " + ", ".join([x[:-1] + "고" for x in rest[:-1]] + rest[-1:]) + "."
    px = _price_ctx(d)
    body3 = "{} 주가는 공시 당일 전 거래일보다 {:.2f}% {} {:,}원에 마감했다. 거래량은 최근 5거래일 평균의 {:.1f}배였다.".format(
        co, abs(px["chg"]), "오른" if px["chg"] >= 0 else "내린", px["close"], px["vol_x"])
    charts = [
        {"type": "group", "title": "영업실적 비교 (억원)", "labels": [LABEL[m] for m in ("sales", "op", "net")],
         "series": [{"name": "2016년 3분기", "values": [p[m] / 100 for m in ("sales", "op", "net")]},
                    {"name": "2017년 3분기", "values": [c[m] / 100 for m in ("sales", "op", "net")]}]},
        {"type": "line", "title": "주가 (원)", "points": [{"x": r_["date"], "y": r_["close"]} for r_ in px["window"]],
         "mark": d["date"]},
    ]
    return {"version": 3, "id": d["id"], "supported": True, "event": "EARNINGS", "focus": LABEL[k], "word": w,
            "headline": head, "paragraphs": [lead, body2, body3],
            "byline": "M-Robo 증권뉴스 봇(다시 구현)", "source": "공시 " + d["id"], "charts": charts, "issues": []}


def stake_v3(d):
    co = data.BY_CODE[d["code"]]["name"]
    diff = round(d["after"] - d["before"], 2)
    up = diff > 0
    head = "{} {}, 지분 {:.2f}%p {}… {:.2f}%".format(co, d["role"], abs(diff), "늘려" if up else "줄여", d["after"])
    lead = "{}의 {}인 {} {}로 지분율을 {:.2f}%에서 {:.2f}%로 {:.2f}%포인트 {}고 {} 공시했다.".format(
        co, d["role"], josa(d["holder"], "이가"), d["reason"], d["before"], d["after"], abs(diff),
        "늘렸다" if up else "줄였다", mdate(d["date"]))
    body2 = "변동 주식 수는 {:,}주다.".format(abs(d["shares"]))
    px = _price_ctx(d)
    body3 = "{} 주가는 공시 당일 {:.2f}% {} {:,}원에 거래를 마쳤다.".format(
        co, abs(px["chg"]), "오른" if px["chg"] >= 0 else "내린", px["close"])
    owners = dict(d["others"])
    owners[d["holder"]] = d["after"]
    owners["기타(개인 등)"] = round(100 - sum(owners.values()), 2)
    charts = [
        {"type": "bar", "title": "{} 지분율 (%)".format(d["holder"]), "labels": ["변동 전", "변동 후"],
         "values": [d["before"], d["after"]], "ymin": 0},
        {"type": "pie", "title": "변동 후 주주 구성 (%)", "labels": list(owners), "values": list(owners.values())},
    ]
    return {"version": 3, "id": d["id"], "supported": True, "event": "STAKE", "focus": "지분율", "word": "늘려" if up else "줄여",
            "headline": head, "paragraphs": [lead, body2, body3], "byline": "M-Robo 증권뉴스 봇(다시 구현)",
            "source": "공시 " + d["id"], "charts": charts, "issues": []}


def write(d, version, model=None):
    return {1: v1, 2: v2}.get(version, lambda x: v3(x, model))(d)
