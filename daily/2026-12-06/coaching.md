# 2026-12-06 — 코칭

## 한글→영어

### 카드 1 — 연결하려는데 vendor 가 달라서   (내가 쓴 한글)
- 내가 쓴 한글: "veritysem과 provision도 skewvoir에 연결하려고 하는데, 알다시피 vendor가 달라서 파일 구조와 column key 값들이 전부 다를거야."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: I want to hook VeritySEM and Provision up to skewvoir as well, but as you know, they come from a different vendor, so the file layout and column keys will all be different.
- 왜 이렇게: "~하려고 하는데"는 `I want to ... , but` 으로 의도와 문제를 한 문장에 둡니다. "연결하다"는 시스템끼리 붙일 때 `hook up to`·`connect to` 가 자연스럽고, "다를거야"는 추측이라 `will be` 로 씁니다. "알다시피"는 `as you know` 를 쉼표로 끼워 넣으면 됩니다.

### 카드 2 — 세 가지 선택지 묻기   (내가 쓴 한글)
- 내가 쓴 한글: "중간에 converter가 존재하는게 필요한가? 또는 추출 과정에서 서로 다른 key 값들을 전부 cd-sem, hv-sem 형태에 맞춰줘야 하는가? 또는 원래의 key 값들을 전달해주면 front-end에서 그대로 표현하는게 가능한가?"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Do we need a converter in between? Should the extractor map all the different keys to the CD-SEM/HV-SEM shape? Or can we pass the original keys through and have the front end display them as they are?
- 왜 이렇게: "~가 존재하는게 필요한가"를 직역하면 `Is it necessary that a converter exists` 처럼 무거워집니다. `Do we need X?` 가 훨씬 짧습니다. "맞춰주다"는 `map A to B`, "그대로 전달하다"는 `pass ... through`, "그대로 표현하다"는 `display as they are` 로 옮깁니다. 선택지를 셋 나열할 때 마지막만 `Or` 로 여는 게 영어 리듬에 맞습니다.

### 카드 3 — 쉽고 유지보수에 좋은 쪽   (내가 쓴 한글)
- 내가 쓴 한글: "어떻게 쉽고, 유지보수 측면에서 도움이 되는 지 알려줘."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Which approach is simplest and easiest to maintain?
- 왜 이렇게: "어떻게 ~인지 알려줘"는 사실 "어느 쪽이 나은지" 묻는 말이라 `Which approach` 로 바로 묻는 편이 정확합니다. "유지보수 측면에서 도움이 되는"은 `in terms of maintenance` 로 늘이지 말고 `easiest to maintain` 형용사구 하나로 끝냅니다.

### 카드 4 — 일단 이 방식으로 진행   (내가 쓴 한글)
- 내가 쓴 한글: "일단 적재하는 과정에서 cd-sem/hv-sem 기준으로 scheme을 변형하는 방식으로 진행 (at office)."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Let's go with converting the schema to the CD-SEM/HV-SEM shape at load time, on the office side.
- 왜 이렇게: "일단 ~로 진행"은 결정을 알리는 말이라 `Let's go with + -ing` 가 딱 맞습니다. "적재하는 과정에서"는 `at load time` 이 짧고, "~기준으로 변형"은 `convert to the X shape` 로 씁니다. 참고로 철자는 scheme(계획)이 아니라 **schema**(구조)입니다.

### 카드 5 — 점검할 사항 md 로   (내가 쓴 한글)
- 내가 쓴 한글: "혹시 office agent가 점검해야 할 사항들이 있나? 있다면 md 파일로 작성해줘. office agent가 읽고 확인할 수 있게."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Is there anything the office agent should check? If so, write it up in a Markdown file the office agent can read and work through.
- 왜 이렇게: "혹시 ~있나?"는 `Is there anything ...?` 로 부드럽게 묻습니다. "있다면"은 `If so`. "읽고 확인할 수 있게"는 목적절 `so that ...` 대신 관계절 `a file the agent can read and work through` 로 붙이면 한 문장으로 끝납니다. `write it up` 은 "정리해서 문서로 쓰다".

### 카드 6 — converter 는 어차피 필요   (고급 한글 · 번역)
- 한글 원문: "converter는 어차피 필요하고, 문제는 어디에 두느냐입니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: You need a converter either way; the real question is where it lives.
- 번역 포인트: "어차피"는 `either way`·`regardless` 로 옮깁니다. "~이고, 문제는 ~입니다"는 두 문장으로 쪼개지 말고 세미콜론으로 대비를 살립니다. 코드가 "어디에 있다"는 영어에서 `live` 로 자주 말합니다.

### 카드 7 — 에러 없이 틀린 그림   (고급 한글 · 번역)
- 한글 원문: "이름이 다르면 좌표 단위(nm/mm)나 원점이 달라도 화면은 에러 없이 틀린 그림을 그립니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: If the names don't line up, a mismatch in coordinate units (nm vs. mm) or origin won't raise an error — the screen will just draw the wrong picture.
- 번역 포인트: 한국어는 "~해도"로 양보를 깔지만 영어는 `won't raise an error` 로 부정을 앞세우고 대시 뒤에 결과를 둡니다. `just` 하나가 "아무 경고 없이 그냥"의 섬뜩함을 담습니다. "이름이 다르면"은 `don't match` 보다 `don't line up` 이 구어로 자연스럽습니다.

### 카드 8 — 계산엔 맞추고 보여주기만 하는 건 원문   (고급 한글 · 번역)
- 한글 원문: "계산·필터·좌표에 쓰는 필드는 Hitachi 형태로 맞추고, 보여주기만 하는 이름은 원문으로 둡니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: Fields used for calculation, filtering, or coordinates follow the Hitachi shape; names that are only displayed stay as the vendor wrote them.
- 번역 포인트: 대구를 살리려고 두 절 모두 "주어 + 과거분사 수식 + 동사" 구조로 맞췄습니다. "원문으로 둡니다"는 `keep the original` 도 되지만 `stay as the vendor wrote them` 이 무엇의 원문인지 분명히 해 줍니다.

## 영어 다듬기

### 카드 1 — 키 목록 소개
- 내가 쓴 영어: "here I list up the key used for verity and provision and set to consumed by Nuxt."   (출처: transcript:[user] skewnono-v3-nuxt)
- 정정: "list up" → **list** (`list up` 은 콩글리시, 영어는 `list` 만), "the key" → **the keys** (여러 개), "set to consumed" → **to be consumed** (to 뒤 수동은 `to be + p.p.`). 문장 첫 글자는 대문자.
- 더 나은 표현: Here are the VeritySEM and Provision keys that Nuxt should consume.
- 왜: `Here are ...` 로 열면 "아래 목록을 보라"는 뜻이 한 번에 전달되고, 수동 구문 없이 `Nuxt should consume` 으로 주체가 분명해집니다.

### 카드 2 — DB 추가 알리고 지시하기
- 내가 쓴 영어: "We add more DBs for verity and provision. realize and make it available in office if not yet consumed by Nuxt."   (출처: transcript:[user] skewnono-v3-nuxt)
- 정정: "We add" → **We've added** (이미 끝난 일은 현재완료), "realize" → **implement** (`realize` 는 주로 "깨닫다"; "구현하다"로는 어색), "it" → **them** (DBs 복수).
- 더 나은 표현: We've added more DBs for VeritySEM and Provision. Wire up any that Nuxt doesn't consume yet, and make them available at the office.
- 왜: `wire up` 은 "연결해서 동작하게 만들다"라는 개발 구어라 이 맥락에 딱 맞습니다. `if not yet consumed` 조건절보다 `any that Nuxt doesn't consume yet` 이 대상 범위를 더 짧게 지정합니다.

### 카드 3 — supersede 철자
- 내가 쓴 영어: "superceded by in_snapshot in v3_df_verity_recipes."   (출처: transcript:[user] skewnono-v3-nuxt)
- 정정: superceded → **superseded**. 라틴어 *sedere*(앉다)에서 와서 -sede 로 씁니다. 원어민도 자주 틀리는 철자입니다.
- 더 나은 표현: Superseded by the `in_snapshot` flag in `v3_df_verity_recipes`.
- 왜: 무엇으로 대체됐는지 `the in_snapshot flag` 처럼 종류(flag)까지 붙이면 읽는 사람이 컬럼인지 키인지 헷갈리지 않습니다.

### 카드 4 — legacy, 더는 안 씀
- 내가 쓴 영어: "v3_df_verity_avail -> legacy. not used anymore."   (출처: transcript:[user] skewnono-v3-nuxt)
- 더 나은 표현: `v3_df_verity_avail` — legacy; no longer used.
- 왜: 오류는 없습니다. 메모체에서는 `not used anymore` 보다 `no longer used` 가 더 문서답고 짧습니다. legacy 와 그 설명은 세미콜론으로 묶으면 깔끔합니다.

### 카드 5 — 작업 뒤엔 항상 코드 리뷰
- 내가 쓴 영어: "always go code review after jobs. (better discuss with codex via herdr for each task)"   (출처: transcript:[user] skewnono-v3-nuxt)
- 정정: "go code review" → **do a code review** / **run a code review** (`go` 는 뒤에 명사를 바로 못 받음; `go -ing` 는 go shopping 같은 활동만). "better discuss" → **ideally, discuss** (`better` 단독으로는 조언이 안 됨; `you'd better` 는 경고 뉘앙스).
- 더 나은 표현: Always run a code review after each job — ideally by talking it through with Codex in Herdr.
- 왜: `after jobs` 보다 `after each job` 이 "작업마다"를 정확히 말합니다. `talk it through` 는 "상의하며 짚어 보다"라는 구어로 discuss 보다 부드럽습니다.

### 카드 6 — pane 대신 tab
- 내가 쓴 영어: "since we have running tasks in parallel, you have better open tabs for codex via herdr instead of panes. (avoid too many panes)"   (출처: transcript:[user] skewnono-v3-nuxt)
- 정정: "you have better" → **you'd better** (= you had better; `have better` 는 비문). "running tasks" → **tasks running** (진행 중인 상태를 말할 땐 분사를 뒤에).
- 더 나은 표현: Since we have tasks running in parallel, please open a separate Herdr tab for each Codex reviewer instead of a pane — too many panes gets cluttered.
- 왜: `you'd better` 는 "안 하면 곤란해" 하는 경고조라 동료·에이전트에게 쓰면 세게 들립니다. `please` 나 `let's` 가 무난합니다. 괄호 안 메모는 대시 뒤 이유절로 풀면 한 문장으로 흐릅니다.

### 카드 7 — 플러그인 끄기
- 내가 쓴 영어: "disable typescript-lsp plugin"   (출처: transcript:[user] skewnono-v3-nuxt)
- 정정: 관사 누락 — **the** typescript-lsp plugin (특정 플러그인).
- 더 나은 표현: Please turn off the typescript-lsp plugin.
- 왜: 명령문 자체는 맞습니다. 짧은 지시라도 `the` 를 붙이는 습관이 영어를 덜 전보체로 보이게 합니다. `turn off` 는 disable 의 구어 짝입니다.

### 카드 8 — 아직 연결 안 됨
- 내가 쓴 영어: "not yet attached to nuxt."   (출처: transcript:[user] skewnono-v3-nuxt)
- 더 나은 표현: Not wired into Nuxt yet.
- 왜: 오류는 없습니다. 기능을 앱에 "붙인다"는 말은 `attach` 보다 `wire into`·`hook up to` 가 개발자 영어에서 흔합니다. 고유명사 Nuxt 는 대문자.
