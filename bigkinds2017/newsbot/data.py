"""예시 데이터 — 가상 기업 6곳, 공시 8건, 결정론적 일봉, 학습용 예시 기사 묶음.

당시에는 DART(전자공시)·KIND(거래소 공시)·코스콤 시세와 빅카인즈 뉴스 기사를 썼다.
이 저장소에는 원자료를 싣지 않고, 이름 끝에 (가상)을 붙인 가상 기업의 값과
연구실이 직접 쓴 예시 기사만 담는다. 금액 단위는 백만 원.
"""
import datetime as dt
import random

COMPANIES = [
    {"code": "900110", "name": "한결전자(가상)", "market": "KOSPI", "size": "대형", "sector": "전자부품", "beta": 1.10},
    {"code": "900120", "name": "누리바이오(가상)", "market": "KOSDAQ", "size": "중형", "sector": "바이오", "beta": 1.30},
    {"code": "900130", "name": "다온식품(가상)", "market": "KOSDAQ", "size": "소형", "sector": "식품", "beta": 0.70},
    {"code": "900140", "name": "미르소재(가상)", "market": "KOSDAQ", "size": "소형", "sector": "화학소재", "beta": 0.95},
    {"code": "900150", "name": "새벽게임즈(가상)", "market": "KOSDAQ", "size": "중형", "sector": "게임", "beta": 1.20},
    {"code": "900160", "name": "바른기계(가상)", "market": "KOSPI", "size": "중형", "sector": "기계", "beta": 0.90},
]
BY_CODE = {c["code"]: c for c in COMPANIES}

# 실적 공시: cur = 2017년 3분기, prev = 2016년 3분기(전년 동기)
DISCLOSURES = [
    {"id": "D20171030001", "code": "900110", "date": "2017-10-30", "type": "EARNINGS", "title": "분기보고서 (2017.09)",
     "period": "2017년 3분기", "cur": {"sales": 412000, "op": 38900, "net": 29800},
     "prev": {"sales": 388500, "op": 31200, "net": 24100}},
    {"id": "D20171101001", "code": "900120", "date": "2017-11-01", "type": "EARNINGS", "title": "분기보고서 (2017.09)",
     "period": "2017년 3분기", "cur": {"sales": 18420, "op": 2310, "net": 1880},
     "prev": {"sales": 12050, "op": -840, "net": -1120}},
    {"id": "D20171102001", "code": "900130", "date": "2017-11-02", "type": "EARNINGS", "title": "분기보고서 (2017.09)",
     "period": "2017년 3분기", "cur": {"sales": 9870, "op": 410, "net": 220},
     "prev": {"sales": 10240, "op": 980, "net": 760}},
    {"id": "D20171106001", "code": "900140", "date": "2017-11-06", "type": "EARNINGS", "title": "분기보고서 (2017.09)",
     "period": "2017년 3분기", "cur": {"sales": 6120, "op": 720, "net": -90},
     "prev": {"sales": 4380, "op": 505, "net": 310}},
    {"id": "D20171108001", "code": "900150", "date": "2017-11-08", "type": "EARNINGS", "title": "분기보고서 (2017.09)",
     "period": "2017년 3분기", "cur": {"sales": 15300, "op": 4120, "net": 3350},
     "prev": {"sales": 9950, "op": 1980, "net": 1410}},
    {"id": "D20171110001", "code": "900160", "date": "2017-11-10", "type": "EARNINGS", "title": "분기보고서 (2017.09)",
     "period": "2017년 3분기", "cur": {"sales": 27500, "op": -1250, "net": -1900},
     "prev": {"sales": 29900, "op": -2100, "net": -2600}},
    # 지분율 변동 공시: 보유 비율은 % (최대주주 등 특별관계자 합계 또는 해당 주주)
    {"id": "D20171115001", "code": "900120", "date": "2017-11-15", "type": "STAKE",
     "title": "최대주주등소유주식변동신고서", "holder": "누리홀딩스(가상)", "role": "최대주주",
     "before": 31.20, "after": 34.85, "shares": 1460000, "reason": "장내매수",
     "others": {"기관": 14.10, "외국인": 9.60}},
    {"id": "D20171121001", "code": "900130", "date": "2017-11-21", "type": "STAKE",
     "title": "주식등의대량보유상황보고서", "holder": "다온파트너스(가상)", "role": "2대 주주",
     "before": 12.40, "after": 7.10, "shares": -530000, "reason": "장내매도",
     "others": {"최대주주": 38.50, "기관": 6.20, "외국인": 3.40}},
]
DISC_BY_ID = {d["id"]: d for d in DISCLOSURES}

# 공시 당일·다음 날에 얹는 가격 충격(시세 시뮬레이션용, 이 값을 맞히는 게 굿/배드 판별의 시험)
SHOCKS = {"D20171030001": (0.010, 0.002), "D20171101001": (0.062, 0.031), "D20171102001": (-0.041, -0.024),
          "D20171106001": (0.004, -0.006), "D20171108001": (0.048, 0.027), "D20171110001": (-0.004, 0.003),
          "D20171115001": (0.036, 0.021), "D20171121001": (-0.033, -0.022)}

START, END = dt.date(2017, 6, 1), dt.date(2017, 12, 8)


def trading_days():
    """평일만 거래일로 본다(휴장일은 단순화를 위해 넣지 않음)."""
    d, out = START, []
    while d <= END:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def _series():
    days = trading_days()
    rnd = random.Random(2017)
    mkt = [rnd.gauss(0.0004, 0.008) for _ in days]
    index, v = [], 2350.0
    for r in mkt:
        v *= 1 + r
        index.append(round(v, 2))
    prices = {}
    shock_at = {}
    for d in DISCLOSURES:
        i = days.index(d["date"])
        s0, s1 = SHOCKS[d["id"]]
        shock_at.setdefault(d["code"], {})[i] = shock_at.get(d["code"], {}).get(i, 0) + s0
        shock_at[d["code"]][i + 1] = shock_at[d["code"]].get(i + 1, 0) + s1
    base = {"900110": 48200, "900120": 21350, "900130": 6420, "900140": 9880, "900150": 15600, "900160": 12750}
    for k, c in enumerate(COMPANIES):
        r2 = random.Random(100 + k)
        p, rows = float(base[c["code"]]), []
        for i, day in enumerate(days):
            ret = 0.0002 + c["beta"] * mkt[i] + r2.gauss(0, 0.013) + shock_at.get(c["code"], {}).get(i, 0)
            o = p * (1 + r2.gauss(0, 0.004))
            p = p * (1 + ret)
            hi = max(o, p) * (1 + abs(r2.gauss(0, 0.006)))
            lo = min(o, p) * (1 - abs(r2.gauss(0, 0.006)))
            vol = int(r2.uniform(80000, 160000) * (3.5 if abs(shock_at.get(c["code"], {}).get(i, 0)) > 0.02 else 1))
            rows.append({"date": day, "open": round(o), "high": round(hi), "low": round(lo), "close": round(p), "volume": vol})
        prices[c["code"]] = rows
    return days, index, prices


DAYS, INDEX, PRICES = _series()

# ---------------------------------------------------------------------------
# 학습용 예시 기사 묶음 (빅카인즈 증권 기사를 공부하던 방식을 재현하려고 연구실이 직접 쓴 가상 기사)
# meta: 기사에 쓰인 숫자의 출처. 학습기는 본문과 meta만 보고 「무엇을」「어떻게」 쓰는지 배운다.
CORPUS = [
    {"headline": "가온전자(가상), 3분기 영업이익 82.4% 급증… 312억원",
     "body": "가온전자(가상)는 2017년 3분기 영업이익이 312억원으로 전년 동기보다 82.4% 늘었다고 공시했다. 매출액은 2,140억원으로 21.3% 증가했다.",
     "meta": {"metric": "op", "rate": 82.4, "verb": "급증", "fields": ["op", "sales", "yoy"]}},
    {"headline": "단비제약(가상), 3분기 영업이익 23.1% 증가",
     "body": "단비제약(가상)의 3분기 영업이익은 96억원으로 전년 동기 대비 23.1% 증가했다. 같은 기간 매출액은 811억원, 당기순이익은 71억원이었다.",
     "meta": {"metric": "op", "rate": 23.1, "verb": "증가", "fields": ["op", "sales", "net", "yoy"]}},
    {"headline": "솔빛화학(가상), 3분기 매출 4.2% 소폭 증가",
     "body": "솔빛화학(가상)은 3분기 매출액이 1,523억원으로 전년 동기보다 4.2% 늘었다고 밝혔다. 영업이익은 104억원이었다.",
     "meta": {"metric": "sales", "rate": 4.2, "verb": "소폭 증가", "fields": ["sales", "op", "yoy"]}},
    {"headline": "하람건설(가상), 3분기 영업이익 61.0% 급증",
     "body": "하람건설(가상)은 3분기 연결 기준 영업이익이 254억원으로 전년 동기보다 61.0% 늘었다. 매출액은 3,302억원으로 12.6% 증가했다.",
     "meta": {"metric": "op", "rate": 61.0, "verb": "급증", "fields": ["op", "sales", "yoy"]}},
    {"headline": "도담물산(가상), 3분기 영업이익 17.8% 감소",
     "body": "도담물산(가상)의 3분기 영업이익은 88억원으로 전년 동기 대비 17.8% 줄었다. 매출액은 902억원으로 2.1% 감소했다.",
     "meta": {"metric": "op", "rate": -17.8, "verb": "감소", "fields": ["op", "sales", "yoy"]}},
    {"headline": "청람식품(가상), 3분기 영업이익 66.3% 급감",
     "body": "청람식품(가상)은 3분기 영업이익이 19억원으로 전년 동기보다 66.3% 줄었다고 공시했다. 당기순이익은 11억원이었다.",
     "meta": {"metric": "op", "rate": -66.3, "verb": "급감", "fields": ["op", "net", "yoy"]}},
    {"headline": "나래통신(가상), 3분기 매출 3.5% 소폭 감소",
     "body": "나래통신(가상)의 3분기 매출액은 640억원으로 전년 동기 대비 3.5% 감소했다. 영업이익은 41억원으로 집계됐다.",
     "meta": {"metric": "sales", "rate": -3.5, "verb": "소폭 감소", "fields": ["sales", "op", "yoy"]}},
    {"headline": "보람소프트(가상), 3분기 영업이익 흑자전환… 27억원",
     "body": "보람소프트(가상)는 3분기 영업이익 27억원을 기록해 흑자로 돌아섰다고 공시했다. 전년 동기에는 영업손실 13억원을 냈다. 매출액은 188억원이었다.",
     "meta": {"metric": "op", "rate": None, "verb": "흑자전환", "fields": ["op", "sales", "yoy"]}},
    {"headline": "이음로지스(가상), 3분기 영업이익 적자전환",
     "body": "이음로지스(가상)는 3분기 영업손실 15억원을 내 적자로 돌아섰다. 전년 동기에는 영업이익 22억원을 거뒀다.",
     "meta": {"metric": "op", "rate": None, "verb": "적자전환", "fields": ["op", "yoy"]}},
    {"headline": "새길모터스(가상), 3분기 영업손실 지속… 적자 폭은 줄어",
     "body": "새길모터스(가상)는 3분기 영업손실 34억원을 내 적자가 이어졌다. 다만 전년 동기 영업손실 51억원보다 적자 폭은 줄었다. 매출액은 455억원이었다.",
     "meta": {"metric": "op", "rate": None, "verb": "적자지속", "fields": ["op", "sales", "yoy"]}},
    {"headline": "한빛유통(가상), 3분기 영업이익 34.5% 증가",
     "body": "한빛유통(가상)의 3분기 영업이익은 132억원으로 전년 동기보다 34.5% 늘었다. 매출액은 1,980억원, 당기순이익은 97억원이었다.",
     "meta": {"metric": "op", "rate": 34.5, "verb": "증가", "fields": ["op", "sales", "net", "yoy"]}},
    {"headline": "누리미디어(가상), 3분기 영업이익 8.1% 소폭 증가",
     "body": "누리미디어(가상)는 3분기 영업이익이 58억원으로 전년 동기 대비 8.1% 늘었다. 매출액은 412억원이었다.",
     "meta": {"metric": "op", "rate": 8.1, "verb": "소폭 증가", "fields": ["op", "sales", "yoy"]}},
    {"headline": "단단철강(가상), 3분기 영업이익 41.2% 감소",
     "body": "단단철강(가상)의 3분기 영업이익은 73억원으로 전년 동기보다 41.2% 줄었다. 매출액은 1,104억원으로 9.8% 감소했다.",
     "meta": {"metric": "op", "rate": -41.2, "verb": "감소", "fields": ["op", "sales", "yoy"]}},
    {"headline": "여울바이오(가상), 3분기 매출 112.0% 급증",
     "body": "여울바이오(가상)는 3분기 매출액이 213억원으로 전년 동기보다 112.0% 늘었다고 공시했다. 영업이익은 18억원이었다.",
     "meta": {"metric": "sales", "rate": 112.0, "verb": "급증", "fields": ["sales", "op", "yoy"]}},
    {"headline": "바다에너지(가상), 3분기 영업이익 7.4% 소폭 감소",
     "body": "바다에너지(가상)의 3분기 영업이익은 211억원으로 전년 동기 대비 7.4% 줄었다. 매출액은 2,870억원이었다.",
     "meta": {"metric": "op", "rate": -7.4, "verb": "소폭 감소", "fields": ["op", "sales", "yoy"]}},
    {"headline": "아라제지(가상), 3분기 순이익 54.9% 급감",
     "body": "아라제지(가상)는 3분기 당기순이익이 23억원으로 전년 동기보다 54.9% 줄었다. 영업이익은 41억원, 매출액은 690억원이었다.",
     "meta": {"metric": "net", "rate": -54.9, "verb": "급감", "fields": ["net", "op", "sales", "yoy"]}},
    {"headline": "초록식품(가상) 최대주주, 지분 3.2%p 늘려… 41.5%",
     "body": "초록식품(가상)의 최대주주인 초록홀딩스(가상)가 장내매수로 지분율을 38.3%에서 41.5%로 3.2%포인트 늘렸다고 공시했다.",
     "meta": {"metric": "stake", "rate": 3.2, "verb": "늘려", "fields": ["stake_before", "stake_after", "reason"]}},
    {"headline": "강물전자(가상) 2대 주주, 지분 4.8%p 줄여",
     "body": "강물전자(가상)의 2대 주주인 강물인베스트(가상)가 장내매도로 보유 지분을 13.0%에서 8.2%로 4.8%포인트 줄였다.",
     "meta": {"metric": "stake", "rate": -4.8, "verb": "줄여", "fields": ["stake_before", "stake_after", "reason"]}},
]

FIELD_NAMES = {"sales": "매출액", "op": "영업이익", "net": "당기순이익", "yoy": "전년 동기 비교",
               "stake_before": "변동 전 지분율", "stake_after": "변동 후 지분율", "reason": "변동 사유"}
