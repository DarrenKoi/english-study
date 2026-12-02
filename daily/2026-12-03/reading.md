# 2026-12-03 — 정독

오늘은 세 단락 모두 pm-notes 대화에서 인용했습니다. 단락 1·2는 100x 스킬을 설치한 뒤 어시스턴트가 쓴 영어 보고이고, 단락 3은 설치된 `100x-grind` 스킬의 설명문이에요. 단락 2는 원문에서 글머리표 두 개로 나뉜 문장을 순서 그대로 이어 붙였습니다.

## 단락 1
I read the skills and installed them. All 13 skills plus unslop-text, a writing-cleanup skill bundled with 100x, are now linked into `~/.claude/skills`. The `100x` command line tool is on your PATH. The installer's self-check passed 22 of 24 items, and the 2 warnings are below. The skills will show up as `/100x` and so on in a new session.

**문법·구조**: 작업 보고의 시제 쓰임이 한 단락에 다 들어 있습니다. 첫 문장은 과거형(`read`, `installed`)으로 한 일을 말하고, 둘째·셋째 문장은 현재형(`are now linked`, `is on your PATH`)으로 그 결과 지금 어떤 상태인지를 말해요. 넷째 문장은 다시 과거(`passed`)로 검사 결과를 전하다가 `the 2 warnings are below` 에서 현재로 돌아와 글 안의 위치를 가리킵니다. 마지막 문장만 `will show up` 으로 미래입니다. 한 일 → 지금 상태 → 앞으로 보일 것 순서라서 읽는 사람이 따로 묻지 않아도 돼요. 둘째 문장의 `a writing-cleanup skill bundled with 100x` 는 쉼표 사이에 낀 동격 구문으로, 낯선 이름 `unslop-text` 가 무엇인지 그 자리에서 풀어 줍니다. `bundled` 는 `which is` 가 생략된 과거분사예요. 주어가 `All 13 skills plus unslop-text` 인데 동사가 `are` 인 것도 볼 만합니다. `plus` 뒤는 수 일치에 넣지 않는 게 원칙이지만 여기선 앞부분이 이미 복수라 어느 쪽이든 `are` 입니다.

**핵심 표현**:
- `passed 22 of 24 items` — 검사 결과를 "몇 개 중 몇 개"로 말하는 꼴. `22 out of 24` 도 같습니다.
- `show up as /100x` — "~라는 이름·모양으로 나타나다". 목록이나 화면에 뜨는 것을 말할 때 `appear` 보다 편하게 씁니다.
- `and so on` — 나머지는 같은 식이라 생략한다는 표시. 글에서는 `etc.` 보다 부드럽게 읽혀요.

**격식 짝**:
- refined: Installation is complete; all thirteen skills are now available under `~/.claude/skills`. (작성)
- plain: It's all installed. You'll find the 13 skills in `~/.claude/skills`. (작성)
- refined: Two of the 24 self-check items produced warnings, which are detailed below. (작성)
- plain: The self-check passed 22 of 24, and I've listed the 2 warnings below. (작성)

<sub>출처: transcript:pm-notes ([assistant] 100x 설치 보고, 원문 그대로)</sub>

---

## 단락 2
It's built for making new prototypes, not for the document work in pm_notes. It doesn't replace `implement`, so it doesn't conflict with your mattpocock rule. Its approach is deliberately to over-build, which clashes with the always-on ponytail mode. Running 100x may need ponytail switched off the way you do for poteto-mode. Do you want me to add that rule to your global CLAUDE.md?

**문법·구조**: 새 도구가 기존 환경과 맞는지를 "안 겹치는 곳 → 부딪치는 곳 → 해법 → 질문" 순서로 풉니다. 첫 문장은 `for A, not for B` 로 용도를 가르고, 둘째 문장은 `so` 로 그 결론(충돌 없음)을 붙였어요. 셋째 문장에서 방향이 바뀌는데 `but` 같은 접속사 없이 내용만으로 넘어갑니다. 여기서 `which` 는 앞 절 전체를 받는 계속적 용법이라 쉼표가 붙고, "그런데 그 점이 ~와 부딪친다"로 읽어요. 넷째 문장은 `may need` 로 단정을 피했습니다. 확인하지 않은 일을 말할 때의 조심스러운 조동사예요. `need ponytail switched off` 는 `need + 목적어 + 과거분사`("~가 꺼져 있어야 한다") 구조이고, `the way you do for poteto-mode` 는 `in the way that you do` 가 줄어든 꼴로 "이미 하고 계신 방식대로"라며 익숙한 선례에 기댑니다. 마지막은 `Do you want me to ...?` 로, 제안을 상대의 선택으로 넘기는 가장 무난한 질문입니다.

**핵심 표현**:
- `It's built for A, not for B` — 도구의 쓰임새를 선 그어 말할 때. `be built for` 는 "~용으로 만들어졌다".
- `deliberately` — "일부러, 의도적으로". 결함이 아니라 설계라는 점을 한 단어로 밝힙니다.
- `the way you do for X` — "X에 하시는 것처럼". 새 규칙을 기존 습관에 빗대어 설명하는 꼬리.

**격식 짝**:
- refined: Its design philosophy conflicts with the ponytail mode, which is always in effect. (작성)
- plain: It likes to over-build, and that doesn't sit well with ponytail, which is always on. (작성)
- refined: Would you like me to add that rule to your global CLAUDE.md? (작성)
- plain: Want me to add that to your CLAUDE.md? (작성)

<sub>출처: transcript:pm-notes ([assistant] 100x 설치 보고 "How it fits with your setup" — 글머리표 두 개를 이어 붙임)</sub>

---

## 단락 3
Use for /100x-grind, or when the owner wants work judged and fixed until a judge says yes: 'grind it', 'keep going until it is ready to ship', 'do not stop until the judge is happy'. Keeps judge rounds going past the usual count until a fresh judge says ready to ship with no blocker or major finding. A brief builds first. It stops early only when three ship tests in a row bring nothing better, at 15 rounds, or when the clock has no room. Only for a 100x project with judge rounds, never for carrying on an ordinary code task until its tests pass.

**문법·구조**: 다섯 문장에 `until` 이 다섯 번 나옵니다. "끝날 조건이 올 때까지 계속한다"가 이 스킬의 전부라서, 문장마다 종료 조건을 `until + 현재형` 으로 달았어요. 시간·조건 부사절에서는 미래 일도 현재형으로 씁니다(`until a judge says yes`, `until its tests pass`). 주어를 생략한 문장도 눈에 띕니다. `Use for ...`, `Keeps ...`, `Only for ...` 는 주어 `It` 이나 `This is` 가 빠진 설명서 문체예요. 그 사이에 `A brief builds first.` 같은 네 단어짜리 완전한 문장을 끼워 리듬을 끊어 줍니다. `wants work judged and fixed` 는 `want + 목적어 + 과거분사`로 "일이 심사받고 고쳐지기를 원한다"이고, `Keeps judge rounds going` 은 `keep + 목적어 + -ing` 로 "계속 돌아가게 한다"입니다. 넷째 문장은 `only when` 뒤에 멈추는 경우 셋을 `A, B, or C` 로 늘어놓았고, 마지막 문장은 `Only for A, never for B` 로 쓸 곳과 쓰지 말 곳을 맞세워 닫습니다.

**핵심 표현**:
- `ready to ship` — 내보내도 될 만큼 완성됐다. `ship` 은 소프트웨어를 출시한다는 뜻으로 굳었어요.
- `a fresh judge` — 앞 과정을 보지 않은 새 심사자. `fresh` 가 "선입견 없는"을 뜻합니다.
- `carrying on an ordinary code task` — `carry on` 은 "하던 일을 이어 가다". 영국식 느낌이 조금 있고, 미국식으로는 `keep going with` 가 흔합니다.

**격식 짝**:
- refined: The process terminates early only if three consecutive tests yield no improvement. (작성)
- plain: It only stops early if three tests in a row don't get any better. (작성)

<sub>출처: transcript:pm-notes (100x-grind 스킬 설명문, 원문 그대로)</sub>
