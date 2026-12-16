# 2026-12-17 — 정독

인용 단락 둘은 대화에 함께 실린 영어 지침에서 골랐습니다. 단락 1 은 이어진 세 문단을, 단락 2 는 한 문단을 줄바꿈만 풀어 그대로 옮겼습니다. 단락 3 은 오늘 한 장비 명부 작업을 동료에게 영어로 알리는 모범 단락입니다.

## 단락 1

Updating only the doc is the failure mode to avoid: the doc is read when someone writes an office adapter, but `mock.py` is what every home session actually runs against. A fact recorded in one and not the other is a fact the next home session will contradict.

"Update mock.py" usually means the **docstring** — what the mock stands in for, and where it deliberately differs (grain, ranges, fabricated correlations). Change generated values when the current ones would teach something false about the real data.

**A mock resembles the real thing as closely as what we know allows.** Copy every confirmed property — the shape of an identifier, which axes vary independently, how wide the spread is, whether nulls appear — because a mock that is tidier than the office is a mock that hides the office's bugs. Where the real value is genuinely unknown, fabricate a plausible one and mark it `OFFICE-VERIFY`: the provenance marks below are what separate a guess from a confirmed fact, so a guess never has to be avoided, only labelled.

**문법·구조**: 규칙마다 이유가 따라붙는 글입니다. 첫 문장은 동명사구 `Updating only the doc` 가 주어이고 콜론 뒤에서 왜 안 되는지를 풉니다. 그 안에서 `the doc is read`(수동)와 `every home session actually runs against`(능동)가 맞섭니다. 문서는 가끔 읽히고 mock 은 매번 쓰인다는 대비입니다. `A fact ... is a fact ...` 와 `a mock that ... is a mock that ...` 은 주어를 보어 자리에서 되풀이하는 같은 틀로, 앞의 조건을 갖추면 뒤의 결과를 피할 수 없다고 못박습니다. `recorded in one and not the other` 는 `that is` 가 빠진 과거분사구입니다. 줄표 사이의 목록은 `the shape of`, `which axes`, `how wide`, `whether` 로 시작하는데, 명사 하나와 간접의문문 셋이 모두 `property` 의 예시입니다. 간접의문문이라 `how wide is the spread` 가 아니라 `how wide the spread is` 어순이고요. 마지막의 `never has to be avoided, only labelled` 는 뒤쪽에서 `has to be` 를 생략했습니다.

**핵심 표현**:
- `the failure mode to avoid` — 피해야 할 전형적인 실패 방식. `mistake` 보다 "이렇게 망가지는 길"이라는 느낌이 강합니다.
- `stands in for` — 진짜를 대신하다. 대역 배우나 대리 참석에도 씁니다.
- `as closely as what we know allows` — 아는 만큼 최대한 가깝게. 한계를 조건으로 적는 `as ... as ... allow` 틀입니다.

**격식 짝**:
- refined: *Where the actual value is unknown, a plausible substitute should be supplied and clearly marked as unverified.* (작성)
- plain: *If you don't know the real value, make up a believable one and say it's a guess.* (작성)
- refined: *Test data that is cleaner than production data will conceal production defects.* (작성)
- plain: *If your fake data is too neat, you won't see the real bugs.* (작성)

<sub>출처: transcript:skewnono-v3-nuxt [project CLAUDE.md] Office DB knowledge lands in TWO places, always</sub>

---

## 단락 2

Never lazy about understanding the problem. The ladder shortens the solution, never the reading. Trace the whole thing first — every file the change touches, the actual flow — before picking a rung. Laziness that skips comprehension to ship a small diff is the dangerous kind: it dresses up as efficiency and ships a confident wrong fix. Read fully, then be lazy.

**문법·구조**: 다섯 문장이 짧고 단호합니다. 첫 문장은 `You are` 나 `Be` 가 빠진 구호이고 셋째와 다섯째는 명령문입니다. 둘째 문장의 `never the reading` 은 `it never shortens the reading` 에서 겹치는 동사를 덜어 낸 꼴입니다. `first` 와 `before picking` 은 순서를 두 번 말하는 셈인데, 이 순서가 글의 요점이라 일부러 겹쳤습니다. `before` 뒤는 전치사 다음이라 `-ing` 입니다. 넷째 문장이 가장 길고 무겁습니다. 주어 `Laziness` 를 관계절 `that skips comprehension to ship a small diff` 가 좁혀서 게으름 전체가 아니라 이런 게으름만 위험하다고 말합니다. 콜론 뒤의 `it` 은 그 게으름이고 사람처럼 옷을 입고(`dresses up`) 배포까지 합니다(`ships`). 긴 문장 뒤에 네 단어짜리 `Read fully, then be lazy` 로 끝나 기억에 남습니다.

**핵심 표현**:
- `dresses up as efficiency` — 효율인 척 꾸미다. `dress up as` 는 원래 변장한다는 말입니다.
- `a confident wrong fix` — 자신만만하게 틀린 수정. 쉼표 없이 형용사를 겹쳐 "틀렸는데 당당하다"는 모순을 살렸습니다.
- `the dangerous kind` — 여러 종류 가운데 위험한 쪽. 앞에 나온 명사를 되풀이하지 않고 받습니다.

**격식 짝**:
- refined: *A small change made without a full understanding of the problem is not efficient; it merely appears to be.* (작성)
- plain: *A quick fix you don't understand isn't a shortcut. It just looks like one.* (작성)

<sub>출처: transcript:skewnono-v3-nuxt [ponytail 지침] When NOT to be lazy</sub>

---

## 단락 3

Both the connected and the pending tool lists now read from the same roster. They try the new Redis key first and fall back to the old one only if the new key is missing. An empty roster under the new key is treated as a real answer, so it does not trigger the fallback. My first version checked whether the key existed and then read it in a separate step, which meant the whole list could fail if the key disappeared in between. It now reads once and decides from that single result. All backend tests pass, but I have not been able to try this against the office Redis yet. Once you pull, please copy the adapter again and restart the server, even if you already copied the previous version.

**문법·구조**: 시제가 일을 나눕니다. 지금의 동작은 현재형(`read`, `try`, `is treated`), 고치기 전 구현은 과거형(`checked`), 아직 못 한 일은 현재완료(`have not been able to`)입니다. `fall back to ... only if` 는 대체 조건을 하나로 좁히고, 바로 다음 문장이 빈 명부라는 헷갈리기 쉬운 경우를 따로 짚습니다. 넷째 문장의 `, which meant` 는 앞 절 전체를 받아 "그 바람에 ~하게 됐다"로 이어 주는 관계절입니다. 쉼표가 꼭 있어야 하고 `that` 으로 바꾸지 못합니다. `could fail` 은 실제로 실패했다는 말이 아니라 그럴 여지가 있었다는 뜻입니다. 끝에서 둘째 문장은 된 것(`pass`)과 안 된 것(`have not ... yet`)을 `but` 하나로 나란히 놓아 확인 범위를 숨기지 않습니다. `Once you pull` 은 미래의 일이지만 시간절이라 현재형입니다.

**핵심 표현**:
- `fall back to` — (안 되면) ~로 돌아가다. 동사는 두 단어, 명사는 `fallback` 한 단어.
- `in between` — 그 사이에. 확인과 읽기 사이의 짧은 틈을 가리킵니다.
- `treated as a real answer` — 진짜 답으로 치다. `treat A as B` 의 수동형.

**격식 짝**:
- refined: *The change has not yet been verified against the production data source.* (작성)
- plain: *I haven't tried it on the real data yet.* (작성)

<sub>출처: 모범 단락(작성)</sub>
