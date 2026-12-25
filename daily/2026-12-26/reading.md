# 2026-12-26 — 정독

단락 1은 승인 없이 고친 파일을 어떻게 처리할지 정리한 리뷰 티켓이고, 단락 2는 오늘 반도체 기사 표현을 엮어 직접 쓴 글입니다.

## 단락 1

The change is behavior-preserving and the motivation is genuine, but it is unsanctioned. Either amend the spec (a short §10 note recording the exception and why the collision forced it) or revert to per-file constants under names that cannot collide. Deliverable is the recorded decision plus code and spec agreeing. […] The fence exists so a reviewer can trust "recipe-tat untouched" when assessing regression risk; an unrecorded exception means the next session reads §10 as true when it no longer is. Note the collision is already fixed either way — this ticket is about the record, not the code behavior.

**문법·구조**: 스펙 10절은 "이 작업에서 recipe-tat 코드는 읽기만 한다"고 울타리를 쳐 두었는데 이름 충돌을 고치느라 그 파일을 건드렸습니다. 글은 평가, 선택지, 결과물, 이유, 범위 순서로 나아갑니다.
첫 문장은 좋은 점 둘을 `and` 로 묶어 먼저 인정하고 `but` 뒤에 문제 하나를 놓았습니다. 순서를 뒤집어 `It is unsanctioned, but the motivation is genuine` 이라고 쓰면 봐주자는 글이 됩니다. 영어에서는 `but` 뒤에 온 말이 결론으로 읽힙니다.
둘째 문장은 `Either amend … or revert …` 로 명령형 동사 둘을 나란히 세웠습니다. `either` 바로 뒤가 동사 원형이면 `or` 뒤도 동사 원형이어야 합니다. 괄호 안의 `recording` 은 `note` 를 꾸미는 현재분사로 `a note that records` 를 줄인 꼴입니다.
셋째 문장의 `code and spec agreeing` 은 "코드와 스펙이 일치하는 상태"라는 명사 덩어리입니다. 동명사 앞에 의미상 주어를 그대로 붙였습니다. 맨 앞 `Deliverable` 에 관사가 없는 것은 티켓 특유의 메모체라서 일반 글이라면 `The deliverable is` 로 씁니다.
`The fence exists so a reviewer can trust` 의 `so` 는 결과가 아니라 목적입니다. `so that` 에서 `that` 이 빠졌고 뒤에 `can` 이 따라옵니다. 세미콜론은 "울타리가 있는 이유"와 "그게 깨지면 생기는 일"을 접속사 없이 맞붙였습니다.

**핵심 표현**:
- `the motivation is genuine, but it is unsanctioned` — 이유는 정당하나 승인은 없었다. 사람을 탓하지 않고 절차만 짚습니다.
- `reads §10 as true when it no longer is` — 이제 사실이 아닌데 사실로 읽는다. `when` 은 "~인데도".
- `either way` — 어느 쪽을 고르든. 앞에서 준 두 선택지를 받아 "충돌은 이미 해결됐다"를 못 박습니다.

**격식 짝**:
- refined: The change is behavior-preserving and the motivation is genuine, but it is unsanctioned. (원문)
- plain: It doesn't break anything and I get why you did it, but nobody signed off on it. (작성)
- refined: This ticket is about the record, not the code behavior. (원문에서 줄임)
- plain: The code's fine. We just need to write down what we decided. (작성)

<sub>출처: repo:skewnono-design-refresh docs/tickets/fail-issue/03-record-recipe-tat-edit-decision.md</sub>

---

## 단락 2

Memory makers want taller stacks, but the total height of an HBM4 module is capped at 775 microns. To fit more layers, SK hynix had to **cut** chip thickness, gap height, and bump pitch roughly **in half**. Thinner dies warp more easily, and that is where the bonding method matters. MR-MUF handles the warpage better **at the cost of** higher thermal resistivity. TC-NCF keeps the resistivity low but is sensitive to warpage. Hybrid bonding does away with bumps altogether. Bumps are still cheaper, but **only if** yield can be maintained as they shrink. For now, the 12-high stack is in production, and the 16-high version is still **under qualification**.

**문법·구조**: 하고 싶은 것과 막는 것을 첫 문장에서 `but` 으로 부딪치고, 그 뒤로 해결책과 대가를 하나씩 풀어 갑니다.
일반적인 사실과 지금 상태는 현재형(`want`, `warp`, `is capped`, `is in production`)이고 과거형은 `had to cut` 한 군데뿐입니다. 회사가 이미 해낸 일이라서입니다. `have to` 의 과거라 "어쩔 수 없이 줄였다"는 느낌도 함께 실립니다.
`is capped at` 은 수동태입니다. 누가 정했는지(JEDEC 규격)보다 한도가 있다는 사실이 중요해서 행위자를 뺐습니다.
둘째 문장의 `To fit more layers` 는 문장 앞에 놓인 목적의 to 부정사입니다. 이 자리의 to 부정사는 주절 주어와 짝이 맞아야 합니다. 층을 더 넣으려는 주체가 `SK hynix` 라서 자연스럽습니다.
셋째 문장의 `that is where …` 는 앞 내용을 통째로 받아 "바로 그 대목에서"라고 화제를 넘기는 연결입니다. `where` 가 장소가 아니라 상황을 가리킵니다.
MR-MUF 와 TC-NCF 를 말한 두 문장은 장점과 단점의 순서가 같습니다. 앞은 `at the cost of` 로, 뒤는 `but` 으로 이어 같은 틀이 되풀이되는 단조로움을 피했습니다.

**핵심 표현**:
- `at the cost of higher thermal resistivity` — 열저항률이 높아지는 대가로. 돈이 아니라 잃는 것을 말합니다.
- `does away with` — 아예 없애다. `removes` 보다 말에 가깝고 뒤에 `altogether` 가 잘 붙습니다.
- `under qualification` — 합격 판정을 받는 중. `under review` 와 같은 구조입니다.

**격식 짝**:
- refined: MR-MUF handles the warpage better at the cost of higher thermal resistivity. (작성)
- plain: MR-MUF deals with bending better, but it doesn't let heat out as well. (작성)
- refined: Bumps are still cheaper, but only if yield can be maintained as they shrink. (작성)
- plain: Bumps are cheaper for now, as long as they keep working when they get smaller. (작성)

<sub>출처: 모범 단락(작성) — 사실 관계는 transcript:pm-notes 892ca8a9 의 semiengineering·ServeTheHome 기사 인용을 따름</sub>
