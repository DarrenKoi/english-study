# 2027-01-01 — 코칭

12-30 아침에 스케줄러의 삭제 작업을 점검하며 쓴 메시지입니다. 직접 쓴 여덟 개를 문장 단위로 나눠 카드 11장으로 옮겼고 어시스턴트의 문장 넷을 번역 카드로 붙였습니다. 직접 쓴 영어 문장은 없어 영어 다듬기는 쉽니다.

## 한글→영어

### 카드 1 — 거의 마치고 ~하고 있어   (내가 쓴 한글)
- 내가 쓴 한글: "이제 verity, provision까지 구현을 거의 마치고 오피스에서도 데이터를 추출해서 DB에 저장하고 있어."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: We're almost done implementing Verity and Provision, and the office is already extracting the data and saving it to the DB.
- 왜 이렇게: "거의 마치고"는 `almost done + -ing` 입니다. `finish` 를 쓰더라도 `finish to implement` 가 아니라 `finish implementing` 입니다. "오피스에서도"는 장소로 옮기기보다 `the office` 를 주어로 세우면 문장이 짧아집니다. 벌써 거기까지 갔다는 느낌은 `already` 가 살립니다.

### 카드 2 — 설정되어 있는지 확인. 없으면 만들어야 함   (내가 쓴 한글)
- 내가 쓴 한글: "여기 backend에서 운영되고 있는 scheduler에서 verity, provision도 주기적으로 삭제하는 tasks들이 설정되어 있는 지 확인. 없으면 만들어야 함."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Check whether the scheduler in this backend has tasks that regularly delete the Verity and Provision data too. If not, we need to add them.
- 왜 이렇게: "verity를 삭제"를 그대로 옮기면 장비 지원 자체를 없앤다는 말이 됩니다. 지우는 대상인 `data` 를 넣어야 합니다. "설정되어 있다"도 `are set` 대신 `the scheduler has tasks that ...` 로 풀면 수동태가 사라집니다. "없으면"은 `If not` 두 단어로 충분합니다.

### 카드 3 — 아 여기에 없고 거기서 처리 중인가?   (내가 쓴 한글)
- 내가 쓴 한글: "아 여기에 없고 flask_modules에서 처리 중인가?"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Oh, so it's not here. Is flask_modules handling it?
- 왜 이렇게: 방금 알게 된 사실을 되짚는 "아 ~구나"는 `Oh, so ...` 입니다. "처리 중"은 `processing` 으로 옮기기 쉬운데 이 말은 데이터를 가공한다는 쪽입니다. 그 일을 맡고 있다는 뜻이면 `handling` 이나 `taking care of` 를 고릅니다.

### 카드 4 — 다른 데서 하고 있으면 확인해주고, 없으면   (내가 쓴 한글)
- 내가 쓴 한글: "여기 backend에 없고 다른 repo에서 처리 중이면 확인해주고, 없으면 구현해야 함."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: If it's not in this backend but another repo is handling it, just confirm that for me. If nothing is handling it, we'll need to build it.
- 왜 이렇게: 한국어는 "없고"와 "없으면"이 서로 다른 것을 가리킵니다. 앞은 이 backend 에 없다는 말이고 뒤는 어디에도 없다는 말입니다. 영어에서 둘 다 `if not` 으로 쓰면 읽는 사람이 헷갈리니 뒤쪽은 `If nothing is handling it` 으로 풀어 줍니다.

### 카드 5 — 따로 정리를 해놔야겠네   (내가 쓴 한글)
- 내가 쓴 한글: "우리가 주기적으로 정리해야 하는 DB의 키와 내용들은 따로 docs/scheduled_tasks에 정리를 해놔야겠네."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: We should keep a separate list in docs/scheduled_tasks of the DB keys and data we have to clean up regularly.
- 왜 이렇게: 한 문장에 "정리"가 두 번 나오는데 뜻이 다릅니다. 앞은 지워서 치우는 `clean up` 이고 뒤는 적어서 모아 두는 `keep a list` 입니다. 둘 다 `organize` 로 옮기면 뜻이 흐려집니다. "~해놔야겠네"처럼 혼잣말 섞인 제안은 `We should ...` 가 맞습니다.

### 카드 6 — 추적하는 것도 일이니까   (내가 쓴 한글)
- 내가 쓴 한글: "너무 많아지고 있어서 그걸 추적하는 것도 일이니까."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: There are getting to be so many that just keeping track of them is a job in itself.
- 왜 이렇게: "~도 일이다"에 꼭 맞는 말이 `a job in itself` 입니다. `is also work` 로는 번거롭다는 푸념이 전해지지 않습니다. "추적"은 범인을 쫓는 `trace` 가 아니라 현황을 놓치지 않는 `keep track of` 입니다. "너무 많아서 ~하다"는 `so many that ...` 으로 잇습니다. `too many` 는 뒤에 `that` 절을 받지 않습니다.

### 카드 7 — 실행이 안 되고 있는 건가?   (내가 쓴 한글)
- 내가 쓴 한글: "일단 확인해줘야 할 게 이 backend의  _tasks는 실행이 안되고 있는건가?"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: First, can you check one thing for me? Are the tasks in this backend not running?
- 왜 이렇게: 한국어는 "확인해줘야 할 게"로 시작해 질문으로 끝나지만 영어는 부탁과 질문을 두 문장으로 나눕니다. `Are they not running?` 은 안 도는 것 같다는 의심을 담습니다. 중립으로 묻고 싶으면 `Are they actually running?` 입니다. 대답할 때 안 돌고 있으면 `No, they're not` 이라서 한국어의 "네, 안 돌아요"와 반대입니다.

### 카드 8 — 운영이 되고 있네. 모두 새벽에 실행되는 거지?   (내가 쓴 한글)
- 내가 쓴 한글: "그렇다면 사무실과 클라우드에서는 운영이 되고 있네. 모두 새벽에 실행되는거지?"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: So they are running at the office and in the cloud, then. They all run in the early morning hours, right?
- 왜 이렇게: 두 문장의 시제가 다릅니다. 지금 돌고 있다는 사실은 `are running`, 매일 정해진 시각에 돈다는 일정은 `run` 입니다. "새벽"을 `dawn` 으로 옮기면 해 뜰 무렵이 됩니다. 자정부터 네 시 무렵은 `in the early morning hours` 나 `overnight` 이 맞습니다. 짐작을 확인하는 "~거지?"는 끝에 `right?` 를 붙이면 됩니다.

### 카드 9 — 24시간 돌아가니 거기서 되면 문제 없어   (내가 쓴 한글)
- 내가 쓴 한글: "클라우드는 24시간 돌아가니 거기에서 실행되면 문제 없어."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: The cloud is up 24/7, so as long as they run there, we're fine.
- 왜 이렇게: 서버가 켜져 있다는 말은 `is up` 입니다. "24시간"만 쓰면 하루짜리로 들릴 여지가 있어 `24/7`(twenty-four seven)이라고 합니다. "~되면 문제 없어"는 그 조건만 지켜지면 된다는 뜻이라 `if` 보다 `as long as` 가 가깝습니다. `no problem` 은 부탁이나 감사에 답하는 말에 더 어울립니다.

### 카드 10 — 정책도 365일로 만들어야 하나?   (내가 쓴 한글)
- 내가 쓴 한글: "meas_hist_veritysem, provision ISM 정책도 365일로 만들어야 하나?"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Should we set the ISM policies for meas_hist_veritysem and meas_hist_provision to 365 days as well?
- 왜 이렇게: 값을 정하는 동사는 `make` 가 아니라 `set A to B` 입니다. 의견을 구하는 "~해야 하나?"는 `Should we ...?` 로 묻습니다. `Do we have to ...?` 는 하기 싫은데 의무냐고 묻는 말로 들립니다. 정책이 둘이니 `policies` 로 쓰고 "도"는 문장 끝의 `as well` 이 맡습니다.

### 카드 11 — 너가 지시문을 만들어놓으면 돼   (내가 쓴 한글)
- 내가 쓴 한글: "이거는 office agent가 세팅할 수 있게 너가 지시문을 만들어놓으면 돼."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: For this one, just write up the instructions so the office agent can set it up.
- 왜 이렇게: "~하면 돼"는 그것만 하면 충분하다는 말이라 `just` 하나로 옮깁니다. `It is okay if you make` 는 허락처럼 들립니다. "~할 수 있게"는 `so (that) + 주어 + can` 입니다. 지시문은 여러 단계라 `instructions` 로 복수를 쓰고 정리해서 써낸다는 뜻으로 `write up` 을 붙입니다. 동사는 `set up` 두 단어, 명사는 `setup` 한 단어입니다.

### 카드 12 — 나중에 다시 실행하지 않고 건너뜁니다   (고급 한글 · 번역)
- 한글 원문: "꺼져 있던 동안의 작업은 나중에 다시 실행하지 않고 건너뜁니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: Jobs that come due while the server is off are skipped, not rerun later.
- 번역 포인트: "꺼져 있던 동안의 작업"은 명사구지만 `jobs during the off time` 으로는 뜻이 서지 않습니다. 때가 되었는데 서버가 꺼져 있었다는 상황을 `come due while ...` 절로 풉니다. "A 하지 않고 B 한다"는 영어에서 순서를 뒤집어 B 를 먼저 말하고 `not A` 를 붙이면 깔끔합니다.

### 카드 13 — 밀린 것까지 지우지만   (고급 한글 · 번역)
- 한글 원문: "삭제 작업은 다음 실행 때 밀린 것까지 지우지만, `weekly_snapshot_write`는 월요일 새벽을 놓치면 그 주 스냅샷이 자동으로 저장되지 않습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: The delete jobs catch up on the backlog the next time they run, but if `weekly_snapshot_write` misses its early Monday slot, that week's snapshot isn't saved automatically.
- 번역 포인트: "밀린 것까지 처리하다"는 `catch up on the backlog` 가 그대로 받습니다. "월요일 새벽을 놓치면"의 새벽은 시각이 아니라 배정된 차례이므로 `slot` 을 넣었습니다. 한국어는 "~는"으로 주제를 두 번 세워 대비하는데 영어는 `but` 앞뒤로 주어를 바꿔 같은 효과를 냅니다.

### 카드 14 — 오늘이 아니라 가장 최근 날짜부터 세므로   (고급 한글 · 번역)
- 한글 원문: "적재가 멈추면 오늘이 아니라 가장 최근 폴더 날짜부터 세므로, 60일 조회 범위의 pickle은 남습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: If loading stops, the count starts from the date of the newest folder rather than from today, so the pickles in the 60-day query window are kept.
- 번역 포인트: 한국어에는 세는 주체가 없습니다. 영어는 `the count starts from ...` 처럼 "세기"를 주어로 삼으면 사람이나 프로그램을 억지로 넣지 않아도 됩니다. "A 가 아니라 B"는 `B rather than A` 로 순서가 바뀝니다. 기간의 범위는 `range` 도 되지만 날짜가 밀려 가는 범위에는 `window` 가 어울립니다.

### 카드 15 — 되돌릴 수 없는 단계이니   (고급 한글 · 번역)
- 한글 원문: "되돌릴 수 없는 단계이니, 복사 전후 건수가 같은지 보고 승인해 주세요."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: This step can't be undone, so please approve it only after confirming that the counts match before and after the copy.
- 번역 포인트: "되돌릴 수 없는"은 문서라면 `irreversible`, 안내라면 `can't be undone` 입니다. "보고 승인해 주세요"를 `see and approve` 로 옮기면 확인이 조건이라는 점이 약해집니다. `only after confirming` 이 순서를 못 박습니다. 두 값이 같다는 말은 `are the same` 보다 `match` 가 간결합니다.
