# 2026-12-28 — 정독

단락 1은 논문 한 편을 읽고 질문에 답한 보고문이고 단락 2는 오늘 표현을 엮어 직접 쓴 과제 설명입니다.

## 단락 1

The table exists. Its caption is "Training cost of LLaMA2 models in A100 GPU hours. Pretraining cost from (Touvron et al., 2023)." Note that the page says "A100 GPU hours", not "GPU hours" as in your question. […] The pretraining column is cited to Touvron et al. (Llama 2), not measured by ChipNeMo. […] Section 3.4 says: "All models have undergone training using 128 A100 GPUs." This sentence covers all models, not DAPT specifically. […] A model-generated summary of the page also claimed A.6 says "roughly 1.1 epoch of the data." I did not see that sentence verbatim, so treat it as unverified.

**문법·구조**: 표가 있다, 제목은 이렇다, 당신의 표현과 다르다, 숫자의 임자는 따로 있다, 근거 문장의 범위는 여기까지다, 이것은 확인하지 못했다. 자료를 읽고 답할 때 빠뜨리기 쉬운 단서가 이 순서로 다 들어 있습니다.
시제는 둘로 갈립니다. 문서에 적힌 것은 지금 펴 봐도 그대로라 현재형(`says`, `covers`, `is cited to`)이고 조사하면서 겪은 일은 과거형(`claimed`, `did not see`)입니다. `claimed A.6 says` 는 과거 동사 뒤에 현재형이 왔는데 부록 A.6 이 지금도 그 자리에 있어서입니다.
`A, not B` 가 세 번 나옵니다. `says … , not …` 은 용어, `is cited to … , not measured by …` 는 출처, `covers … , not … specifically` 는 범위를 바로잡습니다. `but` 이나 `instead of` 없이 쉼표와 `not` 만으로 대비가 섭니다.
마지막 문장은 `so` 앞이 서술문이고 뒤가 명령문입니다. "나는 못 봤다"에서 "그러니 이렇게 다뤄 달라"로 바로 넘어갑니다.
따옴표도 볼거리입니다. `"A100 GPU hours",` 는 쉼표가 밖에 있고(영국식) `of the data."` 는 마침표가 안에 있습니다(미국식). 원문이 둘을 섞어 썼는데 내 글에서는 한쪽으로 맞추세요.

**핵심 표현**:
- `Note that …` — ~라는 점을 봐 달라. 상대의 말을 고칠 때 앞에 두면 지적보다 안내로 들립니다.
- `This sentence covers all models` — 이 문장은 모든 모델에 걸린다. 인용한 근거가 어디까지 말해 주는지 밝힐 때 씁니다.
- `claimed` — (확인되지 않았지만) ~라고 주장했다. `said` 로 바꾸면 의심하는 기색이 사라집니다.

**격식 짝**:
- refined: This sentence covers all models, not DAPT specifically. (원문)
- plain: That line is about all the models, not just DAPT. (작성)
- refined: I did not see that sentence verbatim, so treat it as unverified. (원문)
- plain: I couldn't find that exact line, so don't count on it. (작성)

<sub>출처: transcript:pm-notes c02caff6 ChipNeMo 논문 조사 보고(1, 2, 4항에서 발췌)</sub>

---

## 단락 2

Cleaning up old recipe parameters sounds simple, but it usually takes our engineers one to two weeks. **It is worth noting that** the deletion itself **accounts for** only a small part of that time. Most of it goes into checking, because a parameter can be removed only when no other parameter depends on it. We are not building a tool **from scratch**. The app already copies recipe files and verifies each copy, and the new feature builds on that. An engineer pastes in the list, the app checks every line, and only the unclear ones come back as questions. If a file cannot be read, the app **treats it as unverified** and deletes nothing from it. Each recipe is backed up before anything changes, so a mistake can be undone.

**문법·구조**: 문제, 원인, 이미 있는 것, 쓰는 순서, 막혔을 때, 안전장치 순서입니다. 새 과제를 처음 듣는 사람에게 설명할 때 이 뼈대를 그대로 쓰면 됩니다.
첫 문장의 주어는 동명사구 `Cleaning up old recipe parameters` 입니다. 끝이 복수 명사여도 "정리하는 일" 하나라서 동사는 단수 `sounds`. 이어지는 `it takes + 사람 + 시간` 은 누가 얼마나 매달리는지를 한 번에 말합니다.
셋째 문장의 `Most of it` 은 앞 문장의 `that time` 을 받습니다. `go into` 는 시간이나 돈이 "~에 들어가다"이고 뒤에 동명사가 옵니다. `only when` 은 "~일 때만"이라 `can be removed` 바로 뒤에 붙어야 조건이 또렷합니다.
능동과 수동이 나뉘는 자리도 보세요. 누가 하는지가 중요한 문장은 `An engineer pastes`, `the app checks` 로 능동이고 파일의 상태가 중요한 문장은 `cannot be read`, `is backed up`, `can be undone` 으로 수동입니다.
마지막 문장의 `before anything changes` 는 앞으로의 일인데도 현재형입니다. 때를 나타내는 절에는 `will` 을 쓰지 않습니다.

**핵심 표현**:
- `accounts for only a small part of` — ~의 작은 부분만 차지한다. 숫자를 모를 때는 퍼센트 대신 이렇게 씁니다.
- `builds on that` — 그것을 토대로 삼는다. `from scratch` 와 맞세우면 "새로 만드는 게 아니라 얹는다"가 선명해집니다.
- `come back as questions` — 질문으로 되돌아온다. 자동으로 못 정한 것만 사람에게 온다는 말입니다.

**격식 짝**:
- refined: It is worth noting that the deletion itself accounts for only a small part of that time. (작성)
- plain: Deleting them is quick. It's the checking that eats up the time. (작성)
- refined: If a file cannot be read, the app treats it as unverified and deletes nothing from it. (작성)
- plain: If it can't open a file, it just leaves that one alone. (작성)

<sub>출처: 모범 단락(작성) — 상황은 repo:prototypes hht_file_manager 의 삭제 명단 설계에서 빌렸고 시간 배분은 학습용으로 지음</sub>
