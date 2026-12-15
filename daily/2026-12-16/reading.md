# 2026-12-16 — 정독

인용 단락 둘은 조사 에이전트의 영어 보고서에서 골랐습니다. 단락 1 은 나란히 있던 항목 두 개를, 단락 2 는 항목 하나를 글머리표만 빼고 그대로 이었습니다. 단락 3 은 오늘 나온 질문 "20,500시간은 너무 오래 걸리는데?"에 영어로 답해 보는 모범 단락입니다.

## 단락 1

Closed loop, not one-shot. Each step it reads the latest frames and recent mouse state, then predicts the next cursor action. Each prediction is one forward pass. Rate: a new prediction "about every 133 ms, or as fast as the network and the GPU allow." Frames are about 200 ms apart on a 4090-class GPU. The server turns each prediction into 4 mouse states, 33 ms apart. The blog says actual execution speed depends on inference and network latency.

**문법·구조**: 첫 문장은 주어도 동사도 없이 결론만 던지고, 나머지 여섯 문장이 그 근거를 댑니다. 시제는 끝까지 현재형입니다. 한 번 일어난 일이 아니라 늘 그렇게 동작하는 방식이라서입니다. 둘째 문장의 `Each step` 은 전치사 없이 쓴 시간 부사구로 `At each step` 과 같습니다. 이어지는 `reads ..., then predicts ...` 는 `and` 없이 `then` 만으로 순서를 이었는데 격식 있는 글이라면 `and then` 이 안전합니다. 넷째 문장은 `Rate:` 라는 이름표 뒤에 값을 붙인 메모체이고, 따옴표 안이 발표문의 원래 표현입니다. `200 ms apart` 와 `33 ms apart` 는 간격을 말하는 같은 틀인데 앞은 `are` 의 보어, 뒤는 쉼표 뒤에서 `4 mouse states` 를 꾸밉니다. `turns A into B` 는 입력을 다른 꼴로 바꾼다는 뜻이고요. 마지막 문장은 `The blog says` 로 출처를 밝혀 글쓴이가 직접 잰 값이 아님을 알립니다.

**핵심 표현**:
- `as fast as the network and the GPU allow` — 상한을 숫자 대신 조건으로 말하기.
- `33 ms apart` — 33ms 간격으로. 거리에도 씁니다(`two meters apart`).
- `depends on` — "~에 달렸다". 확답을 피하면서 무엇을 확인해야 하는지 알려 줍니다.

**격식 짝**:
- refined: *The system operates in a closed loop, updating its output in response to each new frame.* (작성)
- plain: *It keeps looking at the screen and adjusts as it goes.* (작성)
- refined: *Actual execution speed is subject to inference and network latency.* (작성)
- plain: *How fast it really runs depends on your GPU and your connection.* (작성)

<sub>출처: transcript:pm_notes [subagent report] Dexter-1 조사, 1. How the model acts</sub>

---

## 단락 2

PARTLY CONFIRMED. Table 14 "Engineering Assistant Chatbot Human Evaluation" (Summary) gives single averages. ChipNeMo-70B-Steer: 4.80 without RAG and 5.26 with RAG. GPT-4: 2.84 without RAG and 4.52 with RAG. The upper ends of your ranges (5.12 without RAG, 5.68 with RAG) are NOT FOUND in the parts I read. They may be per-category values in the appendix (Figure 17, a figure) that I did not read. Verbatim Sec. 3.5 says ChipNeMo-70B-Steer "outperforms GPT-4 in all categories".

**문법·구조**: 검증 보고의 본보기입니다. 판정(`PARTLY CONFIRMED`)이 맨 앞에 서고 찾은 것, 못 찾은 것, 짐작, 원문 인용이 차례로 나옵니다. 확신의 정도가 동사에서 갈립니다. 표에서 읽은 것은 `gives`, 못 찾은 것은 `are NOT FOUND`, 짐작은 `may be` 입니다. 표와 논문이 주어일 때 `gives`, `says` 처럼 현재형을 쓰는 것은 글에 적힌 내용이 지금도 그대로이기 때문입니다. 반대로 `I did not read` 는 이번 조사에서 한 일이라 과거형이고요. `that I did not read` 는 바로 앞의 괄호가 아니라 `the appendix` 쪽에 걸립니다. 괄호 때문에 선행사와 멀어졌으니 직접 쓸 때는 문장을 나누는 편이 읽기 쉽습니다. `Verbatim Sec. 3.5 says` 의 `Verbatim` 은 "원문 그대로 옮기면"이라는 표시로, 앞의 `(Summary)` 와 짝을 이뤄 인용과 요약을 구분합니다.

**핵심 표현**:
- `the upper ends of your ranges` — 제시한 범위들의 위쪽 값.
- `in the parts I read` — 확인 범위를 스스로 좁히는 단서. 없다고 단정하지 않습니다.
- `per-category values` — 항목별 값. `per-user`, `per-task` 처럼 만듭니다.

**격식 짝**:
- refined: *The higher figures could not be located in the sections reviewed; they may appear in the appendix.* (작성)
- plain: *I couldn't find the higher numbers in what I read. They might be in the appendix.* (작성)

<sub>출처: transcript:pm_notes [subagent report] 논문 수치 대조, 3. ChipNeMo 항목 c</sub>

---

## 단락 3

The 20,500 hours is not calendar time; it is the total across all the GPUs. ChipNeMo ran on 128 A100s at once, so the job works out to about 160 hours, or roughly a week. That figure also covers a much bigger task than ours: additional pretraining of an entire 70B model on about 24 billion tokens. What we are considering is far smaller. With LoRA, only a small adapter is trained while the base weights stay frozen, so a 27–35B model should take one or two days on one or two H200s. That last number is an estimate, not a measurement, and it will change with the amount of data. If the slide says only "20,500 GPU hours," people will assume we could never afford it.

**문법·구조**: 오해를 푸는 설명이라 `not A; it is B` 로 시작합니다. 세미콜론은 두 문장이 한 생각임을 보여 줍니다. `The 20,500 hours is` 는 복수처럼 보이지만 합계 하나로 보아 단수로 받았습니다. 둘째 문장의 `ran` 은 이미 끝난 실험이라 과거형이고 `works out to` 는 지금 계산해 보니 그렇다는 뜻이라 현재형입니다. 셋째 문장은 콜론 뒤에서 `a much bigger task` 의 정체를 풀어 줍니다. 넷째 문장은 `What we are considering` 이 통째로 주어인데, 화제를 "저쪽"에서 "우리"로 돌릴 때 좋은 틀입니다. 다섯째 문장의 `while` 은 "~하는 동안"보다 "한쪽은 학습되고 한쪽은 그대로"라는 대비에 가깝습니다. `should take` 는 의무가 아니라 근거 있는 예상이고, 다음 문장이 곧바로 추정임을 밝힙니다. 마지막은 `If + 현재, will` 로 장표를 왜 고쳐야 하는지 말합니다.

**핵심 표현**:
- `calendar time` — 달력으로 센 시간. 여럿이 나눠 쓴 총량은 `GPU hours` 로 구분합니다.
- `works out to` — 계산하면 ~가 된다.
- `an estimate, not a measurement` — 추정과 측정을 갈라 말하기.

**격식 짝**:
- refined: *The reported figure represents aggregate GPU time rather than elapsed time.* (작성)
- plain: *That's all the GPUs added together, not how long it actually took.* (작성)
- refined: *This value is an estimate and will vary with the volume of training data.* (작성)
- plain: *That's a rough guess, and it depends on how much data we use.* (작성)

<sub>출처: 모범 단락(작성). 수치는 transcript:pm_notes 의 ChipNeMo 조사와 어시스턴트 추정</sub>
