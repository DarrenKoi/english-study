# 2026-12-13 — 정독

오늘 대화는 거의 한국어입니다. 영어 단락 하나는 대화에 실려 온 Google Drive 커넥터 지침에서 골랐고, 함수 이름을 늘어놓은 문장 몇 개는 건너뛰었습니다(건너뛴 자리는 `[...]`). 다른 하나는 오늘 물어본 재현율과 정밀도를 영어로 설명해 보는 모범 단락입니다.

## 단락 1

Drive can read the user's files, but it may refuse any change to a file that wasn't made through this connector, even one the user owns. That includes renaming, changing its description or other details, moving, trashing and sharing. [...] If the results you have don't show that capability, call get_file_metadata for that file first. Skip each file where the value is false, because Drive will refuse the change, and do the rest. [...] If Drive refuses a file anyway, don't retry it, request access, or make a copy; carry on with the other files. At the end, tell the person which files you skipped or Drive refused, with a link to each, that this connector can usually only change files it made, whatever access they have, and that they can make those changes in Drive if their own access allows it.

**문법·구조**: 문단이 "사실 → 범위 → 절차 → 예외 → 보고" 순서로 흐릅니다. 첫 문장은 `can`(되는 것)과 `may`(안 될 수도 있는 것)를 `but` 으로 맞세우고, 끝에 `even one the user owns` 를 붙여 가장 의외인 경우까지 덮습니다. 여기서 `one` 은 `a file` 을 받는 대명사이고 뒤에 `that` 이 빠진 관계절이 붙었습니다. 둘째 문장의 `That` 은 앞 문장의 `any change` 를 가리키며, 동명사 다섯 개를 쉼표로 늘어놓아 "변경"이 무엇인지 낱낱이 셉니다. 셋째 문장부터는 명령문입니다. `If ..., call ...`, `Skip ..., and do the rest`, `If ..., don't ...; carry on ...` 처럼 조건과 행동을 짝지어 놓아서 읽는 쪽이 판단할 틈이 없습니다. `because Drive will refuse the change` 는 명령 사이에 이유를 끼워 넣은 절인데, 이유가 있으면 지시를 덜 기계적으로 따르게 됩니다. 마지막 문장은 `tell the person` 뒤에 목적어가 셋 달립니다. `which files ...`(의문사절), `that this connector ...`(that 절), `and that they can ...`(that 절). 둘째 `that` 을 다시 써 준 덕에 긴 문장에서도 어디까지가 "말해 줄 내용"인지 놓치지 않습니다.

**핵심 표현**:
- `even one the user owns` — "본인 소유 파일조차". `even` 으로 예외가 없다는 걸 한 번에 말합니다.
- `Skip ... and do the rest` — 막힌 건 넘기고 나머지를 하라는 지시. 하나 때문에 전체를 멈추지 않는다는 방침이 담겼습니다.
- `whatever access they have` — 권한이 어떻든. 쉼표로 끼워 넣는 양보절입니다.

**격식 짝**:
- refined: Should a file be refused nonetheless, do not retry; proceed with the remaining files. (작성)
- plain: If it still says no, don't keep trying. Just move on to the next one. (작성)
- refined: This restriction applies irrespective of the user's access level. (작성)
- plain: It doesn't matter what access you have. It still won't work. (작성)

<sub>출처: transcript:pm-notes [system] Google Drive 커넥터 지침 (일부 문장 생략)</sub>

---

## 단락 2

Recall and precision share the same numerator, the number of real defects the model found, but they divide it by different things. Recall divides by the number of defects that actually exist, so it tells you how many of them you caught. Precision divides by the number of alarms the model raised, so it tells you how many of those alarms were real. Before training, the model found 75 of the 116 defects, which is a recall of about 65 percent. It also raised 715 alarms to get there, which puts precision at barely 10 percent. Either number is easy to push up on its own: call everything a defect and recall hits 100 percent, while precision collapses. That is why the two are reported together, and why F1 only rises when both do.

**문법·구조**: 첫 문장이 공통점(`share the same numerator`)과 차이(`but they divide it by different things`)를 한 줄에 세우고, 둘째와 셋째 문장이 똑같은 틀 `X divides by ..., so it tells you ...` 로 나란히 갑니다. 비교하는 글은 문장 틀을 맞춰 줘야 다른 부분만 눈에 들어옵니다. 정의는 현재형(`divides`, `tells`), 실험 결과는 과거형(`found`, `raised`)으로 갈라 썼습니다. 넷째와 다섯째 문장의 `, which is ...` 와 `, which puts ...` 는 앞 절 전체를 받는 계속적 관계절로, 수치를 말한 뒤 그 뜻을 바로 풀어 줍니다. 여섯째 문장은 콜론 뒤에 `명령문 + and + 결과` 구조를 썼습니다(`call everything a defect and recall hits 100 percent`). "~하면 ~된다"를 `if` 없이 말하는 구어식 조건문입니다. 마지막 문장 `why F1 only rises when both do` 의 `do` 는 `rise` 를 대신하는 대동사입니다.

**핵심 표현**:
- `share the same numerator` — 분자가 같다. 분모는 `denominator`.
- `to get there` — 거기까지 가느라. 결과를 얻는 데 든 대가를 말할 때 붙입니다.
- `on its own` — 그것 하나만 따로. `Either number is easy to push up on its own.`

**격식 짝**:
- refined: Precision and recall trade off against each other; improving one typically degrades the other. (작성)
- plain: You can't easily get both. Push one up and the other usually drops. (작성)

<sub>출처: 모범 단락(작성). 수치는 transcript:pm-notes 의 OASIS 학습 전 결과</sub>
