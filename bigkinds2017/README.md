# bigkinds2017 — 뉴스 빅데이터로 배운 로봇기자

(주)M-Robo가 2017년 한국언론진흥재단 **뉴스 빅데이터 스타트업 지원사업**에서 빅카인즈(BIG KINDS)의 증권 기사로 가르친
증권뉴스 봇과 기자용 API를 소개합니다. 서비스는 **당시 만들어진 소스코드를 바탕으로 다시 구현한 것**입니다.

소개 페이지: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/

## 문서 다섯 편

| 문서 | 내용 | 바로가기 |
|---|---|---|
| [`01_dilemma`](01_dilemma/) | 개인 투자자의 정보 딜레마 — 데이터·정보·지식, 대형주/중소형주 미스매칭, 사람 기자 계산기 | `#layers` `#dilemma` `#mismatch` `#demo` |
| [`02_teacher`](02_teacher/) | 로봇기자의 선생님, 빅카인즈 — 항목 순위·단위·낱말 경계·제목 틀 학습 | `#step-1`~`#step-4` `#demo` `#ai-check` |
| [`03_newsbot`](03_newsbot/) | 증권뉴스 봇 1·2·3차 — 같은 공시를 세 버전이 쓰는 차이, 지분율 공시 | `#v1` `#v2` `#v3` `#stake` `#demo` |
| [`04_api`](04_api/) | 기자를 위한 API — 데이터 큐레이션, 굿/배드 뉴스 판별(시장 모형) | `#curation` `#goodbad` `#demo` `#api` `#run` |
| [`05_mrobo`](05_mrobo/) | 성과와 그 뒤 이야기, M-Robo 소개(출처 명시) → www.m-robo.com | `#performance` `#future` `#after` `#mrobo` `#source` `#go` |

## 서비스 구조

| 파일 | 역할 |
|---|---|
| `newsbot/data.py` | 가상 기업 6곳, 공시 8건(실적 6·지분 2), 결정론적 일봉, 학습용 예시 기사 18편 |
| `newsbot/learner.py` | 예시 기사에서 항목 순위·금액 단위·증감 낱말 경계(중점)·제목 틀 학습 |
| `newsbot/writer.py` | 증권뉴스 봇 1차(학습 전, 오류 목록 포함)·2차(교정)·3차(기사 형식, 지분율 기사) |
| `newsbot/curation.py` | 기능 1 — 공시 다섯 묶음 분류와 기사 작성용 재료 묶음 |
| `newsbot/eventstudy.py` | 기능 2 — 시장 모형으로 비정상 수익률·CAR를 구해 굿/배드/중립 판정 |
| `newsbot/server.py` | HTTP API (인증키 `X-API-Key` 또는 `?key=`) |
| `newsbot/static.py` | GitHub Pages용 정적 API 사본 `api/v1/` |

```bash
python -m newsbot learn
python -m newsbot write D20171102001 --version 1
python -m newsbot goodbad
python -m newsbot serve --port 8170
curl -H "X-API-Key: demo-key-bigkinds" http://localhost:8170/api/v1/curation/D20171101001
python -m newsbot build-static
python -m unittest discover -s tests
```

## 원자료와 개인정보

- 원 발표 자료(2017, 23쪽)의 발표자 이메일, 팀 구성원 이름·경력, 투자 조건, 실제 회사의 공시 화면은 싣지 않았습니다.
- 언론사 기사 원문은 저작권이 있어 싣지 않고, 연구실이 쓴 가상 예시 기사로 학습을 재현합니다.
- 회사 소개는 [Money-Robo 소개 페이지](https://money-robo.com/home/money-robo-intro/)를 출처로 요약했습니다.
- 데이터는 모두 예시이며 투자 권유가 아닙니다.
