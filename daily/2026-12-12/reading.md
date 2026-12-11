# 2026-12-12 — 정독

오늘 대화는 거의 한국어라 영어 단락은 대화에 실려 온 글에서 골랐습니다. 하나는 하위 에이전트가 논문 PDF 를 읽지 못했다고 보고한 대목이고, 다른 하나는 Herdr 스킬 문서가 에이전트 상태 `idle` 과 `done` 을 가르는 설명입니다. 원문은 불릿과 문단 사이 줄바꿈이 있었고, 여기서는 문장만 이어 붙였습니다.

## 단락 1

The fetch returned HTTP 200, application/pdf, about 5.09 million characters. The PDF was saved to a local file, which the harness reports; I am not giving the path. WebFetch returned only compressed PDF streams for the first 39,920 characters. The extracted summary said the text was unreadable and truncated. Affiliations, acknowledgements, Samsung mentions, MIIC and Carinthia sizes, training details, results tables, ablations, limitations and the code or data URL are all unknown to me. A local PDF text extractor (for example pdftotext) on the saved file would likely work. Sending the same URL again would fail the same way.

**문법·구조**: 실패 보고의 순서가 그대로 문단 뼈대입니다. 일어난 일(과거형 `returned`, `was saved`, `said`) → 그래서 지금 모르는 것(현재형 `are all unknown to me`) → 다음에 통할 방법과 안 통할 방법(가정의 `would`). 시제가 세 번 바뀌는데 바뀔 때마다 이야기 단계도 넘어갑니다. 둘째 문장의 `, which the harness reports` 는 앞 절 전체를 받는 계속적 관계절이고, 세미콜론 뒤 `I am not giving the path` 는 현재진행형으로 "지금 이 보고에서 일부러 안 준다"는 의도를 드러냅니다. 다섯째 문장은 명사 열 개를 주어로 길게 늘어놓고 `are all unknown to me` 로 한 번에 닫습니다. 모르는 항목을 숨기지 않고 전부 세어 보이는 방법이죠. 마지막 두 문장은 주어가 각각 명사구(`A local PDF text extractor ... on the saved file`)와 동명사구(`Sending the same URL again`)인데, 둘 다 "만약 ~한다면"을 품고 있어서 `if` 없이 `would` 가 옵니다. `would likely work` 는 해 보지 않은 일이라 `likely` 로 한 칸 낮췄고, `would fail` 은 같은 실패를 이미 봤으니 단정했습니다.

**핵심 표현**:
- `are all unknown to me` — "없다"가 아니라 "나는 모른다". 못 읽은 것과 없는 것을 가르는 한 줄입니다.
- `would likely work` — 검증 안 된 제안에 붙이는 수위. `should work` 보다 조심스럽고 `might work` 보다 믿음이 있습니다.
- `would fail the same way` — 같은 시도를 되풀이하지 말라는 경고. `the same way` 가 전치사 없이 부사 노릇을 합니다.

**격식 짝**:
- refined (작성): *The contents of the PDF could not be extracted, and a repeated request is unlikely to yield a different result.*
- plain (작성): *I couldn't read the PDF, and trying the same link again won't help.*
- refined (작성): *A local text-extraction tool would in all likelihood succeed where the fetch did not.*
- plain (작성): *Running pdftotext on the saved file should do it.*

<sub>출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (BMVC 논문 PDF 항목)</sub>

---

## 단락 2

An agent that first opens at its prompt reports `idle`, including in a background pane. After a working or blocked agent completes, it reports `done` when its tab or workspace is in the background. It reports `idle` when it completes in the active tab while the foreground client is focused. If the foreground client is explicitly unfocused, completion can become `done` even in the active tab. Focusing a pane, switching to its tab, or regaining outer terminal focus marks the visible tab as seen, so `done` becomes `idle`. Switching away does not turn an existing `idle` status into `done`; `done` is created by a later completion while the pane is unseen.

**문법·구조**: 규칙을 적는 글이라 처음부터 끝까지 현재형입니다. 문장마다 `when`, `while`, `After`, `If` 가 조건을 달고 주절이 결과를 말하는데, 조건이 서로 겹치지 않게 `in the background` ↔ `in the active tab`, `focused` ↔ `unfocused` 로 짝을 맞췄습니다. 첫 문장의 `that first opens at its prompt` 는 주어를 좁히는 제한적 관계절이고 쉼표가 없습니다. 넷째 문장에서 `can become` 으로 조동사가 바뀝니다. 앞의 `reports` 는 "항상 그렇다"였고 `can` 은 "그럴 때가 있다"라서, 예외 규칙임을 동사 하나로 알립니다. 다섯째 문장은 동명사구 셋(`Focusing`, `switching`, `regaining`)이 `or` 로 묶인 주어인데 동사는 단수 `marks` 입니다. 셋 중 어느 하나가 일어나도 된다는 뜻이라 단수로 받습니다. 마지막 문장만 수동태(`is created by`)입니다. 누가 만드는지보다 `done` 이 언제 생기는지가 화제라서 `done` 을 주어 자리에 세웠습니다.

**핵심 표현**:
- `marks the visible tab as seen` — `mark A as B` 로 상태를 바꿔 표시한다. `mark as read`, `mark as done` 과 같은 틀.
- `even in the active tab` — `even` 이 "보통은 아닐 자리에서도"를 더합니다. 예외를 한 단어로 알리는 자리.
- `does not turn A into B` — 상태가 바뀌지 않는다는 부정. 긍정문보다 오해를 막는 데 쓰입니다.

**격식 짝**:
- refined (작성): *A completion is reported as `done` only if it occurs while the pane is not being viewed.*
- plain (작성): *You only get `done` if the agent finished while you weren't looking.*

<sub>출처: transcript:pm-notes [user] 스킬 본문 (Herdr, "Control agents through panes")</sub>
