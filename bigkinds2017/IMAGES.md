# 그림 (빅카인즈 2017) — GPT 이미지 API 작업 꾸러미로 받기

그림은 저장소 밖의 작업 꾸러미(`bigkinds2017_GPT_images_14.zip`, 참고 그림 포함 · 비공개)로 내 컴퓨터에서 받고,
받아 온 `out/` 폴더를 [`tools/place_images.py`](tools/place_images.py)로 페이지 자리에 넣습니다.

```bash
python gpt_images.py . --limit 2          # 꾸러미 폴더에서: 표지 2장 시험
python gpt_images.py .                    # 나머지
cd mrobo_legacy_03_bigkinds/bigkinds2017
python tools/place_images.py <out 폴더 또는 out.zip>
```

페이지에는 그림 자리가 이미 들어 있습니다. 파일이 없으면 그 자리는 숨고, 넣는 순간 나타납니다.

| 키 | 저장 위치 | 쓰는 곳 | 장면 |
|---|---|---|---|
| cover_hub | img/cover_hub.webp | 목차 표지 | 신문 더미를 읽는 뉴스봇, 박사·하루·주판봇·초파리 |
| cover_01 | 01_dilemma/img/cover_01.webp | 01 표지 | 큰 빌딩에만 몰린 기자들, 비어 있는 작은 가게들 |
| cover_02 | 02_teacher/img/cover_02.webp | 02 표지 | 기사를 나르는 시아, 수직선에 경계를 긋는 모아 |
| cover_03 | 03_newsbot/img/cover_03.webp | 03 표지 | 1차 → 3차로 말끔해지는 뉴스봇 세 대 |
| cover_04 | 04_api/img/cover_04.webp | 04 표지 | 데이터 택배를 건네는 시아, 그래프를 가리키는 초파리 |
| cover_05 | 05_mrobo/img/cover_05.webp | 05 표지 | 도시 전광판을 바라보는 연구실 식구 여섯 |
| s01_layers | 01_dilemma/img/s01_layers.webp | 01 `#layers` | 체온계 → 열이 있다 → 쉬자 |
| s01_dilemma | 01_dilemma/img/s01_dilemma.webp | 01 `#dilemma` | 두꺼운 책 문과 반짝이는 노점 사이 빈 받침대 |
| s02_corpus | 02_teacher/img/s02_corpus.webp | 02 `#step-1` | 기사를 분류하는 시아, 세어 모으는 모아 |
| s02_numberline | 02_teacher/img/s02_numberline.webp | 02 `#step-3` | 두 점 한가운데에 경계를 긋는 모아 |
| s03_v1errors | 03_newsbot/img/s03_v1errors.webp | 03 `#v1` | 1차 봇의 오류를 노트에 모으는 모아와 초파리 |
| s03_v3article | 03_newsbot/img/s03_v3article.webp | 03 `#v3` | 3차 봇이 내민 말끔한 기사 |
| s04_parcel | 04_api/img/s04_parcel.webp | 04 `#curation` | 나뉜 택배 상자에 재료를 담는 시아 |
| s04_rain | 04_api/img/s04_rain.webp | 04 `#goodbad` | 혼자 흠뻑 젖은 사람(비정상 수익률 비유) |

규격: 표지 1600×900 WebP 220 KB 이하와 800×450 썸네일(`img/thumb/`, 공유 미리보기·포트폴리오 카드용) · 본문 1200×675 WebP 180 KB 이하.
화풍: 16비트 RPG 픽셀아트, 밝은 흰 벽 연구실, 연구실 식구 시트를 참고 그림으로 함께 보냄, 그림 속 글자·로고 없음.
