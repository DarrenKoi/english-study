# 2026-12-01 — 정독

오늘 문서는 본문이 한국어라 인용할 영어 단락이 대화 기록에서만 나왔습니다. 단락 1·2는 원문 그대로이고, 단락 3은 provider 선택 규칙 문서 내용에 오늘 표현을 녹여 직접 쓴 모범 단락(작성)입니다.

## 단락 1
I installed archify (v3.3.2) globally at `~/.agents/skills/archify`, and Claude Code can already use it as `archify`. Before installing I checked the source repo `tt-a1i/archify`: 101K stars, 130K+ installs listed on skills.sh, Apache-2.0 license. One harmless error: the installer also tried to set it up for PromptScript, which can't take global installs. Nothing else was affected. What it does: it draws 10 diagram types as standalone HTML (architecture, sequence, ERD and others) and analyzes how a codebase is structured. Watch out: its description says it will make one-page explainer pages by default for complex flows, comparisons and reports, even when you don't ask for one. That could clash with your Artifact and Bento workflow. To limit it to explicit requests, add the line `[archify explainer: on-demand]` to your global `~/.claude/CLAUDE.md`. I haven't added it; tell me if you want it.

**문법·구조**: 작업 보고의 정석 순서입니다. 결과(설치함) → 근거(확인한 것) → 부작용 → 기능 → 주의점 → 다음 행동 제안으로 갑니다. 첫 문장은 과거형 `installed` 로 끝난 일을, 이어지는 `can already use` 는 현재 상태를 말해요. 시제가 바뀌는 지점이 "한 일"과 "지금 상황"의 경계입니다. 둘째 문장은 콜론 뒤에 근거를 명사구로만 나열해 숫자가 바로 보이게 했고, `which can't take global installs` 는 계속적 용법 관계절로 PromptScript 에 이유를 덧붙입니다. `One harmless error:`, `What it does:`, `Watch out:` 처럼 콜론 꼬리표가 문단 안 소제목 역할을 해요. 주의점에서는 `will make ... by default` 로 기본 동작을 말하고 `even when you don't ask for one` 으로 문제를 콕 집습니다. `one` 은 앞의 `explainer page` 를 받는 대명사예요. 마지막 두 문장은 `To + 동사원형`(목적) + 명령문, 그리고 현재완료 부정 + 명령문입니다. "방법은 이렇고, 아직 안 했으니 결정은 당신이"로 닫는 구조입니다.

**핵심 표현**:
- `which can't take global installs` — `take` 가 "받아 주다". 도구가 지원하지 않는다는 말을 구어로 가볍게 합니다.
- `That could clash with your ... workflow.` — `could` 로 가능성만 말하는 정중한 경고.
- `I haven't added it; tell me if you want it.` — 제안만 하고 결정권은 넘기는 맺음말.

**격식 짝**:
- refined (작성): Note that this behaviour may conflict with your existing Artifact and Bento workflow; it can be restricted to explicit requests by adding the following line.
- plain (작성): Heads-up, this might get in the way of how you use Artifacts and Bento. Add this line and it'll only kick in when you ask.

<sub>출처: transcript:pm-notes (archify 설치 보고, 원문 글머리를 단락으로 이어 붙임)</sub>

---

## 단락 2
Do not recommend a skill based solely on search results. Always verify: Install count — Prefer skills with 1K+ installs. Be cautious with anything under 100. Source reputation — Official sources (`vercel-labs`, `anthropics`, `microsoft`) are more trustworthy than unknown authors. GitHub stars — Check the source repository. A skill from a repo with <100 stars should be treated with skepticism.

**문법·구조**: 지침서 문체라 대부분 명령문(`Do not recommend`, `Always verify`, `Prefer`, `Be cautious`, `Check`)입니다. 첫 문장이 부정 명령으로 원칙을 세우고, `Always verify:` 뒤에 점검 항목 세 개가 `항목명 — 지시` 꼴로 이어져요. 대시 앞이 무엇을 보는지, 뒤가 어떻게 판단하는지입니다. 둘째 항목만 명령문이 아니라 비교급 평서문(`are more trustworthy than`)인데, 여기는 지시가 아니라 판단 근거를 설명하는 자리라서 그렇습니다. 마지막 문장은 `should be treated` 수동태로 행위자를 지웠어요. 누가 의심하든 똑같이 적용되는 규칙처럼 읽힙니다. 처음은 부정 명령, 끝은 수동 권고라서 강하게 열고 차분하게 닫는 흐름이 됩니다.

**핵심 표현**:
- `based solely on` — "그것만 보고". 부정 명령과 붙어 근거 하나로 판단하지 말라는 뜻이 됩니다.
- `Be cautious with anything under 100.` — `anything under + 수치` 로 기준선을 짧게 긋기.
- `should be treated with skepticism` — 의심부터 하라는 정중한 권고. 구어로는 `take it with a grain of salt`.

**격식 짝**:
- refined (작성): Packages hosted in repositories with fewer than 100 stars warrant additional scrutiny before adoption.
- plain (작성): If the repo has under 100 stars, I'd be a bit wary of it.

<sub>출처: transcript:pm-notes (find-skills 스킬 Step 4 "Verify Quality Before Recommending")</sub>

---

## 단락 3
In this codebase, a feature serves office data only when two separate conditions hold: the process is running in the office, and the feature's adapter file actually exists. Most of the time, each feature is resolved on its own, and nothing else is affected. A few adapters, however, read their data through another feature, and that is where the trouble starts. If `storage` is switched to office data while `sem_list` is still on mock, the two sides of the join come from different sources and never match. The page returns 200 with an empty table, and the logs stay silent. A result like that should be treated with skepticism, because a healthy status code alone says nothing about whether the data is real. For this reason, the dependency rules are not left to the adapters, which are ignored by git and could clash from one machine to the next. They live in a shared table, and the server refuses to boot when a pair does not line up.

**문법·구조**: 첫 문장이 규칙(두 조건)을 세우고, 콜론 뒤에서 `and` 로 조건 두 개를 병렬로 늘어놓습니다. `only when ... hold` 는 "~일 때에만 성립한다"로, `hold` 가 조건이 참이라는 뜻이에요. 둘째 문장이 평소 상황, 셋째 문장이 `however` 로 예외를 엽니다. `that is where the trouble starts` 는 관계부사 `where` 로 "바로 그 지점에서"를 강조하는 구어적 전환이에요. 넷째 문장 `If A is switched ... while B is still on mock` 은 조건절 안에 `while` 대조절이 들어가 두 설정이 엇갈린 상태를 그립니다. 다섯째 문장은 짧은 평서문 두 개를 `and` 로 이어 증상을 담담하게 보여 줘요. 그다음 `should be treated with skepticism, because ...` 로 해석과 근거를 붙이고, `For this reason` 으로 설계 결정을 꺼냅니다. `which are ignored by git` 은 계속적 용법 관계절에 수동태를 넣어 adapter 의 성질을 덧붙인 것이고, 마지막 문장은 짧게 결론만 말합니다. 시제는 시스템 동작을 설명하는 글이라 처음부터 끝까지 현재형입니다.

**핵심 표현**:
- `that is where the trouble starts` — 문제가 시작되는 지점을 짚는 전환 문장. 발표나 설명에서 긴장을 올릴 때 씁니다.
- `the logs stay silent` — 로그에 아무것도 안 남는다. `stay + 형용사` 로 상태가 유지됨을 말합니다.
- `does not line up` — 짝이 맞지 않는다. `match` 보다 구어적이고 "정렬이 어긋났다"는 그림이 있어요.

**격식 짝**:
- refined (작성): A successful status code should not be taken as evidence that the underlying data is genuine.
- plain (작성): Getting a 200 doesn't mean the data's real.

<sub>출처: 모범 단락(작성) — repo:skewnono_v3_nuxt docs/back-end/provider-selection.md 내용 기반</sub>
