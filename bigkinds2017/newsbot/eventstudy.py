"""굿 뉴스/배드 뉴스 판별 — 공시 뒤 주가가 「평소 같으면」 움직였을 만큼보다 얼마나 더 움직였나.

시장 모형: 평소(공시 70~11거래일 전)의 종목 수익률을 시장 수익률로 설명하는 직선
    기대 수익률 = α + β × 시장 수익률
비정상 수익률(AR) = 실제 수익률 − 기대 수익률
누적 비정상 수익률(CAR) = 공시 당일부터 2거래일 뒤까지 AR의 합
판정: CAR를 평소 흔들림(잔차 표준편차 × √3)으로 나눈 값(t)이 +1.96 이상이면 굿, −1.96 이하면 배드, 그 사이는 중립.
"""
import math

from . import data

EST = (-70, -11)
WIN = (0, 2)
CUT = 1.96


def _returns(code):
    rows = data.PRICES[code]
    stock = [None] + [(rows[i]["close"] - rows[i - 1]["close"]) / rows[i - 1]["close"] for i in range(1, len(rows))]
    idx = data.INDEX
    mkt = [None] + [(idx[i] - idx[i - 1]) / idx[i - 1] for i in range(1, len(idx))]
    return stock, mkt


def ols(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    beta = sxy / sxx
    return my - beta * mx, beta


def judge(d):
    stock, mkt = _returns(d["code"])
    t0 = data.DAYS.index(d["date"])
    xs = [mkt[t0 + k] for k in range(EST[0], EST[1] + 1)]
    ys = [stock[t0 + k] for k in range(EST[0], EST[1] + 1)]
    a, b = ols(xs, ys)
    resid = [y - (a + b * x) for x, y in zip(xs, ys)]
    sigma = math.sqrt(sum(e * e for e in resid) / (len(resid) - 2))
    path = []
    car = 0.0
    for k in range(-5, 6):
        ar = stock[t0 + k] - (a + b * mkt[t0 + k])
        if WIN[0] <= k <= WIN[1]:
            car += ar
        path.append({"k": k, "date": data.DAYS[t0 + k], "ret": round(stock[t0 + k] * 100, 3),
                     "mkt": round(mkt[t0 + k] * 100, 3), "ar": round(ar * 100, 3)})
    n = WIN[1] - WIN[0] + 1
    t = car / (sigma * math.sqrt(n))
    label = "GOOD" if t >= CUT else "BAD" if t <= -CUT else "NEUTRAL"
    return {"id": d["id"], "code": d["code"], "name": data.BY_CODE[d["code"]]["name"], "date": d["date"],
            "type": d["type"], "alpha": round(a * 100, 4), "beta": round(b, 3), "sigma": round(sigma * 100, 3),
            "car": round(car * 100, 3), "t": round(t, 2), "label": label,
            "label_ko": {"GOOD": "굿 뉴스", "BAD": "배드 뉴스", "NEUTRAL": "중립"}[label], "path": path,
            "rule": "t ≥ +{0} 굿 · t ≤ −{0} 배드".format(CUT)}


def all_judgements():
    return [judge(d) for d in data.DISCLOSURES]
