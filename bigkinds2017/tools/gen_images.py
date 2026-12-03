#!/usr/bin/env python3
"""빅카인즈 2017 페이지 그림을 OpenAI 이미지 API로 받아 페이지 규격으로 넣는다.

준비:  pip install openai pillow
       export OPENAI_API_KEY=sk-...        (Windows PowerShell: $env:OPENAI_API_KEY="sk-...")
실행:  python tools/gen_images.py --dry-run          # 보낼 지시문만 확인
       python tools/gen_images.py --only cover_hub   # 표지 하나 먼저 받아 그림체 확인
       python tools/gen_images.py                    # 나머지 모두 (이미 있는 것은 건너뜀)
       python tools/gen_images.py --only cover_03 --force   # 마음에 안 드는 것만 다시
       python tools/gen_images.py --from-raw         # API 없이 받아 둔 원본(raw)으로 규격만 다시

규격(연구실 스킬): 표지 1600×900 WebP 220 KB 이하, 장면 1200×800 WebP 180 KB 이하,
목차·카드용 썸네일 800×450(표지에서 자름). 원본 PNG는 tools/raw/ 에 남는다(저장소에는 올리지 않음).
작업 폴더는 bigkinds2017/ 이다(이 파일 기준 한 단계 위).
"""
import argparse
import base64
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)                       # bigkinds2017/
CHARS = os.path.join(os.path.dirname(BASE), "assets", "chars")
RAW = os.path.join(HERE, "raw")
SPEC = {"cover": ((1600, 900), 220_000), "scene": ((1200, 800), 180_000)}
THUMB = ((800, 450), 90_000)


def load():
    with open(os.path.join(HERE, "image_prompts.json"), encoding="utf-8") as f:
        return json.load(f)


def full_prompt(cfg, item):
    who = [cfg["characters"][r.split("_")[0]] for r in item["refs"] if r.split("_")[0] in cfg["characters"]]
    return (item["prompt"] + "\n\nCharacters (match the attached reference images exactly): " + "; ".join(who) +
            ".\n\nStyle: " + cfg["style"] +
            "\nComposition: wide landscape, important figures kept away from the outer 8% so the picture can be cropped to 16:9.")


def fit(im, size):
    """가운데를 기준으로 목표 비율에 맞게 자른 뒤 LANCZOS로 크기를 맞춘다."""
    from PIL import Image
    W, H = size
    w, h = im.size
    if w / h > W / H:
        nw = int(h * W / H)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w * H / W)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize(size, Image.LANCZOS)


def save_webp(im, path, cap):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for q in (90, 86, 82, 78, 74, 70, 65, 60):
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= cap or q == 60:
            open(path, "wb").write(buf.getvalue())
            return q, buf.tell()


def process(item, png_bytes):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    size, cap = SPEC[item["kind"]]
    out = os.path.join(BASE, item["out"])
    q, n = save_webp(fit(im, size), out, cap)
    msg = "%s → %s (%d×%d, q%d, %d KB)" % (item["id"], item["out"], size[0], size[1], q, n // 1024)
    if item["kind"] == "cover":
        t = os.path.join(BASE, "img", "thumb", os.path.basename(item["out"]))
        save_webp(fit(im, THUMB[0]), t, THUMB[1])
        msg += " + 썸네일 img/thumb/" + os.path.basename(item["out"])
    print(msg)


def generate(client, cfg, item, model, quality):
    files = []
    for r in item["refs"]:
        p = os.path.join(CHARS, r + ".webp")
        if not os.path.exists(p):
            sys.exit("기본 그림이 없습니다: " + p)
        files.append(open(p, "rb"))
    try:
        res = client.images.edit(model=model, image=files, prompt=full_prompt(cfg, item),
                                 size="1536x1024", quality=quality, n=1)
    finally:
        for f in files:
            f.close()
    d = res.data[0]
    if getattr(d, "b64_json", None):
        return base64.b64decode(d.b64_json)
    import urllib.request
    return urllib.request.urlopen(d.url).read()


def main():
    ap = argparse.ArgumentParser(description="빅카인즈 2017 그림 받기 (OpenAI 이미지 API)")
    ap.add_argument("--only", nargs="*", help="받을 그림 id (여러 개 가능)")
    ap.add_argument("--model", default=os.environ.get("OPENAI_IMAGE_MODEL", "gpt-image-1"))
    ap.add_argument("--quality", default="high", choices=["low", "medium", "high", "auto"])
    ap.add_argument("--force", action="store_true", help="이미 있는 그림도 다시 받기")
    ap.add_argument("--dry-run", action="store_true", help="API를 부르지 않고 지시문만 보기")
    ap.add_argument("--from-raw", action="store_true", help="tools/raw/의 원본으로 규격만 다시 만들기")
    a = ap.parse_args()
    cfg = load()
    items = sorted(cfg["images"], key=lambda x: x["order"])
    if a.only:
        items = [x for x in items if x["id"] in a.only]
        if not items:
            sys.exit("그런 id가 없습니다. 가능한 id: " + ", ".join(x["id"] for x in cfg["images"]))
    if a.dry_run:
        for it in items:
            print("=" * 70, "\n[%s] → %s  참고 그림: %s\n" % (it["id"], it["out"], ", ".join(it["refs"])))
            print(full_prompt(cfg, it))
        return
    client = None
    os.makedirs(RAW, exist_ok=True)
    for it in items:
        raw = os.path.join(RAW, it["id"] + ".png")
        if a.from_raw:
            if os.path.exists(raw):
                process(it, open(raw, "rb").read())
            continue
        if os.path.exists(os.path.join(BASE, it["out"])) and not a.force:
            print("건너뜀(이미 있음):", it["id"])
            continue
        if client is None:
            if not os.environ.get("OPENAI_API_KEY"):
                sys.exit("OPENAI_API_KEY 환경 변수가 없습니다.")
            from openai import OpenAI
            client = OpenAI()
        print("요청 중:", it["id"], "(%s, %s)" % (a.model, a.quality), flush=True)
        png = generate(client, cfg, it, a.model, a.quality)
        open(raw, "wb").write(png)
        process(it, png)
    print("끝. 페이지를 새로 고치면 표지·장면 자리에 그림이 나타납니다.")


if __name__ == "__main__":
    main()
