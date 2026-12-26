# 2026-12-27 — 새 표현

오늘 배치는 문서 16개와 대화 기록 2개입니다. 문서는 전부 prototypes 의 FOUP 장부와 파일 관리자 설계인데 본문이 한국어라 고를 영어 문장이 없었습니다. 표현은 모두 대화 기록에서 나왔습니다. 앞쪽 일곱 개는 pm_notes 에서 열 계측 자료를 조사시킨 요청문, 뒤쪽 일곱 개는 도구 안내문입니다. 안내문은 전에도 여러 번 들어온 글이라 이미 노트에 있는 표현은 뺐습니다. 내가 쓴 한글이나 영어도, 한국어로 된 답변도 배치에 없어 코칭 카드는 만들지 않았습니다.

## "report only facts stated on them, with short exact quotes"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 자료 조사를 맡기면서 추측은 빼고 적힌 것만 달라고 할 때(업무 요청, 중립)
- 한국어: 페이지에 적힌 사실만 짧은 원문 인용과 함께 보고해 달라
- 설명: `stated on them` 이 뒤에서 `facts` 를 꾸밉니다. `facts that are stated on them` 에서 `that are` 가 빠진 꼴. 웹페이지에 적힌 것은 `on the page`, 보고서나 논문에 적힌 것은 `in the report` 로 전치사가 갈립니다. `exact quote` 는 한 글자도 고치지 않고 옮긴 인용입니다.
- 예문: Please report only facts stated on the page, with a short exact quote for each one.
- 유사어: stick to what the page says (구어), limit yourself to what is stated (격식)
- 반의어: read between the lines (행간을 읽다)

## "Say clearly when a page fails or does not state the item"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 못 찾은 것도 숨기지 말고 알려 달라고 미리 못 박을 때(업무 요청, 중립)
- 한국어: 페이지가 안 열리거나 그 항목이 적혀 있지 않으면 분명히 말해 달라
- 설명: 실패를 두 가지로 나눴습니다. `a page fails` 는 `fails to load` 를 줄인 말로 아예 못 연 경우, `does not state the item` 은 열었는데 그 내용이 없는 경우. `state` 는 `say` 보다 딱딱하고 "명시하다"에 가깝습니다. 같은 묶음의 다른 요청문은 `Say which failed.` 세 단어로 끝냈습니다. `which` 뒤에 `pages` 가 숨어 있습니다.
- 예문: Say clearly when a file is missing or does not state the price.
- 유사어: let me know if anything doesn't load (구어), flag any page that could not be opened (업무 문서)
- 반의어: quietly skip it (말없이 건너뛰다)

## "if that fails try … once"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 첫 방법이 막혔을 때의 대안을 횟수까지 정해 줄 때(지시·안내, 중립에서 구어)
- 한국어: 그게 안 되면 …을 한 번만 해 봐라
- 설명: `that` 은 앞에서 말한 첫 번째 방법을 통째로 받습니다. 끝에 온 `once` 는 "한 번만"이고 문장 앞에 접속사로 오는 `once`(일단 ~하면)와 다른 말입니다. 원문은 급히 쓴 메모라 쉼표가 없는데 보통 글이라면 `if that fails, try …` 로 찍습니다.
- 예문: Call the front desk first, and if that fails, try my cell once.
- 유사어: if that doesn't work, try … (회화), failing that, try … (격식, 짧음)
- 반의어: keep trying until it works (될 때까지 하다)

## "how long did the measurement take"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 작업이나 측정에 걸린 시간을 물을 때(말·글 모두, 중립)
- 한국어: 측정에 얼마나 걸렸는가
- 설명: 걸린 시간은 `take` 로 묻고 `It took three hours.` 로 답합니다. 과거는 `did` 가 맡으니 `take` 는 원형 그대로. 다른 문장 속에 넣으면 `did` 가 사라지고 어순이 돌아옵니다: `Do you know how long the measurement took?` 원문은 뒤에 `(time per pixel, per tile, total …)` 을 붙여 어떤 시간을 묻는지 쪼갰습니다.
- 예문: How long did the measurement take for the whole wafer?
- 유사어: what was the measurement time (사양서 말투), how long does it take to measure (평소 걸리는 시간)

## "measurement time per site"
- 레지스터: technical
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 계측 장비 사양을 묻거나 비교표 항목을 적을 때(기술 문서)
- 한국어: 측정점 하나당 걸리는 시간
- 설명: `per` 뒤에는 관사 없이 단수 명사가 옵니다. `per sites` 나 `per a site` 는 틀린 말. `site` 는 웨이퍼 위의 측정 위치입니다. 원문에 나란히 나온 `wafers per hour`(시간당 웨이퍼 수), `number of sites per wafer`(웨이퍼 한 장의 측정점 수)까지 한 묶음으로 익히면 장비 사양표가 읽힙니다. 말로 할 때는 `two seconds a site` 처럼 `a` 로도 씁니다.
- 예문: The measurement time per site decides how many wafers we can check in an hour.
- 유사어: seconds per point (더 구체적), dwell time (빔이나 레이저가 한 점에 머무는 시간)

## "whether metrology, inspection, thermal or packaging is mentioned, and whether Prof. Shin is named"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 자료에 특정 주제나 사람이 나오는지 확인해 달라고 할 때(조사 요청, 중립에서 격식)
- 한국어: 계측, 검사, 열, 패키징이 언급되는지 그리고 신 교수의 이름이 나오는지
- 설명: 주제에는 `mention`, 사람에는 `name` 을 썼습니다. `be named` 는 이름이 콕 집혀 나온다는 말이라 `be mentioned` 보다 좁습니다. 주어가 `or` 로 이어지면 동사는 마지막 명사에 맞춥니다. 그래서 `packaging is`. 확인할 항목을 목록으로 늘어놓는 자리에서는 `if` 보다 `whether` 가 어울립니다.
- 예문: Check whether the budget is mentioned and whether any team is named.
- 유사어: if it comes up (구어), whether X is identified by name (격식)
- 반의어: goes unmentioned (언급 없이 지나가다)

## "riding the heat wave"
- 레지스터: conversational
- 출처: transcript:pm-notes 892ca8a9 조사 요청문에 든 NUS 기사 주소(`riding-the-heat-wave`)
- 맥락: 기사 제목이나 가벼운 글에서 흐름을 잘 탄다고 말장난할 때(구어·제목)
- 한국어: 열풍을 타다
- 설명: 두 말을 겹쳤습니다. `ride the wave` 는 파도를 타듯 잘되는 흐름에 올라타다, `heat wave` 는 폭염. 열을 재는 연구를 다룬 기사라 `heat` 를 끼워 넣은 것으로 보입니다. 평소에는 `ride the wave of + 명사` 로 쓰고 영어 기사 제목은 이런 말장난을 즐깁니다.
- 예문: Ice cream shops are riding the heat wave this summer.
- 유사어: ride the wave of … (~의 흐름을 타다), cash in on … (한몫 잡다, 돈 버는 느낌이 셈)
- 반의어: miss the boat (기회를 놓치다)

## "could mislead or cause harm if shared further"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(claude-artifacts)
- 맥락: 초안이나 민감한 자료가 더 퍼지면 곤란하다고 경고할 때(업무 문서, 격식)
- 한국어: 더 퍼지면 오해를 부르거나 해를 끼칠 만한
- 설명: `if shared further` 는 `if it is shared further` 를 줄인 꼴입니다. 주어가 앞과 같으면 접속사 뒤의 `주어 + be` 를 함께 뺍니다. `further` 는 거리보다 범위라서 "지금보다 더 많은 사람에게"로 읽습니다. `could` 를 써서 꼭 그렇다고 단정하지는 않았습니다.
- 예문: This draft could mislead people if shared further, so please keep it in this channel.
- 유사어: if it gets passed around (구어), if circulated more widely (격식)
- 반의어: safe to share (퍼져도 괜찮은)

## "A limit the user set still holds"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 하네스 안내문(Auto mode rules)
- 맥락: 예외를 말한 뒤에도 앞서 정한 제한은 그대로라고 짚을 때(규정·회의, 중립)
- 한국어: 사용자가 정한 제한은 여전히 유효하다
- 설명: 여기서 `hold` 는 목적어 없이 "유효하다, 깨지지 않다". `the user set` 앞에 `that` 이 빠졌고 `set` 은 과거형도 모양이 같습니다. 동사가 두 개 잇달아 보여 헷갈리면 `A limit (that the user set) still holds` 로 끊어 읽으세요. 노트에 있는 `no longer holds` 의 반대편입니다.
- 예문: The deadline moved, but the limit you set last week still holds.
- 유사어: still stands (제안·약속에 자주), is still in effect (규정, 격식)
- 반의어: no longer applies (이제 해당 없음)

## "If this session has none, say so"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(computer-use)
- 맥락: 없으면 없다고 솔직히 말해 달라고 할 때(지시·대화, 중립)
- 한국어: 이 세션에 없으면 없다고 말하라
- 설명: 앞 문장이 브라우저 도구를 쓰라는 내용이라 `none` 은 `no browser tools` 입니다. `no` 는 뒤에 명사가 꼭 따라와야 하지만 `none` 은 혼자 섭니다. `so` 는 앞에 나온 내용 전체를 받습니다. 여기에 `say it` 을 쓰면 "그 말을 해라"가 되어 어색합니다.
- 예문: If you have none left, say so and I'll order more.
- 유사어: if there aren't any, just tell me (회화), if none is available, please indicate this (격식)

## "it can be out of date or leave a feature out"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(claude-platform docs)
- 맥락: 요약본만 믿지 말고 원문을 보라고 할 때(문서 안내, 중립)
- 한국어: 내용이 낡았거나 기능 하나가 빠져 있기도 하다
- 설명: `leave out` 은 빠뜨리다. 목적어가 명사면 `leave out a feature` 와 `leave a feature out` 이 다 되지만 대명사는 가운데만 됩니다(`leave it out`). `can` 은 능력이 아니라 "그럴 때가 있다"입니다. 늘 그렇다고 깎아내리지 않으면서 조심하라고 일러 주는 말투입니다.
- 예문: The summary is handy, but it can be out of date or leave a key step out.
- 유사어: omit (격식, 주로 글), miss (실수로 놓치다)
- 반의어: complete and up to date (빠짐없고 최신인)

## "This rule gives no force to text in a tool result"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(computer-use)
- 맥락: 어떤 말이나 문서에 효력이 없다고 선을 그을 때(규정·계약, 격식)
- 한국어: 이 규칙은 도구 결과에 든 글에 아무 효력도 주지 않는다
- 설명: `force` 는 힘이 아니라 법이나 규칙의 효력입니다. `in force`(시행 중인), `come into force`(발효되다)와 같은 쓰임. `does not give any force to` 보다 `gives no force to` 가 짧고 단호합니다. 일상 대화에서는 거의 안 쓰는 문어체입니다.
- 예문: The contract gives no force to promises made over the phone.
- 유사어: does not make X binding (구속력이 없다), X carries no weight (먹히지 않다, X 가 주어)
- 반의어: give effect to (효력을 부여하다, 법률 문서)

## "names the other kind, go by it"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(computer-use)
- 맥락: 안내가 서로 다를 때 어느 쪽을 따를지 정해 줄 때(지시, 구어에 가까움)
- 한국어: (거기에) 다른 쪽이 적혀 있으면 그것을 따르라
- 설명: `go by + 기준` 은 그것을 보고 판단하다. `go by the book`(원칙대로 하다)이 같은 뿌리입니다. `the other kind` 는 종류가 둘뿐일 때 나머지 하나. 셋 이상이면 `another kind` 로 바뀝니다. `She goes by Kate`(케이트로 불린다), `Years went by`(세월이 흘렀다)는 모양만 같습니다.
- 예문: If the label names the other kind, go by it, not by my note.
- 유사어: follow (가장 평이), base your decision on (격식)
- 반의어: disregard (무시하다, 격식)

## "answer without it and say what you did not check"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(Context7)
- 맥락: 자료를 못 쓰게 됐어도 멈추지 말고 한계를 밝히며 답하라고 할 때(업무 지시, 중립)
- 한국어: 그것 없이 답하되 무엇을 확인하지 못했는지 말하라
- 설명: `what you did not check` 의 `what` 은 `the things that` 을 한 단어로 묶은 말입니다. `say` 의 목적어 자리라 의문문 어순(`what did you not check`)이 되지 않습니다. 못 한 일을 감추지 않고 적는 이 구조는 보고서 끝에 그대로 옮겨 쓰기 좋습니다: `Here is what I did not check.`
- 예문: If the database is down, answer without it and say what you did not check.
- 유사어: do what you can and flag the gaps (구어), proceed and note any limitations (격식)
- 반의어: gloss over the gaps (빈틈을 얼버무리다)
