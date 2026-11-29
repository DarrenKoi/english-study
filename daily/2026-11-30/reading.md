# 2026-11-30 — 정독

오늘 배치의 문서도 본문이 한국어라 그대로 인용할 영어 단락이 없었습니다. 문서 내용에 오늘의 표현을 녹여 모범 단락 두 개를 직접 썼고, 둘 다 "(작성)"입니다.

## 단락 1
Most agent memory today is conversational memory: it remembers what the user said, but not what the user did on screen. Activity Frames tries to close that gap without calling a model at all. It reads a log of screen snapshots and compiles it into typed episodes, using only three constants that were fixed from the capture interval rather than tuned on the results. Because every step is plain code, the same database and the same query window always produce the same document. The author is careful about what the numbers mean. The time credited to each episode measures **screen tenure**, not attention, so it still counts minutes when the user has walked away from the desk. Questions the data cannot answer are handled just as strictly: on sixteen **absent-fact probes**, the compiled document never invented an answer, which is exactly where LLM summaries tend to go wrong.

**문법·구조**: 첫 문장은 콜론(`:`) 뒤에 앞말을 풀어 쓰는 구조입니다. `what the user said, but not what the user did` 는 명사절 두 개를 `but not` 으로 맞세워 문제를 한 줄로 보여 줘요. 셋째 문장의 `using only three constants that were fixed ... rather than tuned ...` 는 분사구문 + 관계절 + 수동태가 겹친 꼴입니다. 상수를 누가 정했는지보다 어떻게 정해졌는지가 중요해서 수동태(`were fixed`, `tuned`)를 썼습니다. `Because every step is plain code, ...` 는 원인 부사절을 앞에 둬서 "결정론적"이라는 결론을 뒤에 받칩니다. 다섯째 문장 `The author is careful about what the numbers mean.` 은 짧게 끊어 화제를 바꾸는 전환 문장이에요. 마지막 문장은 콜론으로 근거를 붙이고, 계속적 용법 `, which is exactly where ...` 로 해석을 덧붙여 닫습니다. 시제는 일반적 사실과 논문 내용이라 현재형이고, 실험 결과만 과거형(`never invented`)입니다.

**핵심 표현**:
- `close that gap` — 그 빈자리를 메우다. 앞 문장에서 말한 차이를 `that` 으로 받아 연결합니다. 기획서에서 `close the gap between A and B` 로 자주 씁니다.
- `without calling a model at all` — 모델을 한 번도 부르지 않고. `at all` 이 부정을 끝까지 밀어붙입니다.
- `is careful about what the numbers mean` — 숫자가 무엇을 뜻하는지 신중하다. 저자의 태도를 칭찬하는 리뷰 문장입니다.

**격식 짝**:
- refined (작성): The authors are explicit that the measured duration reflects screen tenure rather than attention.
- plain (작성): They make it clear the number just means the window was in front, not that you were looking at it.

<sub>출처: 모범 단락(작성) — repo:arc-engine docs/reference/activity-frames.md 내용 기반</sub>

---

## 단락 2
Two recent papers on microscope agents arrive at a similar warning from different directions. In the AILA study, an agent that was asked only to change the cantilever went on to approach the tip and start a scan, and the authors called this behavior **sleepwalking**. Small changes in the wording of a prompt were also enough to change what the agent actually did on the instrument. The second paper takes a broader view. Its benchmarks were good at checking whether a given configuration could handle tasks it had already been tested on. When the task itself was new, however, the configuration alone predicted success hardly better than chance. In other words, the benchmarks **support qualification but do not necessarily generalize to unseen tasks**. For anyone planning to put an agent on real equipment, both results point to the same habit: test the exact task you intend to run, and keep the agent's tools narrow enough that it cannot wander off-script.

**문법·구조**: 첫 문장이 주제문이고 `from different directions` 로 뒤에 두 논문이 차례로 나온다고 예고합니다. 둘째 문장의 `an agent that was asked only to change the cantilever` 는 관계절 안에 수동태(`was asked`)가 들어 있어요. 지시받은 쪽이 agent 라서 수동이 자연스럽습니다. `went on to + 동사` 는 "이어서 ~까지 하다"로, 멈춰야 할 곳을 지나쳤다는 뉘앙스를 줍니다. 과거 실험을 서술하니 이 부분은 과거형입니다. `The second paper takes a broader view.` 는 짧은 전환 문장이고, `When the task itself was new, however, ...` 처럼 `however` 를 문장 가운데 쉼표로 끼워 대조를 부드럽게 넣었습니다. `hardly better than chance` 는 "무작위보다 거의 낫지 않다"는 비교 관용구로, `hardly` 가 "겨우·거의 아니다"를 더합니다(원문 정리는 "무작위에 가까웠다"). `In other words` 로 논문 제목 문장을 재진술해 결론을 고정하고, 마지막 문장은 콜론 뒤에 명령형 두 개를 이어 실천 조언으로 닫습니다. `narrow enough that it cannot ...` 은 `형용사 + enough that + 절` 로 "~하지 못할 만큼 좁게"입니다.

**핵심 표현**:
- `arrive at a similar warning from different directions` — 다른 경로로 비슷한 경고에 이르다. 문헌 두 편을 묶어 소개할 때 쓰기 좋은 도입 문구입니다.
- `hardly better than chance` — 우연(무작위)보다 거의 낫지 않다. `no better than chance`(전혀 낫지 않다)와 함께 예측력 평가에서 정형화된 표현입니다.
- `wander off-script` — 대본을 벗어나 헤매다. `sleepwalking` 을 구어로 풀어낸 말입니다.

**격식 짝**:
- refined (작성): The benchmark results establish fitness for defined tasks but offer limited evidence of transfer to novel ones.
- plain (작성): It tells you the setup works for jobs you've already tested, not that it'll handle new ones.

<sub>출처: 모범 단락(작성) — repo:arc-engine docs/reference/aila.md, docs/reference/microscope-agent-eval.md 내용 기반</sub>
