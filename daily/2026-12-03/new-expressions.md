# 2026-12-03 — 새 표현

오늘 배치는 skewnono 문서 두 건과 대화 기록 두 건입니다. 문서(적재기 점검표)는 본문이 한국어라 영어를 뽑을 데가 없었어요. 영어는 전부 pm-notes 대화에서 나왔습니다. 100x 스킬을 찾아 설치하고 pstack 을 지운 과정을 어시스턴트가 영어로 보고한 글과, 설치된 100x 스킬 설명문입니다. 도구를 설치·삭제한 뒤 "무엇을 했고 무엇이 남았는지" 보고할 때 쓸 말이 많습니다.

## "covers some of the same ground as"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes (스킬 검색 결과 보고 — "100x covers some of the same ground as `implement`, so it would be best to decide when you'll use each one.")
- 맥락: 두 도구·문서·발표의 역할이 일부 겹친다고 알릴 때(회의·리뷰, 글과 말 모두)
- 한국어: ~와 다루는 범위가 일부 겹친다
- 설명: `cover ground` 는 "어떤 범위를 다루다"입니다. 땅을 밟고 지나간다는 그림에서 나왔어요. `the same ground` 앞에 `some of` 를 넣어 "전부는 아니고 일부"로 수위를 낮췄습니다. `overlap` 보다 덜 딱딱하고, 겹친다는 사실을 탓하는 느낌 없이 전합니다.
- 예문: The new onboarding guide covers some of the same ground as the wiki page, so we should decide which one to keep.
- 유사어: overlaps with (가장 중립적, 문서체), does a lot of what X already does (구어), is partly redundant with (겹쳐서 낭비라는 평가가 들어감)
- 반의어: picks up where X leaves off, fills a different gap

## "I'm reading them in chunks"
- 레지스터: technical, conversational
- 출처: transcript:pm-notes (진행 보고 — "context-mode is cutting off long outputs, so I'm reading them in chunks.")
- 맥락: 큰 파일이나 데이터를 한 번에 못 다뤄서 나눠 처리하고 있다고 말할 때(개발 대화)
- 한국어: 조각조각 나눠서 읽고 있다
- 설명: `in chunks` 는 "덩어리 단위로"입니다. `chunk` 는 크기가 제멋대로인 덩어리라서, 일정한 묶음을 말하는 `batch` 와 느낌이 조금 달라요. 앞 절의 `cut off` 는 "도중에 잘라 버리다"이고, 원인(`is cutting off`)과 대응(`I'm reading`)을 둘 다 현재진행형으로 맞춰 지금 벌어지는 일임을 보여 줍니다.
- 예문: The export is too big to load at once, so I'm reading it in chunks of 10,000 rows.
- 유사어: piece by piece (하나씩 차례로, 일상어), in batches (크기가 정해진 묶음), a bit at a time (구어)
- 반의어: in one go, all at once

## "which clashes with the always-on ponytail mode"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes (설치 보고 — "Its approach is deliberately to over-build, which clashes with the always-on ponytail mode.")
- 맥락: 두 규칙·방침·취향이 서로 부딪친다고 지적할 때(설계 논의·보고)
- 한국어: ~와 충돌한다, 서로 안 맞는다
- 설명: `clash with` 는 방향이 정반대라 부딪친다는 말입니다. 일정이 겹칠 때도, 옷 색이 안 어울릴 때도 써요. 여기서 `which` 는 앞 절 전체("일부러 과하게 만드는 방식")를 받는 관계대명사라 쉼표가 꼭 붙습니다. `always-on` 은 "항상 켜져 있는"을 뜻하는 복합 형용사예요.
- 예문: The vendor wants weekly releases, which clashes with our rule of freezing changes before month-end.
- 유사어: conflicts with (격식, 규정·일정 문서), is at odds with (문어체, 입장 차이), goes against (구어, 규칙을 어긴다는 쪽)
- 반의어: fits in with, goes hand in hand with

## "the agent will improvise a reviewer"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (설치 보고의 경고 — "Until you run `/100x-setup` and say which models you have, the agent will improvise a reviewer or mark the project unreviewed.")
- 맥락: 준비된 것이 없어 그 자리에서 대충 만들어 쓴다고 말할 때(업무 대화·보고)
- 한국어: 즉석에서 (리뷰어를) 꾸며 쓴다
- 설명: `improvise` 는 원래 즉흥 연주를 한다는 말인데, 업무에서는 "정해진 게 없어서 있는 걸로 때운다"로 씁니다. 목적어를 바로 받아요(`improvise a solution`). 문장 앞의 `Until you ...` 이 "그때까지는 이 상태가 이어진다"는 기한을 겁니다.
- 예문: The projector died five minutes before the meeting, so we had to improvise a screen with a laptop and a white wall.
- 유사어: make do with (모자란 대로 버티다), wing it (준비 없이 해 보다, 캐주얼), come up with something on the spot (구어)
- 반의어: follow the plan, go by the book

## "was already gone from disk"
- 레지스터: technical
- 출처: transcript:pm-notes (삭제 보고 — "The lock file also listed a pstack `tdd` skill that was already gone from disk; I removed that entry too.")
- 맥락: 기록에는 남아 있는데 실제 파일은 없는 상태를 설명할 때(개발 보고)
- 한국어: 디스크에서는 이미 사라진 상태였다
- 설명: `be gone` 은 "없어진 상태"를 말하는 형용사 쓰임입니다. `was deleted` 는 누가 지웠다는 행위를 말하고, `was gone` 은 가 보니 없더라는 결과만 전해요. `from disk` 는 관사 없이 씁니다(`on disk`, `to disk` 도 같아요).
- 예문: The config still pointed to the old log folder, but the folder was already gone from disk.
- 유사어: no longer existed on disk (문서체), had already been removed (누가 지웠다는 쪽), was missing (있어야 하는데 없다는 쪽)
- 반의어: was still on disk, was still around

## "wasn't touched"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes (삭제 보고 — "The mattpocock `tdd` you actually use is a separate plugin and wasn't touched.")
- 맥락: 작업 범위 밖의 것은 건드리지 않았다고 안심시킬 때(작업 보고)
- 한국어: 손대지 않았다, 그대로 있다
- 설명: 지운 것을 보고한 다음에는 "안 지운 것"도 말해 줘야 읽는 사람이 안심합니다. 수동태라서 누가 안 건드렸는지보다 그 대상이 무사하다는 데 초점이 가요. `you actually use` 의 `actually` 는 "이름만 같은 것 말고 진짜 쓰는 쪽"을 가려 줍니다.
- 예문: I only cleaned up the staging tables, so the production data wasn't touched.
- 유사어: was left alone (일부러 놔뒀다는 느낌), remains intact (격식, 손상 없이 온전하다), is unaffected (영향이 없다, 공지문)
- 반의어: was overwritten, got wiped

## "making 100x take its place"
- 레지스터: professional
- 출처: transcript:pm-notes (진행 보고 — "Now updating the CLAUDE.md sections: removing poteto-mode and making 100x take its place.")
- 맥락: 무엇을 빼고 그 자리에 다른 것을 넣는다고 설명할 때(변경 보고·공지)
- 한국어: 100x가 그 자리를 대신하게 한다
- 설명: `take one's place` 는 "자리를 이어받다"입니다. `make + 목적어 + 동사 원형`(사역)으로 "그렇게 되게 한다"를 만들었어요. `replace A with B` 는 바꾸는 사람이 주어이고, `B takes A's place` 는 새로 들어오는 쪽이 주어라서 시선이 다릅니다.
- 예문: When Mina moved to the platform team, Jun took her place as the release manager.
- 유사어: replace A with B (가장 직접적), swap A out for B (구어, 부품 갈아 끼우듯), B supersedes A (격식, 규정·버전)
- 반의어: keep A in place, leave A as is

## "checking for anything pstack left behind"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes (진행 보고 — "setup-pstack says it writes an always-applied rule file somewhere, so I'm checking for anything pstack left behind.")
- 맥락: 삭제·이사·이전 뒤에 남은 찌꺼기가 없는지 살핀다고 할 때(작업 보고·일상)
- 한국어: 남기고 간 것이 없는지 확인하고 있다
- 설명: `leave behind` 는 "두고 떠나다"입니다. `anything pstack left behind` 는 관계대명사가 빠진 꼴이에요(`anything that pstack left behind`). `check for X` 는 "X가 있는지 살피다"이고, `check X` 는 "X를 검사하다"라서 전치사 하나로 뜻이 갈립니다.
- 예문: Before we close the old server, let's check for anything the migration left behind.
- 유사어: leftovers (구어 명사, 남은 것), remnants (문어체), stray files (제자리 아닌 곳에 굴러다니는 파일)
- 반의어: a clean uninstall, cleaned up after itself

## "three ship tests in a row bring nothing better"
- 레지스터: conversational
- 출처: transcript:pm-notes (100x-grind 스킬 설명 — "It stops early only when three ship tests in a row bring nothing better, at 15 rounds, or when the clock has no room.")
- 맥락: 같은 일이 끊기지 않고 연달아 일어났다고 셀 때(일상·업무 모두)
- 한국어: 세 번 연속으로 더 나은 결과가 안 나오다
- 설명: `in a row` 는 "줄지어, 연달아"이고 숫자 + 복수 명사 뒤에 붙습니다(`three days in a row`). `bring nothing better` 는 무생물 주어(테스트)가 결과를 "가져온다"고 한 표현이에요. `only when` 뒤에 조건 셋이 나란히 놓였는데, 모양이 절·전치사구·절로 제각각이어도 읽는 데 걸리지 않습니다.
- 예문: The nightly build has failed three times in a row, so someone should look at it before the next run.
- 유사어: consecutive (격식 형용사, `three consecutive tests`), back to back (쉬는 틈 없이 붙어서), running (영국식, `three days running`)
- 반의어: every other time, on and off

## "when the clock has no room"
- 레지스터: conversational
- 출처: transcript:pm-notes (100x-grind 스킬 설명 — 위와 같은 문장)
- 맥락: 한 번 더 할 시간이 남지 않았다고 말할 때(일정 논의, 구어)
- 한국어: 남은 시간에 여유가 없을 때
- 설명: `room` 은 방이 아니라 "여유 공간"이고 이때는 불가산이라 `a` 가 없습니다. `the clock` 은 정해진 제한 시간을 가리켜요(`run out the clock`, `beat the clock`). 시계에 자리가 없다는 말로 "한 판 더 넣을 틈이 없다"를 그렸습니다.
- 예문: I'd like to add one more test case, but there's no room on the clock before the demo.
- 유사어: we're out of time (가장 흔함), there's no time left for another round (풀어 쓴 말), the schedule has no slack (계획 문서, `slack` 은 여유분)
- 반의어: there's time to spare, we have plenty of runway

## "why the judge held any back"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (100x-report 스킬 설명 — "Ranks the finished runs, says what each is and why the judge held any back, lists the runs still being built, and opens the gallery page.")
- 맥락: 심사·검토에서 통과시키지 않고 보류한 이유를 말할 때(리뷰·릴리스 논의)
- 한국어: 심사자가 왜 보류시켰는지
- 설명: `hold back` 은 "앞으로 못 나가게 붙잡아 두다"입니다. 릴리스를 미룰 때도, 학생을 유급시킬 때도 써요. `any` 가 목적어라 `held any back` 처럼 가운데 끼었습니다(대명사는 구동사 사이에 들어갑니다). `any` 를 쓴 건 "보류된 게 하나라도 있다면"이라는 뜻이에요.
- 예문: QA held the release back because two payment tests were still failing.
- 유사어: block (더 강함, 못 가게 막다), put on hold (일단 멈춰 두다, 공식 표현), keep from shipping (구어, 출시 맥락)
- 반의어: wave through, give the green light

## "as a stranger would"
- 레지스터: professional
- 출처: transcript:pm-notes (100x-solo 스킬 설명 — "It judges its own work in writing at every step, as a stranger would, and says in the report and the final message that nobody else looked.")
- 맥락: 자기 결과물을 처음 보는 사람 눈으로 따져 본다고 할 때(글, 약간 격식)
- 한국어: 모르는 사람이 보듯이
- 설명: `as + 주어 + would` 는 "~라면 그렇게 할 것처럼"입니다. `would` 뒤에 `judge it` 이 생략됐어요. 실제로 낯선 사람이 보는 건 아니니 가정의 `would` 가 들어갑니다. 구어에서는 `like a stranger would` 도 흔하지만 글에서는 `as` 가 정석이에요.
- 예문: Read your own pull request as a stranger would before you ask anyone to review it.
- 유사어: with fresh eyes (처음 보는 눈으로, 구어), from an outsider's point of view (풀어 쓴 말), at arm's length (거리를 두고, 격식)
- 반의어: with the benefit of the doubt, through rose-colored glasses

## "a short note says what is what"
- 레지스터: conversational
- 출처: transcript:pm-notes (100x-wrapup 스킬 설명 — "The main path runs from a clean start, everything unfinished is hidden or removed cleanly, and a short note says what is what.")
- 맥락: 뭐가 뭔지 구분해서 알려 준다고 할 때(구어, 가벼운 글)
- 한국어: 뭐가 뭔지 알려 주는 짧은 메모
- 설명: `what is what`(줄여서 `what's what`)은 "어느 것이 어느 것인지, 전체 사정이 어떤지"입니다. `know what's what` 이면 "사정에 밝다"예요. 문서는 사람처럼 `say` 한다고 하고, 세 절을 쉼표와 `and` 로 이은 `A, B, and C` 구조입니다.
- 예문: I left a README in the folder so the next person can tell what's what.
- 유사어: which is which (둘셋 중 어느 게 어느 건지 가릴 때), the lay of the land (전체 상황, 관용구), a quick rundown (짧은 요약 설명)

## "talk it through"
- 레지스터: conversational
- 출처: transcript:pm-notes (100x-adhd 스킬 설명 — "when the owner wants short back and forth: 'adhd mode', 'go back and forth with me', 'ask me questions', 'talk it through'")
- 맥락: 바로 결론 내지 말고 말로 하나씩 짚어 보자고 할 때(동료 대화·회의)
- 한국어: 이야기하면서 차근차근 정리해 보다
- 설명: `through` 가 "처음부터 끝까지 훑어서"를 더합니다. `talk about it` 은 화제로 올리는 데 그치고, `talk it through` 는 정리가 될 때까지 말해 본다는 뜻이에요. 대명사 `it` 은 가운데 들어갑니다. 같은 설명문의 `go back and forth` 는 짧게 주고받는 대화를 가리켜요.
- 예문: I'm not sure about the schema yet, so can we talk it through before I write any code?
- 유사어: walk me through it (상대가 설명해 주는 쪽), think out loud (혼자 말하며 생각하기), hash it out (의견 차이를 끝까지 따져 정리하기, 캐주얼)
- 반의어: just decide, take it offline

## "Nothing builds until the owner says go."
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (100x-adhd 스킬 설명 — 원문 그대로)
- 맥락: 승인이 떨어지기 전에는 아무것도 시작하지 않는다고 못 박을 때(규칙 설명·업무 대화)
- 한국어: 주인이 "시작"이라고 하기 전에는 아무것도 만들지 않는다
- 설명: `say go` 는 "시작하라고 말하다"로, `go` 를 인용 부호 없이 그대로 목적어처럼 씁니다(`say yes`, `say when` 과 같은 꼴). `Nothing ... until` 은 `not ... until` 을 주어 자리로 올린 강한 부정이에요. `build` 를 자동사로 써서 "빌드가 돈다"는 뜻을 냈습니다.
- 예문: Nothing gets deployed until the team lead says go.
- 유사어: wait for the go-ahead (명사형, 업무 메일), not before you give the green light (비유), hold off until approved (격식, 절차 문서)
- 반의어: go ahead without asking, start right away
