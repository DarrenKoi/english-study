# 2026-12-07 — 코칭

## 영어 다듬기

### 카드 1 — 문서 먼저 읽고 모드 설치
- 내가 쓴 영어: "Read ~/.config/herdr-app/AGENTS.md, then add this mod: https://github.com/DnzzL/herdr-automations/tree/main/app"   (출처: transcript:[user] pm_notes)
- 더 나은 표현: Read ~/.config/herdr-app/AGENTS.md first, then install this mod: <url>
- 왜: 문법 오류는 없습니다. 순서를 지시할 때 `first, then` 을 짝으로 쓰면 "읽기 전에는 손대지 말라"는 의도가 더 분명해집니다. 플러그인·모드를 넣는 일은 `add` 보다 `install` 이 정확한 동사입니다.

### 카드 2 — 샘플 작업 하나 만들어 줘
- 내가 쓴 영어: "can you make a sample task to run?"   (출처: transcript:[user] pm_notes)
- 정정: 문장 첫 글자는 대문자 → `Can you ...`
- 더 나은 표현: Can you set up a sample task I can run to try it out?
- 왜: 작업을 "만들어 두다"는 `make` 보다 `set up` 이 자연스럽습니다. `to run` 은 "돌릴 용도의"라 조금 모호한데, `I can run to try it out` 으로 바꾸면 "내가 직접 돌려서 시험해 볼" 샘플이라는 목적이 드러납니다.

### 카드 3 — 모델별 샘플 더 만들기
- 내가 쓴 영어: "make more samples to run the code with differet agent models like opus and fable"   (출처: transcript:[user] pm_notes)
- 정정: `differet` → `different`(오타). 모델 이름은 고유명사라 `Opus`, `Fable` 처럼 대문자로 씁니다.
- 더 나은 표현: Add a few more samples that run on different models, such as Opus and Fable.
- 왜: `to run the code with ... models` 는 "모델로 코드를 돌린다"로 읽혀 어색합니다. 샘플이 어떤 모델 위에서 도는지가 핵심이라 관계절 `that run on different models` 가 정확합니다. 예시를 들 때 글에서는 `like` 보다 `such as` 가 단정하고, 이미 샘플이 있으니 `more` 앞에 `a few` 를 붙이면 개수 감이 생깁니다.

### 카드 4 — 레포 루트로 바꾸고 worktree 지우기
- 내가 쓴 영어: "switch the samples to repo root and remove the worktrees"   (출처: transcript:[user] pm_notes)
- 정정: 특정한 하나를 가리키므로 관사가 필요합니다 → `the repo root`. 문장 첫 글자도 대문자로.
- 더 나은 표현: Switch the samples to run in the repo root, and remove the existing worktrees.
- 왜: `switch X to the repo root` 만 쓰면 무엇을 옮기는지 흐릿합니다. `to run in` 을 넣으면 "실행 위치"를 바꾼다는 뜻이 분명해집니다. `existing` 은 "이미 생긴 것들"만 지우라는 범위를 정해 줍니다.

### 카드 5 — 고쳐 줘
- 내가 쓴 영어: "fix it please"   (출처: transcript:[user] pm_notes)
- 정정: 문장 첫 글자는 대문자 → `Fix it, please.` (`please` 를 뒤에 둘 때는 쉼표로 띄웁니다)
- 더 나은 표현: Yes, go ahead and reinstall it.
- 왜: 어시스턴트가 "Want me to?" 로 허락을 구한 상황이라 `Yes, go ahead` 로 질문에 직접 답하는 게 대화 흐름에 맞습니다. `go ahead and + 동사` 는 "그렇게 진행해"라는 허락의 정석 표현이고, `fix` 대신 제안받은 행동(`reinstall`)을 그대로 받으면 무엇을 허락했는지 오해가 없습니다.
