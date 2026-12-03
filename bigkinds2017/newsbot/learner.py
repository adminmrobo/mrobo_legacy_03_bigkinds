"""빅카인즈 학습 단계 재현 — 예시 기사 묶음에서 「무엇을」「어떻게」 쓰는지 배운다.

1) 무엇을: 기사에 자주 나오는 항목(영업이익·매출액…)의 순위
2) 어떻게(단위): 기사가 쓰는 금액 단위(억원)와 비율 표기(%, %포인트)
3) 어떻게(낱말): 증감률 크기에 따라 고르는 낱말(급증·증가·소폭 증가…)의 경계값
4) 어떻게(틀): 회사 이름과 숫자를 빈자리로 바꾼 제목 틀과 그 빈도
조사(은/는, 이/가)는 학습이 아니라 받침 규칙으로 처리한다(writer.josa).
"""
import re
from collections import Counter

from .data import CORPUS, FIELD_NAMES

RATE_WORDS = ["급감", "감소", "소폭 감소", "소폭 증가", "증가", "급증"]  # 작은 값 → 큰 값 순서
SIGN_WORDS = ["흑자전환", "적자전환", "적자지속"]

NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
NAME = re.compile(r"^[^\s,]+?\(가상\)")


def template(headline):
    """회사 이름 → {회사}, 숫자 → {N} 으로 바꿔 제목의 틀을 얻는다."""
    t = NAME.sub("{회사}", headline)
    return NUM.sub("{N}", t)


def learn(corpus=None):
    corpus = corpus or CORPUS
    fields = Counter(f for a in corpus for f in a["meta"]["fields"] if f != "yoy")
    text = " ".join(a["headline"] + " " + a["body"] for a in corpus)
    units = {"억원": text.count("억원"), "백만원": text.count("백만원"), "%포인트·%p": text.count("%포인트") + text.count("%p")}

    # 낱말별로 관찰된 증감률 범위
    spans = {}
    for a in corpus:
        m = a["meta"]
        if m["metric"] != "stake" and m["rate"] is not None and m["verb"] in RATE_WORDS:
            lo, hi = spans.get(m["verb"], (m["rate"], m["rate"]))
            spans[m["verb"]] = (min(lo, m["rate"]), max(hi, m["rate"]))
    words = [w for w in RATE_WORDS if w in spans]
    cuts = []
    for lower, upper in zip(words, words[1:]):
        # 아래 낱말의 가장 큰 값과 위 낱말의 가장 작은 값의 한가운데를 경계로 삼는다
        cuts.append({"below": lower, "above": upper,
                     "at": round((spans[lower][1] + spans[upper][0]) / 2, 2)})
    signs = sorted({a["meta"]["verb"] for a in corpus if a["meta"]["verb"] in SIGN_WORDS})
    tmpl = Counter(template(a["headline"]) for a in corpus)
    return {
        "articles": len(corpus),
        "field_rank": [{"field": f, "name": FIELD_NAMES[f], "count": n} for f, n in fields.most_common()],
        "units": units,
        "unit": max(("억원", "백만원"), key=lambda u: units[u]),
        "words": words,
        "spans": {w: {"min": spans[w][0], "max": spans[w][1]} for w in words},
        "cuts": cuts,
        "sign_words": signs,
        "templates": [{"template": t, "count": n} for t, n in tmpl.most_common()],
    }


def word_for(rate, model):
    """학습한 경계값으로 증감률에 맞는 낱말을 고른다."""
    if not model["cuts"]:
        return model["words"][0] if model["words"] else ("증가" if rate >= 0 else "감소")
    w = model["cuts"][0]["below"]
    for c in model["cuts"]:
        if rate >= c["at"]:
            w = c["above"]
    return w


def learn_partial(n):
    """앞에서부터 n편만 보고 배운 모델(학습량에 따라 경계값이 어떻게 바뀌는지 보여 주기용)."""
    return learn(CORPUS[:n])
