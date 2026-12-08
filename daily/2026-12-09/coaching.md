# 2026-12-09 — 코칭

## 한글→영어

### 카드 1 — 외부 링크로 들어온 접속   (내가 쓴 한글)
- 내가 쓴 한글: "회사 안에서 다른 개발자가 자기 웹페이지에 어떤 데이터를 클릭하면 링크를 걸어서 스큐노노의 skewvoir 페이지가 열리도록 했어."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: Another developer at our company added a link to their web page so that clicking a data item opens SKEWNONO's skewvoir page.
- 왜 이렇게: "~하도록 했어"는 `made it so that` 보다 목적절 `so that` 이 깔끔합니다. "어떤 데이터를 클릭하면"은 `if you click some data` 처럼 조건절로 옮기기 쉽지만, 동명사 주어 `clicking a data item` 이 링크의 동작을 한 덩어리로 보여 줍니다. "자기 웹페이지"의 "자기"는 성별을 모를 때 `their` 로 받습니다.

### 카드 2 — 이 경우도 로그에 남지?   (내가 쓴 한글)
- 내가 쓴 한글: "이경우도 로그에 다 기록이 되는거지?"   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: That still gets logged, right?
- 왜 이렇게: 확인을 바라는 "~거지?"는 평서문 끝에 `right?` 를 붙이는 게 가장 자연스럽습니다. "기록이 되다"는 `be recorded` 보다 `get logged` 가 개발 대화에 맞습니다. "이 경우도"는 `in this case too` 로 옮겨도 되지만 `still` 하나가 "다른 경로로 들어와도 여전히"를 담습니다.

### 카드 3 — 누가 들어왔는지 같은 거   (내가 쓴 한글)
- 내가 쓴 한글: "누가 접속했는지 이런 내용 말이야."   (출처: transcript:[user] skewnono-v3-nuxt)
- 자연스러운 영어: I mean things like who accessed it.
- 왜 이렇게: 앞 말을 보충하는 "~말이야"는 `I mean` 으로 엽니다. "이런 내용"은 `this kind of content` 보다 `things like` 가 예시를 드는 말투에 맞습니다. `accessed it` 대신 `who opened it` 이라고 해도 됩니다.

### 카드 4 — 직접 연 것과 똑같이   (고급 한글 · 번역)
- 한글 원문: "다른 페이지의 링크를 타고 들어와도 서버 입장에서는 사용자가 스큐노노 주소를 직접 연 것과 똑같이 처리되기 때문입니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: Even if users arrive through a link on another page, the server treats it exactly as if they had opened the SKEWNONO URL directly.
- 번역 포인트: "링크를 타고 들어오다"는 `come in by riding a link` 가 아니라 `arrive through a link`. "서버 입장에서는"은 `from the server's position` 보다 서버를 주어로 세운 `the server treats it ...` 이 영어답습니다. "~한 것과 똑같이"는 가정법 과거완료 `exactly as if they had opened` 로 옮깁니다.

### 카드 5 — 코드로 정리한 것이지 로그로 본 건 아니다   (고급 한글 · 번역)
- 한글 원문: "아래 내용은 코드를 읽고 정리한 것이고, 실제 로그로 확인한 것은 아닙니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: What follows is based on reading the code; I haven't verified it against actual logs.
- 번역 포인트: 근거의 한계를 밝히는 문장입니다. "~한 것이고 ~한 것은 아닙니다"의 형식명사 반복은 영어에서 `based on ...` 와 `I haven't verified ...` 두 절로 나눕니다. `verify against` 는 "~에 대조해 확인하다"로 기술 보고에서 자주 씁니다.

### 카드 6 — 운이 좋으면 도메인 수준으로만   (고급 한글 · 번역)
- 한글 원문: "정리하면 누가, 언제, 어떤 MSR을 봤는지는 확실히 남고, 그 개발자의 페이지에서 왔다는 사실은 운이 좋으면 도메인 수준으로만 남습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: In short, who viewed which MSR and when is reliably logged, but the fact that they came from that developer's page survives only at the domain level, and only if you're lucky.
- 번역 포인트: "정리하면"은 `In short`. 의문사 셋을 묶은 명사절 `who viewed which MSR and when` 이 주어가 됩니다. "남다"를 두 번 다 `remain` 으로 옮기면 밋밋해서 앞은 `is reliably logged`, 뒤는 `survives` 로 바꿨습니다. "운이 좋으면"은 끝에 `and only if you're lucky` 로 덧붙이면 단서처럼 읽힙니다.

### 카드 7 — 이미 남으니 고칠 필요 없다   (고급 한글 · 번역)
- 한글 원문: "쿼리 문자열은 이미 로그에 남으니 스큐노노 쪽 코드는 고칠 필요가 없습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt)
- 자연스러운 영어: Query strings are already logged, so no changes are needed on the SKEWNONO side.
- 번역 포인트: "~쪽"은 `on the ~ side` 가 정확히 대응합니다. "고칠 필요가 없다"는 `don't need to fix` 도 되지만 `fix` 는 버그를 전제하므로, 기능 추가 맥락에서는 `no changes are needed` 가 맞습니다.

## 영어 다듬기

### 카드 1 — 요약 지시   (README 요약 요청)
- 내가 쓴 영어: "Read README.md at the repo root and reply with a 3-line summary of what this repo holds."   (출처: transcript:[user] herdr pm_notes worktree)
- 더 나은 표현: Read the README at the repo root and give me a three-line summary of what's in this repo.
- 왜: 오류는 없습니다. 파일명을 고유명사처럼 쓸 때 `README.md` 앞 관사는 생략해도 되지만, 말로 할 때는 `the README` 가 자연스럽습니다. `reply with` 는 메일·챗봇 지시 느낌이고 사람에게는 `give me` 가 부드럽습니다. 문장 안의 숫자는 `three-line` 처럼 풀어 쓰면 글이 정돈돼 보입니다.

### 카드 2 — 제약 조건 걸기   (읽기 전용 지시)
- 내가 쓴 영어: "Do not edit any files or run any commands."   (출처: transcript:[user] herdr pm_notes worktree)
- 더 나은 표현: This is read-only: don't edit files or run commands.
- 왜: 오류는 없습니다. 금지를 나열하기 전에 `This is read-only` 로 성격을 먼저 밝히면 상대가 왜 그런지 바로 알아듣습니다. 실제로 이번 답은 그 제약 때문에 `ls` 도 못 돌리고 멈췄습니다. 파일 목록 보기는 허용하려면 *Read-only: you may list files, but don't edit anything or run other commands.* 처럼 예외를 함께 적어 둡니다.
