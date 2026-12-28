# 고도 은평본점 공식 홈페이지 — GitHub Pages 배포 안내 (v6 · 2026-12-28)

이 저장소는 **그대로 GitHub Pages에 올려 서비스하는 정적 사이트**입니다. 서버·빌드 과정·시트 연동이 없습니다.

- 배포 주소: **https://mjlee132t-coder.github.io/godo-eunpyeong/**
- 저장소: **https://github.com/mjlee132t-coder/godo-eunpyeong** (공개 저장소)
- 배포 방식: `main` 브랜치 / 루트(`/`) → GitHub Pages (Deploy from a branch). `.nojekyll`이 있어 Jekyll 처리 없이 정적 파일을 그대로 서빙합니다.

---

## 폴더 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 공식 홈페이지 본문 1장 (Restaurant·FAQPage JSON-LD 2블록 포함) |
| `llms.txt` | AI 검색(ChatGPT·Perplexity·Claude 등)용 요약 문서 |
| `robots.txt` | 검색·AI 봇 허용 목록 + `Sitemap:` 주소 |
| `sitemap.xml` | 사이트맵 (`lastmod 2026-12-28`) |
| `googlebdadd93839c4efd3.html` | Google Search Console 소유권 확인 파일 (그대로 두세요) |
| `og.png`, `images/` | 대표 이미지·사진·아이콘 (사이트는 `./images/...` 상대경로만 사용) |
| `.nojekyll` | GitHub Pages가 Jekyll 처리를 건너뛰게 하는 빈 파일 |
| `tools/set_site_url.py` | 사이트 기본 주소 일괄 변경 도우미 (주소를 옮길 때만 사용) |
| `README_DEPLOY.md` | 이 안내 문서 (사이트에는 링크되지 않음) |

---

## 배포 확인 체크리스트

`<BASE>` = `https://mjlee132t-coder.github.io/godo-eunpyeong/`

| 확인 | 주소 | 기대 결과 |
|---|---|---|
| 홈 | `<BASE>` | 페이지가 열리고 `숯불 위에서 완성되는 고기` 히어로·예약 안내 박스·리뷰 3,898건 표시 |
| 소스 | `<BASE>`에서 `Ctrl+U` | `canonical`·`og:url`·JSON-LD `@id`가 `<BASE>`로 시작 |
| llms | `<BASE>llms.txt` | `확인일: 2026-12-28`, `리뷰 3,898건`, `1~12명 네이버 예약 바로확정` 보임 |
| robots | `<BASE>robots.txt` | `OAI-SearchBot`·`ChatGPT-User`·`GPTBot`·`PerplexityBot`·`ClaudeBot`·`Googlebot`·`Yeti` + `Sitemap: <BASE>sitemap.xml` |
| sitemap | `<BASE>sitemap.xml` | `<loc><BASE></loc>` · `<lastmod>2026-12-28</lastmod>` |
| 구글 확인 파일 | `<BASE>googlebdadd93839c4efd3.html` | `google-site-verification: googlebdadd93839c4efd3.html` |
| 대표 사진 | `<BASE>images/godo-entrance.jpg` | 사진 표시 (상대경로 `./images/` 확인) |

> GitHub Pages는 주소 대소문자를 구분합니다. 파일·폴더 이름을 바꾸지 마세요. (모두 소문자)

---

## Google Search Console 등록

1. https://search.google.com/search-console 접속 → 왼쪽 속성 선택의 **+ 속성 추가**
2. **URL 접두어**에 `<BASE>` 입력 → **계속**
3. **HTML 파일** 확인 방식 선택 → `googlebdadd93839c4efd3.html`이 이미 사이트 루트에 있으므로 **확인** 버튼만 누르면 통과합니다.
   (다른 토큰 파일을 요구하면 그 파일을 이 폴더에 받아 두고 커밋하면 됩니다.)
4. **Sitemaps** → 새 사이트맵 추가: `sitemap.xml` 입력 → **제출**
5. 상단 검색창 **URL 검사** → `<BASE>` 입력 → **색인 생성 요청**
6. `site:mjlee132t-coder.github.io/godo-eunpyeong` 검색으로 색인 여부 확인 (색인은 보통 며칠~몇 주 걸립니다)

---

## 매일/주기 갱신할 때

이 페이지는 "확인일이 찍히는 매일 갱신 페이지"를 전제로 합니다. 리뷰 수·확인일을 바꿀 때는 아래 곳을 **함께** 고친 뒤 커밋·푸시하세요. (GitHub 웹에서 파일을 직접 편집해도 됩니다. 반영까지 1~2분)

| 파일 | 바꾸는 곳 |
|---|---|
| `index.html` | ① 히어로 `<p class="note">확인일 2026-12-28 · 네이버 리뷰 3,898건 · 평점 4.88` ② 리뷰 섹션 lead `확인일 2026-12-28: 평점 4.88 · 리뷰 3,898건` ③ 리뷰 카드 `리뷰 <b>3,898</b>건`·`방문자 리뷰 <b>3,470</b>건`·`키워드·별점 리뷰 <b>290</b>건`·`확인일 2026-12-28 기준` ④ 리뷰 하단 출처 문단 ⑤ 푸터 `확인일 2026-12-28` ⑥ JSON-LD: `dateModified`, `additionalProperty`의 `확인일`·`네이버 플레이스 평점`·`네이버 리뷰 수`·`네이버 예약 평점` |
| `llms.txt` | 요약문 끝 `(확인일: 2026-12-28)`, `## 기본 정보`의 `- 확인일:`, `## 영업시간·예약`의 `예약(확인일: …)`, `## 리뷰 통계 (… 확인일 2026-12-28)` 아래 수치 3줄, `## 기준일` |
| `sitemap.xml` | `<lastmod>` |

> `‘이런 점이 좋았어요’` 키워드 표·강점 TOP 15는 **2026-12-13 수집 표본** 기준이라 그대로 두고 날짜 표기(2026-12-13)도 유지했습니다. 나중에 이 통계를 새로 수집하면 함께 바꾸세요.

---

## 참고

- GitHub Pages 무료(공개 저장소) — 배포 횟수·대역폭 제한 걱정 없이 매일 갱신할 수 있습니다.
- 이 팩은 v6(2026-12-28 확인일·리뷰 3,898건 반영, 입구 사진 alt의 옛 표기 제거, 예약 안내 문구 전면 배치)입니다.
- 서버가 하는 일이 없어 유지비가 들지 않으며, `index.html`·`llms.txt`·`sitemap.xml`만 새로 커밋하면 같은 주소로 즉시 반영됩니다(1~2분).
