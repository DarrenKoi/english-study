# 2026-12-06 — 새 표현

출처는 skewnono-v3-nuxt 대화 한 건입니다. 브랜치 세 개를 병렬로 돌리고 Codex·Claude 리뷰를 거쳐 main 에 합치는 과정이라, 진행 보고·리뷰 왕복·머지 마무리에서 쓰는 업무 영어가 많습니다.

## "fast-forward the branch onto main"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 작업 브랜치를 merge commit 없이 main 끝에 그대로 이어 붙인다고 보고할 때(개발 보고·글/말 모두)
- 한국어: 브랜치를 main 으로 fast-forward 하다
- 설명: 원문은 "Only then do I fast-forward the branch onto `main`, push, and remove the worktree." git 용어를 동사로 그대로 씁니다. `onto` 는 "~위로 올려 얹다"라는 방향을 담아서 rebase 와도 잘 어울립니다(`rebase onto main`).
- 예문: Once the reviewer signs off, I'll fast-forward the branch onto main and delete it.
- 유사어: merge it into main (가장 일반적, 방식 불문), land it on main (구어, "착지시키다")
- 반의어: keep it on its own branch (병합하지 않고 두다)

## "go back and forth with (someone) on (something)"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 상대와 여러 차례 의견을 주고받으며 결론을 좁혀 갈 때(회의·협업 보고)
- 한국어: ~와 ~를 두고 몇 차례 주고받다
- 설명: 원문은 "I go back and forth with Codex on the findings." 한 번에 끝나지 않는 왕복을 그림으로 보여 줍니다. `with` 뒤에 사람, `on` 뒤에 주제가 옵니다. 명사형 `a lot of back-and-forth` 도 자주 씁니다.
- 예문: We went back and forth with the vendor on the column names for a week.
- 유사어: hash it out (끝장 토론, 더 구어), iterate with (기술 문맥, 중립)
- 반의어: settle it in one pass (한 번에 결정하다)

## "out of credits until 20:37"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 사용량 한도에 걸려 특정 시각까지 못 쓴다고 알릴 때(상태 보고·구어)
- 한국어: 20:37 까지 크레딧이 바닥났다
- 설명: 원문은 "Codex is out of credits until 20:37." `out of + 자원`(out of time, out of memory)에 `until + 시각`을 붙여 언제 풀리는지까지 한 문장에 담았습니다.
- 예문: The API key is out of credits until midnight, so the nightly job will run tomorrow.
- 유사어: hit its usage limit (같은 대화의 다른 표현, 더 중립), rate-limited (짧은 시간 제한일 때)
- 반의어: has credits to spare (여유 있다)

## "Main moved since the branch started"
- 레지스터: technical, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 브랜치를 딴 뒤 main 에 새 커밋이 쌓였다고 짧게 알릴 때(동료와 구어·짧은 보고)
- 한국어: 브랜치를 딴 뒤로 main 이 앞으로 나갔다
- 설명: 원문은 "Main moved since the branch started; checking what landed." 브랜치를 사람처럼 "움직인다"고 말합니다. 이어지는 `what landed`(뭐가 들어왔는지)도 같은 결의 구어입니다. 엄밀히는 `has moved` 가 문법적이지만 짧은 상태 보고에서는 과거형이 흔합니다.
- 예문: Main has moved since you branched, so rebase before you open the PR.
- 유사어: main is ahead of the branch (상태 서술, 중립), the branch is behind main (관점을 브랜치로)
- 반의어: the branch is up to date with main

## "two changes that reach outside the feature"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 기능 범위를 넘어 공용 코드까지 건드리는 변경을 짚어 리뷰어 주의를 끌 때(리뷰 요청·글)
- 한국어: 기능 바깥까지 손을 뻗은 변경 두 개
- 설명: 원문은 "I asked it to look closely at two changes that reach outside the feature." `reach outside` 는 영향 범위가 경계를 넘는다는 공간 은유입니다. 리뷰어에게 어디를 더 봐야 하는지 한 구절로 알려 줍니다.
- 예문: Most of the diff is local, but the change to the shared search helper reaches outside the feature.
- 유사어: touch shared code (직설), have a wider blast radius (영향 범위 강조, 구어)
- 반의어: stay inside the feature (기능 안에 머물다)

## "comes back as a bare 500 with no message"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 에러가 설명 없이 상태 코드만 돌아온다고 버그를 설명할 때(리뷰·이슈)
- 한국어: 메시지 없이 500 만 덩그러니 돌아온다
- 설명: 원문은 "A refused partial answer comes back as a bare 500 with no message." `bare` 는 "아무것도 덧붙지 않은 맨"이라는 뜻입니다. `come back as` 는 응답이 어떤 형태로 돌아오는지 말할 때 씁니다.
- 예문: If the index is missing, the request comes back as a bare 500 and the user has no idea why.
- 유사어: an opaque error (무슨 일인지 안 보이는 에러, 문어), a silent failure (아예 에러도 없을 때, 의미 다름)
- 반의어: a descriptive error (원인이 적힌 에러)

## "send them back to the author before merging"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 리뷰에서 나온 문제를 작성자에게 되돌려 고치게 할 때(리뷰 프로세스·보고)
- 한국어: 머지 전에 작성자에게 돌려보내다
- 설명: 원문은 "These are quick fixes, so I'm sending them back to the author before merging." 앞 절에서 이유(quick fixes)를 대고 `so` 로 결정을 잇는 보고 순서가 자연스럽습니다.
- 예문: The tests don't cover the empty case, so I'm sending it back to the author.
- 유사어: bounce it back (구어), return it for changes (격식, 리뷰 도구 용어 "request changes")
- 반의어: approve it as is

## "superseded by"
- 레지스터: technical, professional
- 출처: transcript:skewnono-v3-nuxt [user]
- 맥락: 옛 키·문서·API 가 새것으로 대체됐다고 적을 때(문서·변경 기록, 격식)
- 한국어: ~로 대체됨
- 설명: 내가 쓴 원문은 "superceded by in_snapshot in v3_df_verity_recipes." 철자는 **supersede** 가 맞습니다(-sede, 흔한 오타). 수동태 `is superseded by` 로 쓰고, 문서에선 동사 없이 `Superseded by X.` 한 줄로도 씁니다.
- 예문: The unique recipe list is superseded by the in_snapshot flag and will be removed next release.
- 유사어: replaced by (평이), deprecated in favor of (폐기 예정까지 함의, 기술 문서)
- 반의어: still in use

## "That report was written before my correction reached the author"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 받은 결과가 최신 지시 이전 것이라 그대로 믿을 수 없다고 설명할 때(협업 보고)
- 한국어: 그 보고는 내 정정이 작성자에게 닿기 전에 쓰인 것이다
- 설명: 수동태 과거(`was written`)와 `before + 절`로 두 사건의 순서를 정리합니다. 누구의 잘못인지 따지지 않고 시점 차이만 말해서 부드럽습니다.
- 예문: That report was written before my correction reached the author, so I'll wait for the next one.
- 유사어: that's out of date (평이, 짧음), our messages crossed (구어, "엇갈렸다")
- 반의어: that reflects the latest instructions

## "refuses to boot unless ..."
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 전제 조건이 없으면 시작 단계에서 일부러 멈추는 설계를 설명할 때(기술 문서·보고)
- 한국어: ~하지 않으면 아예 기동을 거부한다
- 설명: 원문은 "It now refuses to boot unless `sem_list` is also running on its office adapter." 프로그램을 의지 있는 주어처럼 `refuse` 로 표현하면 "의도된 동작"이라는 게 드러납니다. `unless` 는 "~가 아니면".
- 예문: The service refuses to start unless the database URL is set.
- 유사어: won't start without (구어), fails fast if ... is missing (설계 원칙 용어)
- 반의어: starts anyway with defaults

## "What still needs an answer"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 보고 끝에 아직 확인이 필요한 질문 목록을 묶을 때(보고서 소제목·글)
- 한국어: 아직 답이 필요한 것
- 설명: 원문은 "What still needs an office answer:" 명사절을 소제목으로 쓰는 방식입니다. `Open questions` 보다 구체적이고 누구의 답이 필요한지(`an office answer`)까지 담깁니다.
- 예문: What still needs an answer from the vendor: the exact family names and the unit of dur_min.
- 유사어: open questions (표준 소제목), pending confirmation (격식)
- 반의어: settled items / confirmed

## "I kept both sides"
- 레지스터: technical, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 머지 충돌에서 양쪽 변경을 다 살렸다고 보고할 때(개발 보고)
- 한국어: 양쪽 다 살렸다
- 설명: 원문은 "three datatables README rows conflicted with the recipe_usage rows already on `main`. I kept both sides." 충돌 해결은 보통 `take ours / take theirs / keep both` 중 하나로 말합니다.
- 예문: Both branches added a row to the same table, so I kept both sides.
- 유사어: took main's version (한쪽만, 같은 대화의 반대 사례), combined the changes (평이)
- 반의어: took theirs / took ours

## "Every finding is verified fixed and nothing regressed"
- 레지스터: professional, technical
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 리뷰 재확인이 끝나 머지해도 된다고 알릴 때(리뷰 마무리 보고)
- 한국어: 지적 사항은 모두 고쳐진 게 확인됐고 회귀도 없다
- 설명: `verified fixed` 는 `verified (as) fixed` 를 줄인 형태로, 과거분사 두 개를 붙여 "고쳐졌다고 확인된" 상태를 말합니다. `regress` 는 자동사로 "이전에 되던 게 다시 깨지다".
- 예문: Every finding is verified fixed and nothing regressed, so this is ready to merge.
- 유사어: all clear (구어), no regressions found (리포트 문체)
- 반의어: a regression slipped in

## "work test-first"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [subagent report]
- 맥락: 테스트를 먼저 쓰고 실패를 확인한 뒤 구현했다고 밝힐 때(개발 보고)
- 한국어: 테스트부터 쓰는 방식으로 일하다
- 설명: 원문은 "I worked test-first: each slice's new tests failed before the code made them pass." `test-first` 는 부사처럼 동사 뒤에 붙습니다. 뒤 절에서 `failed before the code made them pass` 로 red→green 을 구체적으로 증명합니다.
- 예문: I worked test-first, so every new branch in the parser has a test that failed before the fix.
- 유사어: TDD (용어), write the test first (풀어 쓴 말)
- 반의어: add tests after the fact

## "take each one through review as soon as it finishes"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 여러 작업을 끝나는 대로 하나씩 정해진 절차에 태우겠다고 말할 때(진행 계획)
- 한국어: 끝나는 대로 하나씩 리뷰에 올리다
- 설명: 원문은 "I'll take each one through review as soon as it finishes." `take A through B` 는 A 를 B 라는 과정 끝까지 데리고 간다는 뜻입니다. `as soon as` 절은 미래 일이라도 현재형(finishes)을 씁니다.
- 예문: I'll take each branch through review as soon as its tests pass.
- 유사어: run each one through (구어), put each through review (평이)
- 반의어: batch them up (모아서 한꺼번에)

## "on its first fix round"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [assistant]
- 맥락: 리뷰→수정 사이클이 몇 바퀴째인지 알릴 때(진행 보고)
- 한국어: 첫 번째 수정 회차 중
- 설명: 원문은 "Each of the three is now on its first fix round after Codex review." `round` 는 반복되는 한 바퀴. `on + 회차`(on the second draft, on round two)로 지금 위치를 말합니다.
- 예문: The PR is on its second fix round, and the reviewer has only two nits left.
- 유사어: iteration (기술 문맥), pass (훑기 한 번, a second pass)
- 반의어: final round
