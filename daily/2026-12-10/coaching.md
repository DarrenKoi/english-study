# 2026-12-10 — 코칭

## 한글→영어

### 카드 1 — Codex 에게도 맡겨서 보강   (내가 쓴 한글)
- 내가 쓴 한글: "@ai-dt/sllm-finetuning-research/ 내용 추가 및 수정을 codex (via herdr)에게도 요청해서 보강해줘."   (출처: transcript:[user] pm-notes 951e7f96)
- 자연스러운 영어: Bring Codex in too (via herdr) and have it help expand and revise the docs in ai-dt/sllm-finetuning-research/.
- 왜 이렇게: "내용 추가 및 수정을 요청해서"를 명사 그대로 `request addition and modification of the contents` 로 옮기면 공문서처럼 굳습니다. 동사 `expand and revise` 로 푸세요. "~에게도 요청해서"는 `have + 사람 + 동사원형`(시키다)이 맞고, 함께 일할 사람을 끌어들이는 말은 `bring ~ in` 입니다. "보강"은 이미 있는 문서에 살을 붙이는 일이라 `expand` 나 `flesh out` 이 어울립니다. `reinforce` 는 구조물·주장을 튼튼히 할 때 씁니다.

### 카드 2 — 최근 사례를 더 알아보고 싶다   (내가 쓴 한글)
- 내가 쓴 한글: "최근 사례들 더 알아보고 싶어."   (출처: transcript:[user] pm-notes 951e7f96)
- 자연스러운 영어: I'd like to see more recent cases.
- 왜 이렇게: "알아보다"는 `know` 가 아니라 `look into`, `dig into`, `see` 쪽입니다. 직접 파고들겠다는 뜻이면 `I want to dig into more recent cases`, 찾아서 보여 달라는 뜻이면 `I'd like to see ...` 를 고릅니다. 여기서는 조사를 맡기는 말이라 뒤쪽입니다. 한 가지 주의할 점이 있습니다. `more recent cases` 는 "더 최근의 사례"로도 "최근 사례를 더 많이"로도 읽힙니다. 수를 늘려 달라는 뜻을 분명히 하려면 `more examples from the past year` 처럼 풉니다.

### 카드 3 — 다 끝나면 게시하고 커밋   (내가 쓴 한글)
- 내가 쓴 한글: "다 끝나면 artifact로도 게시해주고 commit and push."   (출처: transcript:[user] pm-notes 951e7f96)
- 자연스러운 영어: Once that's all done, publish it as an artifact too, then commit and push.
- 왜 이렇게: "다 끝나면"은 `If it's finished` 가 아닙니다. 끝날 게 확실한 일 뒤의 순서를 말하니 `once` 나 `when` 을 씁니다. "~로도"의 "도"는 문장 끝 `too` 나 `as well` 로 받습니다. 한국어는 "게시해주고 commit and push"로 이어 붙였지만 영어는 `then` 을 넣어 순서를 드러내야 지시가 또렷합니다.

### 카드 4 — 과한 일반화가 여럿 잡혔다   (고급 한글 · 번역)
- 한글 원문: "제가 검색 요약만 보고 쓴 부분에서 과한 일반화가 여럿 잡혔습니다."   (출처: transcript:[assistant] pm-notes 951e7f96)
- 자연스러운 영어: The review caught several overgeneralizations in the parts I had written from search summaries alone.
- 번역 포인트: "잡혔습니다"는 수동이지만 영어는 잡아낸 쪽(`The review`)을 주어로 세운 능동이 자연스럽습니다. `catch` 는 오류를 "걸러 내다"에 딱 맞는 동사입니다. "검색 요약만 보고"는 `from search summaries alone` 으로, `alone` 이 "~만으로"를 담습니다. 쓴 시점이 검토보다 앞이라 `had written` 과거완료로 둡니다.

### 카드 5 — 오르지 않고 토큰만 줄었다   (고급 한글 · 번역)
- 한글 원문: "같은 방식의 어댑터가 Qwen3.8-27B에서는 통과율 39.5%에서 55.8%였는데, Qwen4 프리뷰에서는 79.4%에서 74.6%로 오르지 않고 토큰만 줄었습니다. 두 평가는 설정이 달라 직접 비교는 안 됩니다."   (출처: transcript:[assistant] pm-notes 951e7f96)
- 자연스러운 영어: The same kind of adapter lifted the pass rate from 39.5% to 55.8% on Qwen3.8-27B, but on the Qwen4 preview it went from 79.4% to 74.6%: no gain, just fewer tokens. The two evaluations used different setups, so the numbers aren't directly comparable.
- 번역 포인트: 수치 변화는 `from A to B` 로 통일합니다. 오른 쪽은 `lifted ... from A to B`, 내린 쪽은 중립적인 `went from A to B` 로 동사를 갈라 썼습니다. "오르지 않고 토큰만 줄었다"는 콜론 뒤에 `no gain, just fewer tokens` 로 짧게 떨어뜨리면 대비가 삽니다. "직접 비교는 안 됩니다"는 `can't compare` 보다 `aren't directly comparable` 이 보고서 말투입니다.

### 카드 6 — 30.3%에 그쳤고 기준선이 더 높았다   (고급 한글 · 번역)
- 한글 원문: "다만 유형과 위치까지 함께 맞히는 비율은 다른 발표에서 30.3%에 그쳤고 CNN 기준선이 더 높았습니다."   (출처: transcript:[assistant] pm-notes 951e7f96)
- 자연스러운 영어: That said, in a separate presentation the share of cases where it got both the type and the location right was only 30.3%, and the CNN baseline scored higher.
- 번역 포인트: 앞 문장의 좋은 수치에 단서를 다는 "다만"은 `That said` 나 `However` 로 엽니다. "~에 그쳤다"는 `was only 30.3%` 또는 `stopped at 30.3%` 로 옮기고, `only` 가 기대에 못 미쳤다는 어감을 줍니다. "함께 맞히다"는 `get both A and B right` 틀을 씁니다. "기준선"은 `baseline`.

### 카드 7 — 공개 수치 말고 사내 기준선으로   (고급 한글 · 번역)
- 한글 원문: "공개 수치로 목표를 정하지 말고 사내 기준선에서 정한다"   (출처: transcript:[assistant] pm-notes 951e7f96)
- 자연스러운 영어: Set targets from our own internal baseline, not from published figures.
- 번역 포인트: 한국어는 "하지 말고 → 한다" 순서지만 영어는 할 일을 먼저 말하고 `not from ~` 으로 하지 말 것을 뒤에 붙이는 편이 지침으로 읽기 쉽습니다. "공개 수치"는 `public numbers` 도 통하지만 논문·보도에 실린 수치는 `published figures` 가 정확합니다.

## 영어 다듬기

### 카드 8 — rev2 에 팀장 피드백 답변 넣기
- 내가 쓴 영어: "update the contents and style based on the @…/arc-tf-proposal.pptx and @…/arc-tf-feedback-map.pptx . rev2 version should include the answers to the team manager's feedbacks."   (출처: transcript:pm-notes e76779b2 subagent [agent-prompt] 에 인용된 내 요청)
- 정정: `feedbacks` → `feedback`. feedback 은 셀 수 없는 명사라 복수형이 없습니다(11월 27일 카드에서도 나온 규칙). 개수를 세려면 `feedback items` 나 `comments` 를 씁니다. `rev2 version should` → `The rev2 version should` 또는 `Rev2 should`. 문장 주어로 선 단수 가산명사에는 관사가 필요하고, rev 가 이미 revision 이라 `version` 은 빼도 됩니다.
- 더 나은 표현: Update the content and style of rev2, using the original proposal and the feedback map as references. Rev2 should address each of the team manager's comments.
- 왜: `the answers to ~ feedback` 보다 `address each comment` 가 "지적마다 대응한다"는 뜻을 동사 하나로 전합니다. `based on the A and B` 는 틀리지 않지만 `using A and B as references` 로 쓰면 두 파일이 참고 자료라는 역할이 분명해집니다. 슬라이드에 담긴 내용 전체는 불가산 `content` 가 일반적이고 `contents` 는 목차나 상자 속 물건처럼 낱개 항목을 떠올리게 합니다.
