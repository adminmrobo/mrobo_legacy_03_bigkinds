**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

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

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="en"></a>

# mrobo_legacy_03_bigkinds — News Big Data Startup Support Program 2017

A stock news bot and journalist API that M-Robo Inc. built using BigKinds (BIG KINDS) in the **Korea Press Foundation News Big Data Startup Support Program (2017)**
are **re-implemented based on the source code created at the time**, and introduced in five documents.

Introduction page: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html

| Folder | Content | Introduction |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | Information dilemma → learning from BigKinds → news bot 1st·2nd·3rd → journalist API → results and M-Robo | [Open](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

Python 3.9 or later, no additional installation. Tests run on every push via GitHub Actions.

Page images are received as a GPT image API work package and placed with `bigkinds2017/tools/place_images.py` → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- All data are examples (fictional companies, simulated prices, sample articles written by the lab). They do not constitute investment advice.
- Personal information from the original presentation material (presenter contact, team member names and careers) and investment terms are not included.
- Company introduction source: [Money-Robo introduction](https://money-robo.com/home/money-robo-intro/) · Company site: [www.m-robo.com](https://www.m-robo.com/)

The introduction pages use the lab-explainer format (ai-lab-explainer-plain 1.6), guided by the lab members (the Doctor, assistant Haru, AbaBot, the Fruit Fly Researcher, Intern Sia, and Intern Moa).

---

Written by Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · M-Robo Inc.

## Language

This series is available in the original Korean and six translations.

- How to choose: Pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Automatic switching: On first visiting a Korean page, if the browser language is a supported language, it switches to that language version. Opening a translation address opens it as is.
- Append something like `?lang=en` to the address to open it directly in that language.
- Language version files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="zh"></a>

# mrobo_legacy_03_bigkinds — 新闻大数据初创企业支援项目 2017

(株)M-Robo 在韩国新闻振兴财团 **新闻大数据初创企业支援项目（2017）**中，借助 BIG KINDS 制作的
证券新闻机器人与记者用 API **依据当时制作的源代码重新实现**，并以五篇文档予以介绍。

介绍页：https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html

| 文件夹 | 内容 | 介绍 |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | 信息困境 → BIG KINDS 学习 → 新闻机器人第1·2·3次 → 记者用 API → 成果与 M-Robo | [打开](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

需要 Python 3.9 以上，无需额外安装。每次 push 时在 GitHub Actions 上进行测试。

页面图片以 GPT 图像 API 工作包接收，并用 `bigkinds2017/tools/place_images.py` 放入 → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- 数据均为示例（虚构企业、模拟行情、实验室撰写的示例新闻）。不构成投资建议。
- 原发表资料中的个人信息（发表人联系方式、团队成员姓名·履历）与投资条件均未收录。
- 公司介绍出处：[Money-Robo 介绍](https://money-robo.com/home/money-robo-intro/) · 公司网站：[www.m-robo.com](https://www.m-robo.com/)

介绍页以实验室成员（博士、助手哈鲁、算盘宝、果蝇研究员、实习生西娅、实习生茉雅）引导的实验室讲解形式（ai-lab-explainer-plain 1.6）制作。

---

撰文 · 安商善（[ahnboat.xyz](https://ahnboat.xyz/)）· (株)M-Robo

## 语言

本系列可以韩语原文与六种外语版本阅读。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角 🌐 横幅中选择。所选语言会记入浏览器。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持语言，则会切换到该语言版本。以译文地址进入则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html` 格式。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ja"></a>

# mrobo_legacy_03_bigkinds — ニュース・ビッグデータスタートアップ支援事業 2017

(株)M-Robo が韓国言論振興財団の**ニュース・ビッグデータスタートアップ支援事業(2017)**で BIGKINDS(ビッグカインズ)を活用して作った
証券ニュースボットと記者用 API を、**当時作られたソースコードを基に再実装**し、5編のドキュメントで紹介します。

紹介ページ: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html

| フォルダ | 内容 | 紹介 |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | 情報のジレンマ → BIGKINDS 学習 → ニュースボット1・2・3次 → 記者用 API → 成果と M-Robo | [開く](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

Python 3.9 以上、追加インストールなし。GitHub Actions で push のたびにテストします。

ページの画像は GPT 画像 API の作業パッケージで受け取り、`bigkinds2017/tools/place_images.py` で入れます → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- データはすべて例示です(架空企業、シミュレーション相場、研究室が書いた例示記事)。投資の勧誘ではありません。
- 原発表資料の個人情報(発表者の連絡先、チームメンバーの氏名・経歴)と投資条件は載せていません。
- 会社紹介の出典: [Money-Robo 紹介](https://money-robo.com/home/money-robo-intro/) · 会社サイト: [www.m-robo.com](https://www.m-robo.com/)

紹介ページは研究室の仲間(博士・助手ハル・アバボット・ショウジョウバエ研究員・インターンのシア・インターンのモア)が案内する研究室解説形式(ai-lab-explainer-plain 1.6)で作りました。

---

執筆 · アン・サンソン ([ahnboat.xyz](https://ahnboat.xyz/)) · (株)M-Robo

## 言語

このシリーズは韓国語の原本と外国語版6種で見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="uz"></a>

# mrobo_legacy_03_bigkinds — Yangiliklar big data startap qo‘llab-quvvatlash dasturi 2017

(Ltd.) M-Robo Koreya Press Foundation **Yangiliklar big data startap qo‘llab-quvvatlash dasturi (2017)** doirasida BIG KINDS (BIG KINDS) yordamida yaratgan
fond yangiliklari boti va jurnalist uchun API’ni **o‘sha vaqtda yaratilgan manba kodi asosida qayta amalga oshirib** besh qism hujjat bilan tanishtiramiz.

Tanishtiruv sahifasi: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html

| Papka | Mazmun | Tanishtiruv |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | Axborot ikkilanishi → BIG KINDS’da o‘qitish → yangilik boti 1·2·3 → jurnalist uchun API → natijalar va M-Robo | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

Python 3.9 yoki undan yuqori, qo‘shimcha o‘rnatish yo‘q. GitHub Actions har push’da test qiladi.

Sahifa rasmlari GPT rasm API ish paketi orqali olinadi va `bigkinds2017/tools/place_images.py` bilan joylanadi → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- Ma’lumotlar namunaviy (xayoliy kompaniya, simulyatsiya qilingan narx, laboratoriya yozgan namunaviy maqolalar). Investitsiya tavsiyasi emas.
- Asl taqdimotdagi shaxsiy ma’lumotlar (muallif aloqasi, jamoa a’zolarining ismi va tajribasi) va investitsiya shartlari kiritilmagan.
- Kompaniya tanishtiruvi manbasi: [Money-Robo tanishtiruvi](https://money-robo.com/home/money-robo-intro/) · Kompaniya sayti: [www.m-robo.com](https://www.m-robo.com/)

Sahifalar laboratoriya a’zolari (doktor, yordamchi Haru, AbaBot, meva pashshasi tadqiqotchisi, stajyor Sia, stajyor Moa) tomonidan tushuntiriladigan laboratoriya sharh shaklida yaratilgan (ai-lab-explainer-plain 1.6).

---

Muallif · Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · (Ltd.) M-Robo

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirilganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi versiyaga o‘tiladi. Tarjima manzili bilan kirilsa, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="ru"></a>

# mrobo_legacy_03_bigkinds — Программа поддержки стартапов по большим данным новостей 2017

Проект (ООО)M-Robo, созданный в рамках **программы поддержки стартапов по большим данным новостей (2017)** Фонда развития журналистики Кореи с использованием BIG KINDS:
бот биржевых новостей и API для журналистов **переработаны заново на основе исходного кода того времени** и описаны в пяти документах.

Страница описания: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html

| Папка | Содержание | Описание |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | Дилемма информации → обучение на BIG KINDS → боты новостей 1·2·3 → API для журналистов → итоги и M-Robo | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

Python 3.9 или новее, дополнительных установок не требуется. Тесты запускаются на GitHub Actions при каждом push.

Изображения страниц получены пакетом задач для API изображений GPT и вставляются скриптом `bigkinds2017/tools/place_images.py` → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- Все данные примерные (вымышленные компании, симулированные котировки, примерные статьи, написанные лабораторией). Это не инвестиционная рекомендация.
- Персональные данные из исходного материала (контакты докладчика, имена и опыт членов команды) и инвестиционные условия не включены.
- Источник описания компании: [Описание Money-Robo](https://money-robo.com/home/money-robo-intro/) · Сайт компании: [www.m-robo.com](https://www.m-robo.com/)

Страница описания оформлена в формате лабораторного пояснения (ai-lab-explainer-plain 1.6), где членов лаборатории (доктор, ассистентка Хару, АбаБот, исследователь-дрозофила, стажёрки Сия и Моа) ведут по теме.

---

Автор — Ан Сансон ([ahnboat.xyz](https://ahnboat.xyz/)) · (ООО)M-Robo

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных языках.

- Выбор языка: в верхнем меню нажмите 🌐 в списке языков или в баннере 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы открыли адрес перевода, страница открывается как есть.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en`.
- Файлы переводов имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->

---

<a id="vi"></a>

# mrobo_legacy_03_bigkinds — Dự án hỗ trợ khởi nghiệp dữ liệu lớn tin tức 2017

Created by M-Robo Co., Ltd. using BIG KINDS in the **Korea Press Foundation News Big Data Startup Support Program (2017)**
được **tái hiện dựa trên mã nguồn đã được tạo ra lúc đó** và giới thiệu qua năm tài liệu.

Trang giới thiệu: https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html

| Thư mục | Nội dung | Giới thiệu |
|---|---|---|
| [`bigkinds2017`](bigkinds2017/) | Lo lắng thông tin → BigKinds học → Bot tin tức 1·2·3 → API cho phóng viên → Kết quả và M-Robo | [Mở](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/bigkinds2017/) |

```bash
cd bigkinds2017 && python -m newsbot serve --port 8170   # X-API-Key: demo-key-bigkinds
python -m unittest discover -s tests
```

Python 3.9 trở lên, không cần cài thêm. Chạy kiểm thử mỗi lần push trên GitHub Actions.

Hình ảnh trang được nhận qua gói công việc API ảnh GPT và đưa vào bằng `bigkinds2017/tools/place_images.py` → [`bigkinds2017/IMAGES.md`](bigkinds2017/IMAGES.md)

- Dữ liệu đều là ví dụ (công ty giả định, giá mô phỏng, bài báo ví dụ do phòng thí nghiệm soạn). Không phải khuyến nghị đầu tư.
- Không đưa thông tin cá nhân trong tài liệu gốc (liên lạc người trình bày, tên và kinh nghiệm thành viên nhóm) và điều kiện đầu tư.
- Nguồn giới thiệu công ty: [Giới thiệu Money-Robo](https://money-robo.com/home/money-robo-intro/) · Trang công ty: [www.m-robo.com](https://www.m-robo.com/)

Trang giới thiệu được làm theo hình thức giải thích của phòng thí nghiệm, do các thành viên (Tiến sĩ, trợ lý Haru, AbaBot, Nhà nghiên cứu Ruồi giấm, thực tập sinh Sia, thực tập sinh Moa) hướng dẫn (ai-lab-explainer-plain 1.6).

---

Written by Ahn Sangsun ([ahnboat.xyz](https://ahnboat.xyz/)) · M-Robo Co., Ltd.

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/mrobo_legacy_03_bigkinds/index.vi.html) |
<!-- /i18n:langtable -->
