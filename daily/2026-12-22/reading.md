# 2026-12-22 — 정독

문서 16개는 한국어 설계 문서라 인용할 영어 단락이 없습니다. 대화 기록에 실린 스킬·에이전트 설명 가운데 문장이 이어지는 두 대목을 원문대로 옮겼고, 목록 형태로만 나온 업무 구어는 모범 단락으로 엮었습니다.

## 단락 1

Convene a council of five AI advisors with opposing thinking styles who independently analyze a decision, peer-review each other anonymously, and return one clear verdict (after Karpathy's LLM Council). Use whenever the user says 'council this', 'run the council', 'convene the council', 'war room this', 'debate this', […] or asks for multiple perspectives or a second opinion on a genuine decision with stakes and real options ('I'm torn between X and Y', 'which of these three', 'is this the right move', […]). Works in English and Korean; the whole session runs in the language the user asked in. Also use for 'pressure-test' / 'stress-test' requests when the user wants independent advisors to judge the idea, rather than to be questioned about it themselves. Not for factual lookups, creation tasks, trivial choices, or interviewing the user about their own plan one question at a time — that is a grilling session, a different thing.

**문법·구조**: 다섯 문장 어디에도 주어가 없습니다. 첫째·둘째·넷째는 명령문(`Convene`, `Use`, `Also use`)이고 셋째와 다섯째는 주어 `It` 과 `It is` 를 뺀 꼴(`Works in …`, `Not for …`)입니다. 도구 설명이나 README 에서 흔한 문체로, 무엇에 관한 글인지 뻔하니 주어를 덜어 냅니다.
첫 문장은 관계절 `who` 아래에 동사 셋을 나란히 걸었습니다(`analyze`, `peer-review`, `return`). 앞의 두 동사에는 부사가 하나씩 붙어(`independently`, `anonymously`) 절차의 조건까지 한 문장에 들어갑니다. 괄호 속 `after Karpathy's LLM Council` 의 `after` 는 시간이 아니라 "~을 본떠"입니다(`named after`, `a painting after Vermeer`).
`council this`, `war room this` 는 명사를 그대로 동사로 돌려 쓴 구어입니다. `the language the user asked in` 은 관계대명사를 빼고 전치사를 끝에 남긴 꼴인데, 격식체라면 `the language in which the user asked` 로 씁니다. 넷째 문장의 `rather than to be questioned about it themselves` 는 `to judge` 와 짝을 이루는 수동 부정사이고 `themselves` 는 "남이 아니라 본인이"를 강조합니다. 마지막 문장은 쓰지 말 곳을 넷 늘어놓은 뒤 줄표를 긋고 마지막 항목만 다시 규정합니다.
(둘째 문장의 `[…]` 는 한국어 호출 문구를 줄인 자리입니다.)

**핵심 표현**:
- `return one clear verdict` — 여러 의견을 모은 끝에 판정 하나를 내놓는다. `verdict` 는 본래 배심원 평결이고, 일상에서는 `So what's the verdict?`(그래서 결론이 뭐야?)로 가볍게 씁니다.
- `a second opinion on …` — 이미 들은 판단이 미덥지 않아 다른 데서 한 번 더 받는 의견. 대상은 `on` 으로 잇습니다.
- `one question at a time` — 한 번에 질문 하나씩. `one + 명사 + at a time` 틀은 `one step at a time`, `one file at a time` 으로 넓혀 씁니다.

**격식 짝**:
- refined: The council is intended for consequential decisions with genuine alternatives; it is not suited to factual queries. (작성)
- plain: Use it when there's a real choice to make. Don't bother for stuff you can just look up. (작성)
- refined: I am undecided between the two approaches and would welcome a second opinion. (작성)
- plain: I'm torn between the two. Can I get a second opinion? (작성)

<sub>출처: transcript:english-study c98cf539 스킬 목록(llm-council 설명)</sub>

---

## 단락 2

Use this to fetch and read web pages / URLs when you do not have a direct WebFetch tool of your own (if you do, just call it). Without one, this agent stands in for that tool: calling it to read a page is ordinary tool use, so the Agent tool's own advice on when to spawn does not apply. Reach for it whenever a public page holds the answer: a URL you were given, or a web search result that does not settle the question. Read the page rather than answer from memory. Put the full URL(s) in the prompt along with the question or task itself — a summary is a task, so ask it for the summary, not for the page's contents to summarize yourself; its report is what enters your context, so it should already be the answer. It runs in the foreground and its report comes back as this tool's result; send `run_in_background: true` (where available) only when you have independent work to do meanwhile.

**문법·구조**: 지시와 이유가 번갈아 나옵니다. 명령문(`Use`, `Reach for`, `Read`, `Put`, `send`)이 뼈대이고 그 사이를 콜론, 줄표, 세미콜론이 메웁니다. 콜론은 두 번 다 앞말을 풀어 주는 자리입니다. 첫 콜론 뒤는 "대신한다"가 무슨 뜻인지, 둘째 콜론 뒤는 "답이 있는 공개 페이지"의 실례 둘입니다.
대용 표현이 촘촘합니다. `(if you do, just call it)` 의 `do` 는 `have a direct WebFetch tool` 을, `Without one` 의 `one` 은 `a WebFetch tool` 을 받습니다. 같은 명사를 되풀이하지 않아 문장이 짧아졌습니다. `a URL you were given` 은 관계대명사를 뺀 수동 관계절로, 누가 줬는지는 중요하지 않다는 표시입니다.
`Read the page rather than answer from memory` 에서 `rather than` 뒤는 동사원형(`answer`)입니다. 명령문 `Read` 와 같은 꼴로 맞춘 것이지요. 다섯째 문장은 `사실, so 지시` 를 세미콜론으로 두 번 이어 붙였습니다(`a summary is a task, so ask …; its report is …, so it should …`). 마지막 문장의 `only when … meanwhile` 은 예외를 좁게 허용하는 장치입니다.

**핵심 표현**:
- `stands in for that tool` — 없는 것의 자리를 대신 맡는다. 사람에게도 씁니다(`She's standing in for the manager this week`).
- `whenever a public page holds the answer` — 답이 거기 있다는 말을 `hold` 로 했습니다. `The logs hold the answer` 처럼 사물이 주어.
- `comes back as this tool's result` — 결과가 어떤 꼴로 돌아오는지는 `come back as`.

**격식 짝**:
- refined: Consult the source directly rather than relying on recollection. (작성)
- plain: Go read the page. Don't answer from memory. (작성)
- refined: The agent's report is the only material returned to you; it should therefore be complete in itself. (작성)
- plain: All you get back is the report, so make sure it already answers the question. (작성)

<sub>출처: transcript:english-study c98cf539 에이전트 목록(web-fetch 설명, 앞 여섯 문장)</sub>

---

## 단락 3

**Heading into quarterly planning**, I spent the morning **turning a pile of tracker activity into a readable narrative**, and it was harder than I expected. The tickets show what we closed, but they don't show **how work actually gets done** on this team. Half of our on-call process still lives in two people's heads, so I **jotted down** every step while Mina **walked me through** it. We also have no **escalation path for when things go wrong** at night, which worries me more than the missing docs. I've put both items in the tracker so they don't **rot into "later means never."** All my **findings go in the doc, not chat**, and I'll **keep you posted** as I fill it in.

**문법·구조**: 팀 채널에 올리는 중간 보고입니다. 첫 문장은 분사구문 `Heading into …` 로 시점을 깔았는데, 분사의 주어가 주절 주어 `I` 와 같아야 한다는 규칙을 지켰습니다. 시제는 넷으로 갈립니다. 오전에 한 일은 과거(`spent`, `jotted down`, `walked`), 늘 그런 사실은 현재(`show`, `lives`, `have`), 해 놓아서 지금 결과가 남은 일은 현재완료(`I've put`), 앞으로 할 일은 `I'll`.
넷째 문장의 `, which worries me` 는 앞 절 전체를 받는 which 입니다. 선행사가 명사 하나가 아니라 "밤에 넘길 경로가 없다"는 사실 전부라서 동사가 단수(`worries`)입니다. 다섯째 문장의 `so they don't rot` 는 that 이 빠진 목적의 so. 마지막 문장의 `as I fill it in` 은 "채워 가는 대로"로, `while` 보다 두 일이 나란히 진행된다는 느낌이 셉니다.

**핵심 표현**:
- `harder than I expected` — 기대와 어긋났다고 말하는 가장 흔한 틀. `took longer than I expected` 도 같은 꼴입니다.
- `lives in two people's heads` — 문서 없이 사람 머릿속에만 있다. 장소 주어 대신 지식을 주어로 세웁니다.
- `fill it in` — 빈칸을 채워 넣다. `fill out a form`(양식 전체를 작성)과 구분합니다.

**격식 짝**:
- plain: Half of our on-call process still lives in two people's heads. (작성)
- refined: Much of the on-call procedure remains undocumented and is known to only two members of the team. (작성)
- plain: I'll keep you posted as I fill it in. (작성)
- refined: I will provide updates as the document progresses. (작성)

<sub>출처: 모범 단락(작성) — 굵은 표현은 배치의 operations·upnote·ponytail-debt·wizard 스킬 설명과 Claude Docs 안내문에서 가져옴</sub>
