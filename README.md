# mrobo_legacy_03_bigkinds — 뉴스 빅데이터 스타트업 지원사업 2017

(주)M-Robo가 한국언론진흥재단 **뉴스 빅데이터 스타트업 지원사업(2017)**에서 빅카인즈(BIG KINDS)를 활용해 만든
증권뉴스 봇과 기자용 API를 **당시 만들어진 소스코드를 바탕으로 다시 구현**하고, 다섯 편의 문서로 소개합니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/

| 폴더 | 내용 | 소개 |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | 정보 딜레마 → 빅카인즈 학습 → 뉴스봇 1·2·3차 → 기자용 API → 성과와 M-Robo | [열기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

파이썬 3.9 이상, 추가 설치 없음. GitHub Actions에서 push마다 시험합니다.

페이지 그림은 GPT 이미지 API 작업 꾸러미로 받아 `bigkinds2017/tools/place_images.py`로 넣습니다 → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- 데이터는 모두 예시입니다(가상 기업, 시뮬레이션 시세, 연구실이 쓴 예시 기사). 투자 권유가 아닙니다.
- 원 발표 자료의 개인정보(발표자 연락처, 팀 구성원 이름·경력)와 투자 조건은 싣지 않았습니다.
- 회사 소개 출처: [Money-Robo 소개](https://money-robo.com/home/money-robo-intro/) · 회사 사이트: [www.m-robo.com](https://www.m-robo.com/)

소개 페이지는 연구실 식구(박사·조수 하루·주판봇·초파리 연구원·인턴 시아·인턴 모아)가 안내하는 연구실 해설 형식(ai-lab-explainer-plain 1.6)으로 만들었습니다.

---

글 · 안상선 ([ahnboat.xyz](https://ahnboat.xyz/)) · (주)M-Robo
