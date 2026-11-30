# 2026-12-01 — 코칭

어제 직접 쓴 글은 두 줄입니다. archify 설치를 시킨 영어 한 줄과 설정 추가를 승인한 한국어 한 줄이에요. 둘 다 짧은 지시문이라 카드도 짧게 만들었고, 어시스턴트의 마무리 보고에서 영어로 옮겨 볼 만한 문장 세 개를 덧붙였습니다.

## 한글→영어

### 카드 1 — 제안을 승인하며 바로 시키기   (내가 쓴 한글)
- 내가 쓴 한글: "응 on-demand 줄 추가해줘"   (출처: transcript:[user] pm-notes, archify 설치 직후)
- 자연스러운 영어: Yes, go ahead and add the on-demand line.
- 왜 이렇게: "응 ... 해줘"는 상대 제안에 동의하면서 실행까지 맡기는 말입니다. 영어에서는 `go ahead and + 동사` 가 이 뉘앙스를 그대로 담아요("그렇게 진행해서 ~해"). `Please add ...` 만 쓰면 새로 부탁하는 느낌이 나고, 상대가 먼저 제안했다는 맥락이 사라집니다. "줄"은 설정 파일의 한 행이라 `line` 이 맞고, 앞서 언급된 바로 그 줄이니 `the` 를 붙입니다. 더 짧게는 `Yes, add it.` 이나 `Sure, do it.` 도 충분히 자연스러워요.

### 카드 2 — 무엇을 했는지 위치와 함께 보고하기   (고급 한글 · 번역)
- 한글 원문: "`~/.claude/CLAUDE.md` 맨 끝에 `## archify` 섹션을 만들고 `[archify explainer: on-demand]` 줄을 넣었습니다."   (출처: transcript:[assistant] pm-notes, archify 설정 보고)
- 자연스러운 영어: I added an `## archify` section at the end of `~/.claude/CLAUDE.md` and put the `[archify explainer: on-demand]` line in it.
- 번역 포인트: "맨 끝에"는 `at the very end of` 도 되지만 파일 위치에선 `at the end of` 로 충분합니다. 한국어는 "섹션을 만들고 줄을 넣었다"로 동사 둘을 나란히 두는데, 영어는 둘째 동작에 `in it` 을 붙여 어디에 넣었는지 이어 줘야 문장이 닫혀요. "만들다"를 `make` 로 옮기기보다 문서 맥락에선 `add` 나 `create` 가 낫습니다.

### 카드 3 — 형식을 맞췄다고 덧붙이기   (고급 한글 · 번역)
- 한글 원문: "다른 섹션처럼 **Why:** 설명도 한 줄 붙였습니다."   (출처: transcript:[assistant] pm-notes, archify 설정 보고)
- 자연스러운 영어: Like the other sections, it has a one-line **Why:** note as well.
- 번역 포인트: "한 줄 붙였다"를 `attached one line` 으로 직역하면 어색합니다. `a one-line note` 처럼 하이픈 복합 형용사로 명사 앞에 두는 게 영어다워요. "~처럼"은 `Like the other sections` 로 문두에 두면 기존 형식을 따랐다는 점이 먼저 보입니다. 동작보다 결과에 초점을 두고 싶어서 주어를 `it`(섹션)으로 바꿨고, 행위를 살리려면 `I also added a one-line Why: note, matching the other sections.` 로 씁니다.

### 카드 4 — 적용 범위와 시점 알려 주기   (고급 한글 · 번역)
- 한글 원문: "이제 archify 는 explainer 페이지를 요청할 때만 만듭니다. 새 세션부터 적용됩니다."   (출처: transcript:[assistant] pm-notes, archify 설정 보고)
- 자연스러운 영어: From now on, archify will only make explainer pages when you ask for them. The change takes effect in your next session.
- 번역 포인트: "~할 때만"은 `only when` 이고 `only` 를 동사 앞에 두는 게 구어에서 자연스럽습니다. "적용됩니다"는 `is applied` 보다 `takes effect` 가 정해진 관용구예요. 격식 공지라면 `will take effect from the next session` 으로 씁니다. "새 세션부터"는 `from a new session` 보다 `in your next session` 이 언제인지 더 분명하게 들립니다.

## 영어 다듬기

### 카드 5 — 설치 지시를 출처까지 분명하게   (내가 쓴 영어)
- 내가 쓴 영어: "install archify from tt-a1i"   (출처: transcript:[user] pm-notes, `/find-skills` 인자)
- 더 나은 표현: Install the archify skill from the tt-a1i repo.
- 왜: 명령 인자라 문법 오류는 없습니다. 다만 `from tt-a1i` 만으로는 tt-a1i 가 사람인지 저장소인지 알 수 없어요. `the ... repo` 나 `tt-a1i's repo` 로 종류를 밝히면 듣는 쪽이 짐작하지 않아도 됩니다. `archify` 뒤에 `skill` 을 붙여 무엇을 설치하는지도 분명히 했습니다. 확인 단계까지 맡기고 싶다면 `Find archify from tt-a1i, check that it's legit, then install it.` 처럼 순서를 동사 셋으로 이어 쓰면 됩니다.
