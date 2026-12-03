#!/usr/bin/env python3
"""GPT 이미지 꾸러미에서 받아 온 out/ 폴더의 그림을 페이지 자리에 넣는다.

실행:  python tools/place_images.py <out 폴더 또는 out.zip>
규격:  표지 1600×900 WebP(220 KB 이하) + 800×450 썸네일(img/thumb/) · 본문 1200×675 WebP(180 KB 이하)
페이지에는 그림 자리가 이미 있어, 파일이 생기면 바로 보인다(없으면 자리가 숨는다).
"""
import io
import os
import sys
import zipfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # bigkinds2017/
PLACE = {  # 키 → (저장 위치, 종류)
    "cover_hub": ("img/cover_hub.webp", "cover"),
    "cover_01": ("01_dilemma/img/cover_01.webp", "cover"),
    "cover_02": ("02_teacher/img/cover_02.webp", "cover"),
    "cover_03": ("03_newsbot/img/cover_03.webp", "cover"),
    "cover_04": ("04_api/img/cover_04.webp", "cover"),
    "cover_05": ("05_mrobo/img/cover_05.webp", "cover"),
    "s01_layers": ("01_dilemma/img/s01_layers.webp", "scene"),
    "s01_dilemma": ("01_dilemma/img/s01_dilemma.webp", "scene"),
    "s02_corpus": ("02_teacher/img/s02_corpus.webp", "scene"),
    "s02_numberline": ("02_teacher/img/s02_numberline.webp", "scene"),
    "s03_v1errors": ("03_newsbot/img/s03_v1errors.webp", "scene"),
    "s03_v3article": ("03_newsbot/img/s03_v3article.webp", "scene"),
    "s04_parcel": ("04_api/img/s04_parcel.webp", "scene"),
    "s04_rain": ("04_api/img/s04_rain.webp", "scene"),
}
SPEC = {"cover": ((1600, 900), 220_000), "scene": ((1200, 675), 180_000)}
THUMB = ((800, 450), 90_000)


def fit(im, size):
    """가운데를 기준으로 목표 비율에 맞게 자른 뒤 LANCZOS로 크기를 맞춘다."""
    from PIL import Image
    W, H = size
    w, h = im.size
    if w / h > W / H:
        nw = round(h * W / H)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w / h < W / H:
        nh = round(w * H / W)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize(size, Image.LANCZOS)


def save(im, path, cap):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for q in (90, 86, 82, 78, 74, 70, 65, 60):
        b = io.BytesIO()
        im.save(b, "WEBP", quality=q, method=6)
        if b.tell() <= cap or q == 60:
            open(path, "wb").write(b.getvalue())
            return q, b.tell()


def sources(arg):
    if arg.lower().endswith(".zip"):
        z = zipfile.ZipFile(arg)
        for n in z.namelist():
            k = os.path.splitext(os.path.basename(n))[0]
            if k in PLACE:
                yield k, z.read(n)
    else:
        for n in sorted(os.listdir(arg)):
            k = os.path.splitext(n)[0]
            if k in PLACE:
                yield k, open(os.path.join(arg, n), "rb").read()


def main():
    from PIL import Image
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    done = set()
    for k, raw in sources(sys.argv[1]):
        rel, kind = PLACE[k]
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        size, cap = SPEC[kind]
        q, n = save(fit(im, size), os.path.join(BASE, rel), cap)
        msg = "%-15s → %s (%d×%d, %d KB)" % (k, rel, size[0], size[1], n // 1024)
        if kind == "cover":
            save(fit(im, THUMB[0]), os.path.join(BASE, "img", "thumb", os.path.basename(rel)), THUMB[1])
            msg += " + img/thumb/"
        print(msg)
        done.add(k)
    left = [k for k in PLACE if k not in done]
    print("넣은 그림 %d장" % len(done) + (" · 아직 없음: " + ", ".join(left) if left else " · 전부 완료"))


if __name__ == "__main__":
    main()
