# 2026-12-17 — 코칭

직접 쓴 한국어를 카드 9장으로 먼저 다루고, 어시스턴트 답변에서 옮겨 볼 만한 문장 4개를 덧붙였습니다. 영어로 쓴 문장은 없어 영어 다듬기는 쉽니다(`commit and push` 는 카드 4 에서 다룹니다).

## 한글→영어

### 카드 1 — 누락을 수정했어   (내가 쓴 한글)
- 내가 쓴 한글: "tool-roster 미연결 장비 누락을 수정했어."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: I fixed the issue where disconnected tools were missing from the tool roster.
- 왜 이렇게: "누락을 수정하다"를 `fix the omission` 으로 옮기면 무엇이 빠졌는지 흐립니다. `the issue where ...` 로 증상을 문장으로 풀면 바로 통합니다. "~에서 빠져 있다"는 `missing from` 이고 `missing in` 은 어색합니다.

### 카드 2 — 우선 읽고 없으면   (내가 쓴 한글)
- 내가 쓴 한글: "/api/sem-list/pending이 새 redis 키 v3_df_sem_registered를 우선 읽도록 바꾸고, 키가 없으면 v3_df_sem_list를 쓰도록 수정해줘."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Change `/api/sem-list/pending` to read the new Redis key, `v3_df_sem_registered`, first, and fall back to `v3_df_sem_list` if that key doesn't exist.
- 왜 이렇게: "우선 ~하고 없으면 ~"은 `... first, and fall back to ...` 한 틀로 끝납니다. 한국어는 "바꾸고 ~ 수정해줘"로 동사를 두 번 쓰지만 영어는 `Change A to B` 하나면 충분합니다. "키가 없으면"은 값이 빈 경우와 헷갈리지 않게 `doesn't exist` 로 적었습니다.

### 카드 3 — 수집 단계에서 처리함   (내가 쓴 한글)
- 내가 쓴 한글: "IP, fab 검증은 office에서 수집 단계에서 처리함."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: IP and fab validation is already handled at the office, during collection, so you don't need to do it here.
- 왜 이렇게: 원문에는 "그러니 여기서는 안 해도 된다"는 속뜻이 있습니다. 영어로는 `so you don't need to do it here` 까지 말해야 상대가 검증 코드를 또 넣지 않습니다. "처리함"은 `is handled` 이고, "수집 단계에서"는 `in the collection stage` 보다 `during collection` 이 가볍습니다.

### 카드 4 — 문제 없으면 커밋하고 푸시   (내가 쓴 한글)
- 내가 쓴 한글: "code review 후 문제 없으면 commit and push"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: If the code review comes back clean, go ahead and commit and push.
- 왜 이렇게: "문제 없으면"은 `if there is no problem` 보다 `comes back clean` 이 리뷰나 검사 결과에 잘 붙습니다. `go ahead and` 는 "나한테 다시 안 물어봐도 된다"는 허락을 담습니다. `After code review, if no problem` 처럼 한국어 순서대로 늘어놓으면 주어가 없어 끊겨 들립니다.

### 카드 5 — 두 명부에서 일치합니다   (내가 쓴 한글)
- 내가 쓴 한글: "verity, provision 두 명부에서 eqp_id는 일치합니다."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: For Verity and Provision, the `eqp_id` values match across the two rosters.
- 왜 이렇게: 여럿 사이에서 서로 같다는 말은 `match across` 입니다. 명부는 새 키와 기존 키 둘이고 Verity 와 Provision 은 기종이라 `For ...` 로 앞에 빼야 "Verity 명부와 Provision 명부"로 오해하지 않습니다. 비교하는 것은 값이므로 `values` 를 붙여 복수로 받습니다.

### 카드 6 — 그렇게 하면 되겠네   (내가 쓴 한글)
- 내가 쓴 한글: "두 기종의 연결 미연결 목록이 같은 명부를 우선 읽도록 하면 되겠네."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: So we can just have both the connected and disconnected lists for those two models read from the same roster first.
- 왜 이렇게: "~하면 되겠네"는 방금 답을 찾았다는 말투라 `So we can just ...` 가 어울립니다. `we should` 는 의무, `we can just` 는 "그거면 된다"입니다. `have + 목적어 + 동사원형`(`have the lists read`)은 "~하게 하다"이고 `read` 앞에 `to` 를 넣지 않습니다.

### 카드 7 — 8개 컬럼 같음   (내가 쓴 한글)
- 내가 쓴 한글: "기존 명부와 8개 컬럼 같음."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: It has the same eight columns as the existing roster.
- 왜 이렇게: "~와 같은"은 `the same ... as` 이고 `same with` 는 틀립니다. `same` 앞의 `the` 도 빼지 않습니다. 원문에는 주어가 없지만 앞에서 말한 새 명부를 `It` 으로 받으면 됩니다. "기존"은 지금도 쓰는 것이면 `existing`, 물러난 것이면 `old` 나 `previous`.

### 카드 8 — 장마다 넣는 게 가능한가?   (내가 쓴 한글)
- 내가 쓴 한글: "bento slide에 장마다 이미지 삽입이 가능한가?"   (출처: transcript:[user] pm_notes)
- 자연스러운 영어: Can I put an image on every slide in a Bento deck?
- 왜 이렇게: "삽입이 가능한가"를 `Is it possible to insert` 로 옮겨도 맞지만 물어보는 말투로는 `Can I put` 이 편합니다. 슬라이드 위에 올리는 것이므로 전치사는 `on`, 묶음인 파일에는 `in a deck` 입니다. "장마다"는 `every slide`.

### 카드 9 — 로고 같은 걸 넣는 거지   (내가 쓴 한글)
- 내가 쓴 한글: "예를 들어 footer에 로고 같은걸 넣는거지"   (출처: transcript:[user] pm_notes)
- 자연스러운 영어: Say, a logo in the footer or something like that.
- 왜 이렇게: 말로 예를 들 때는 `For example` 대신 `Say,` 한 단어로 시작하는 일이 많습니다. "~ 같은 거"는 뒤에 `or something like that` 을 붙이면 됩니다. 앞 질문에 바로 이어지는 말이라 동사 없이 명사구만으로도 자연스럽습니다.

### 카드 10 — 그 사이에 사라지면   (고급 한글 · 번역)
- 한글 원문: "처음 구현은 새 키가 있는지 확인한 뒤 따로 읽었습니다. 그 사이에 키가 사라지면 장비 리스트 전체가 실패할 수 있어, 한 번 읽은 결과로 바로 판단하게 바꿨습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: My first version checked that the new key existed and then read it separately. If the key vanished in between, the entire tool list could fail, so I changed it to read once and decide from that result.
- 번역 포인트: "처음 구현은 ~ 읽었습니다"는 `The first implementation` 보다 `My first version` 이 리뷰 답변에 어울립니다. "그 사이에"는 `in between`. "한 번 읽은 결과로 바로 판단하게"는 명사구로 묶지 말고 `read once and decide from that result` 처럼 동사 둘로 풀면 순서가 보입니다.

### 카드 11 — 빈 명부면 그대로   (고급 한글 · 번역)
- 한글 원문: "새 키가 빈 명부면 빈 목록을 그대로 반환하고, 컬럼이 빠져 있으면 키와 컬럼 이름이 담긴 에러를 냅니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: If the new key holds an empty roster, the endpoint returns an empty list as is; if a column is missing, it raises an error that names both the key and the column.
- 번역 포인트: 조건 두 개가 나란한 문장이라 세미콜론으로 이어 대칭을 살렸습니다. "그대로"는 `as is`. "이름이 담긴 에러"는 `an error containing the names of` 로 늘이지 말고 동사 `name`(콕 집어 말하다)을 쓰면 짧아집니다. 한국어에 없던 주어 `the endpoint` 도 채웠습니다.

### 카드 12 — 로고 한 개만큼만 늘고   (고급 한글 · 번역)
- 한글 원문: "이미지 데이터는 파일 안에 한 번만 넣어 두고 장마다 불러다 쓰는 구조입니다. 그래서 36장에 모두 넣어도 파일 크기는 로고 한 개만큼만 늘고, HTML 파일 하나로 공유하는 방식도 그대로입니다."   (출처: transcript:[assistant] pm_notes)
- 자연스러운 영어: The image data is stored in the file once, and each slide just references it. So even with the logo on all 36 slides, the file grows by only one logo's worth, and you can still share the whole deck as a single HTML file.
- 번역 포인트: "~하는 구조입니다"는 `It is a structure that` 으로 옮기지 않고 동작만 말합니다. "불러다 쓰다"는 `reference` 가 정확합니다. "한 개만큼"은 `one logo's worth`(로고 하나 분량), 늘어난 폭에는 `by` 를 씁니다. "그대로입니다"는 `can still` 로 넘겼습니다.

### 카드 13 — 깜빡이지 않고 제자리에   (고급 한글 · 번역)
- 한글 원문: "모든 장에서 로고에 같은 id를 주면 장을 넘길 때 깜빡이지 않고 제자리에 있습니다."   (출처: transcript:[assistant] pm_notes)
- 자연스러운 영어: Give the logo the same id on every slide, and it stays put instead of flickering when you move from one slide to the next.
- 번역 포인트: "~하면 ~한다"를 `If you give` 대신 `명령문, and ...` 로 옮기면 안내문다운 리듬이 생깁니다. "제자리에 있다"는 `stay put` 이 딱 맞습니다. 여기의 `put` 은 과거분사로 굳은 말이라 `stays put` 처럼 `stay` 만 변합니다.
