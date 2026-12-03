# 그림 (빅카인즈 2017) — OpenAI 이미지 API로 받기

요청서: [`tools/image_prompts.json`](tools/image_prompts.json) · 받는 프로그램: [`tools/gen_images.py`](tools/gen_images.py)

페이지에는 그림 자리가 이미 들어 있습니다. 파일이 아직 없으면 그 자리는 보이지 않고, 받는 순간 나타납니다.

| 순서 | id | 저장 위치 | 쓰는 곳 | 장면 |
|---|---|---|---|---|
| 1 | cover_hub | img/cover_hub.webp | 목차 표지 | 신문 더미를 읽는 작은 로봇기자, 박사·하루·주판봇·초파리 |
| 2 | cover_01 | 01_dilemma/img/cover_01.webp | 01 표지 | 큰 빌딩에만 몰린 기자들, 비어 있는 작은 가게들 |
| 3 | cover_02 | 02_teacher/img/cover_02.webp | 02 표지 | 기사 묶음을 나르는 시아, 수직선에 경계를 긋는 모아 |
| 4 | cover_03 | 03_newsbot/img/cover_03.webp | 03 표지 | 1차 → 3차로 말끔해지는 로봇기자 세 대 |
| 5 | cover_04 | 04_api/img/cover_04.webp | 04 표지 | 데이터 택배를 건네는 시아, 주가 그래프를 가리키는 초파리 |
| 6 | cover_05 | 05_mrobo/img/cover_05.webp | 05 표지 | 도시의 뉴스 전광판을 바라보는 연구실 식구 여섯 |
| 7 | scene_03_moa_notes | 03_newsbot/img/scene_v1_errors.webp | 03 `#v1` | 1차 봇의 오류를 노트에 모으는 모아 |
| 8 | scene_04_rain | 04_api/img/scene_goodbad_rain.webp | 04 `#goodbad` | 모두 조금 젖은 날 혼자 흠뻑 젖은 사람(비정상 수익률 비유) |

모든 지시문에 공통으로 붙는 것: 고해상도로 직접 그린 촘촘한 16비트 RPG 픽셀아트, 흰 배경, 글자·로고·실제 신문 이름 없음,
연구실 식구 기본 그림(`assets/chars`)을 참고 그림으로 함께 보내 생김새를 맞춤.

규격: 표지 1600×900 WebP 220 KB 이하 · 장면 1200×800 WebP 180 KB 이하 · 표지마다 800×450 썸네일(`img/thumb/`, 공유 미리보기와 포트폴리오 카드용).

## 방법 1 · 내 컴퓨터에서

```bash
cd mrobo_legacy_03_bigkinds/bigkinds2017
pip install openai pillow
export OPENAI_API_KEY=sk-...                      # PowerShell: $env:OPENAI_API_KEY="sk-..."
python tools/gen_images.py --dry-run              # 보낼 지시문 확인 (돈 안 듦)
python tools/gen_images.py --only cover_hub       # 표지 하나 먼저 받아 그림체 확인
python tools/gen_images.py                        # 나머지 모두 (있는 것은 건너뜀)
python tools/gen_images.py --only cover_03 --force   # 마음에 안 드는 것만 다시
```

모델은 `--model`(기본 `gpt-image-1`) 또는 환경 변수 `OPENAI_IMAGE_MODEL`로 바꿉니다. 받은 뒤 `git add bigkinds2017 && git commit && git push`.

## 방법 2 · GitHub Actions에서

1. 저장소 Settings → Secrets and variables → Actions → New repository secret: 이름 `OPENAI_API_KEY`
2. Actions 탭 → 「그림 받기 (OpenAI 이미지 API)」 → Run workflow
3. `only`에 `cover_hub`를 넣어 먼저 하나 받고, 괜찮으면 only를 비우고 다시 실행해 나머지를 받습니다. 받은 그림은 워크플로가 커밋합니다.

## 그림체 확인 기준
- 2배로 확대해도 얼굴·손·소품이 세밀할 것(큰 네모 블록이면 `--force`로 다시)
- 캐릭터 생김새가 기본 그림과 같을 것, 그림 속 글자·숫자·로고가 없을 것
- 아웃트로(05 표지)는 밝고 희망적인 분위기
