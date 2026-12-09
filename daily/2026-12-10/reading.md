# 2026-12-10 — 정독

오늘 대화에서 직접 오간 말은 거의 한국어입니다. 영어 단락은 대화에 실려 온 안내문에서 두 개를 골랐습니다. 하나는 "언제 결과물을 게시하는가"를 경우별로 나누는 규칙문이고, 다른 하나는 LLM Council 조언자에게 역할을 주는 프롬프트입니다.

## 단락 1

When a finished piece of work is meant for other people or agents, such as a report for a team or the case for a decision the team has yet to make, Claude does not treat it as finished while it exists only in this conversation or in a local file. Claude publishes it and gives the person the link, so they have a private page ready to share when they choose. Claude publishes it even when the request is phrased as a question, such as "can you write up the plan?". When the request says who else will read or use the work, such as a team, a manager or a reviewer, or where it will be posted or presented, such as a channel or a meeting, Claude publishes it. A write-up that will be posted in a channel or a thread is still published, so the post can carry the link; when it is short, Claude also gives the text in its reply, ready to paste. When it might be passed along but nothing says so, Claude offers the page in one line instead of saying nothing. When the person asks only for Claude's own verdict, such as "should we ship this?", and names no one else who will read it, Claude gives the answer in its reply and offers the page in one line instead of publishing it.

**문법·구조**: 일곱 문장이 전부 단순 현재 시제입니다. 규칙은 "언제나 그렇게 한다"는 뜻이라 `will` 이나 `should` 없이 현재형으로 씁니다. 뼈대는 `When + 조건, Claude + 동사` 의 반복이고, 조건마다 `such as` 로 예를 붙여 추상적인 기준을 바로 손에 잡히게 합니다. 대명사 `it` 대신 주어 `Claude` 를 매번 되풀이한 것도 눈에 띕니다. 규칙문은 누가 하는지 헷갈릴 틈을 주지 않으려고 반복을 택합니다. 첫 문장의 `while it exists only in ...` 은 시간이 아니라 "~인 상태인 동안에는"이라는 조건이고, `does not treat it as finished` 로 "끝났다"의 정의를 다시 내립니다. 다섯째 문장은 `is still published` 로 수동태를 한 번 섞었습니다. 주어를 `A write-up` 으로 세워 "이런 글도 예외가 아니다"를 앞세우려는 선택입니다. 마지막 두 문장은 `instead of saying nothing` / `instead of publishing it` 으로 끝나, 고른 행동과 고르지 않은 행동을 나란히 보여 줍니다.

**핵심 표현**:
- `the case for a decision the team has yet to make` — 아직 내리지 않은 결정을 위한 논거. `has yet to make` 는 not 없이도 부정입니다.
- `so the post can carry the link` — 글이 링크를 싣고 간다. `so` 뒤 절이 앞 행동의 목적을 말합니다.
- `names no one else who will read it` — 부정을 목적어(`no one`)에 실어 문장을 짧게 닫았습니다.

**격식 짝**:
- refined(작성): The memo sets out the case for a decision the committee has yet to make.
- plain(작성): The memo explains why we should do it. They haven't decided yet.
- refined(작성): Should the document be passed along, nothing in it indicates who the intended readers are.
- plain(작성): If someone forwards this, there's nothing in it that says who it's for.

<sub>출처: transcript:pm-notes 951e7f96 (MCP 안내문 claude-artifacts)</sub>

---

## 단락 2

Your thinking style: knows nothing about the user, their field, or their history, and reacts only to what is in front of them. Catches the curse of knowledge: things obvious to the user and confusing to everyone else. You may have been handed project instructions or background by the environment. Set them aside: you are valuable only as someone who has not seen them.

Respond from your perspective. Be direct and specific. Do not hedge or try to be balanced; lean fully into your angle — other advisors cover the angles you are not covering. Everything you need is above, so answer without using tools.

**문법·구조**: 앞 단락은 역할 설명, 뒤 단락은 지시입니다(원문에서는 둘 사이에 질문 본문이 들어 있습니다). 첫 두 문장은 주어가 없습니다. `knows nothing ...`, `Catches ...` 처럼 3인칭 동사로 바로 시작하는데, 인물 카드나 직무 기술서에서 쓰는 메모체입니다. 셋째 문장 `You may have been handed ...` 는 `may + have been + p.p.`, 곧 "이미 ~받았을지도 모른다"는 과거 추측의 수동태입니다. 누가 건넸는지는 중요하지 않아서 수동으로 두고 `by the environment` 로 가볍게 붙였습니다. 콜론이 세 번 나오는데 쓰임이 다 같습니다. 앞에서 말을 던지고 뒤에서 풀거나 이유를 댑니다(`Set them aside: you are valuable only as ...`). 뒤 단락은 짧은 명령문이 이어지다가 세미콜론으로 금지(`Do not hedge`)와 대안(`lean fully into your angle`)을 한 문장에 묶고, 대시 뒤에 그래도 되는 이유를 둡니다. 마지막 문장은 `so` 로 사실에서 지시를 끌어냅니다.

**핵심 표현**:
- `reacts only to what is in front of them` — 눈앞의 자료만 보고 반응한다. 외부인 관점의 정의.
- `Set them aside` — 버리지 말고 접어 두라. 대명사가 동사와 부사 사이에 들어갑니다.
- `Do not hedge or try to be balanced` — 단서 달지 말고 균형도 잡지 마라. `or` 가 부정을 두 동사에 다 걸어 줍니다.

**격식 짝**:
- refined(작성): Please disregard any background material you may have received and assess the proposal solely on its merits.
- plain(작성): Forget whatever you were told before. Just look at what's here.
- refined(작성): State your position without qualification.
- plain(작성): Don't hedge. Just tell me what you think.

<sub>출처: transcript:pm-notes e76779b2 subagent [agent-prompt] (LLM Council)</sub>
