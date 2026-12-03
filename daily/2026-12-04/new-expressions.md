# 2026-12-04 — 새 표현

출처는 모두 pm_notes 대화(transcript) 속에서 읽은 herdr-automations 저장소 문서(ADR 0014, CONTEXT.md)와 내가 쓴 영어 메시지입니다.

## "call (a run) off"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (herdr-automations CONTEXT.md 인용)
- 맥락: 이미 시작했거나 잡혀 있던 일을 사람이 판단해서 취소할 때(회의·구어, 문서에서도 무난)
- 한국어: (진행 중인 것을) 취소하다, 중단시키다
- 설명: 원문은 "Closing a run's workspace is how you call one off." `call off` 는 cancel 보다 "누군가 결정해서 접었다"는 뉘앙스가 강합니다. 목적어가 대명사면 `call it off` 처럼 가운데에 넣습니다.
- 예문: The vendor demo clashed with the release, so we called it off and moved it to next week.
- 유사어: cancel (중립·문서), scrap (계획을 통째로 버림, 구어), pull the plug on (자금·지원을 끊어 중단, 구어)
- 반의어: go ahead with (그대로 진행하다)

## "comes due"
- 레지스터: technical, professional
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 일정·기한·지불이 정해진 시점에 도래할 때(문서·격식)
- 한국어: (기한·차례가) 돌아오다, 만기가 되다
- 설명: "Occurrence — one moment a cron expression comes due." 원래 청구서·대출 상환에 쓰는 말을 cron 시각에 빌려 썼습니다. 스케줄이 "울린다"를 담담하게 말하는 방법입니다.
- 예문: The license renewal comes due in March, so finance needs the quote by February.
- 유사어: fall due (더 격식, 금융 문서), is up (구어: "Your turn is up"), kicks in (시작·발동에 초점)

## "distinct from"
- 레지스터: professional, technical
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 비슷해 보이는 두 상태·개념을 명확히 갈라 적을 때(설계 문서·격식)
- 한국어: ~와 구별되는, ~와는 별개인
- 설명: "the run is recorded `skipped` with the reason …, distinct from `previous run still in flight`." different from 보다 "섞이지 않도록 따로 분류된다"는 뜻이 분명합니다.
- 예문: A timeout is logged as a failure, distinct from a run the user cancelled on purpose.
- 유사어: separate from (평이), as opposed to (대조를 앞세움), not to be confused with (오해 방지에 초점)
- 반의어: the same as, indistinguishable from

## "the Herdr meaning wins"
- 레지스터: professional, technical
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 용어·설정이 겹칠 때 어느 쪽이 우선하는지 짧게 선언할 때(문서·회의)
- 한국어: (겹치면) Herdr 쪽 뜻이 우선한다
- 설명: "Where a term is also a Herdr term, the Herdr meaning wins." `X wins` 는 충돌 시 우선순위를 말하는 개발자 구어체 표현입니다. 문서에 넣어도 가볍고 명확합니다.
- 예문: If the environment variable and the config file disagree, the environment variable wins.
- 유사어: takes precedence (격식), overrides (설정·코드 맥락), has the final say (사람·조직에 주로)

## "a plugin, not a peer"
- 레지스터: professional, conversational
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 자기 위치(종속 관계)를 한 줄로 못 박을 때(문서·발표)
- 한국어: 대등한 존재가 아니라 딸린 플러그인이다
- 설명: "this is a plugin, not a peer." `A, not B` 대조 구문에 p 두운까지 맞춘 문장입니다. 왜 상대 규칙을 따르는지 근거를 짧게 댈 때 씁니다.
- 예문: Our team is a support function, not a peer of the product org, so their roadmap sets our priorities.
- 유사어: a guest, not a host (비유), subordinate to (격식), plays second fiddle to (구어, 약간 자조적)

## "owns its quoting"
- 레지스터: technical, professional
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 어떤 선택을 한 쪽이 그 결과·뒷감당까지 책임진다고 적을 때(설계 근거)
- 한국어: (그 따옴표 처리까지) 스스로 책임진다
- 설명: "whoever wants one writes `["sh", "-c", "…"]` and owns its quoting." 동사 `own` 은 "소유"가 아니라 "책임지고 떠맡다"입니다. 툴은 셸 인용 규칙을 대신 처리하지 않는다는 선긋기입니다.
- 예문: If you add a custom hook, you own its maintenance when the API changes.
- 유사어: is responsible for (평이·격식), takes on (떠맡다), is on the hook for (구어, 부담 강조)

## "without being confused with (a crash)"
- 레지스터: professional, technical
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 신호·상태가 다른 것과 헷갈리지 않게 설계했다고 설명할 때(문서)
- 한국어: (충돌·오류로) 오인되지 않고
- 설명: "ordinary tools can say 'skip' without being confused with a crash." `without + being + p.p.` 수동 동명사 구조입니다. 주어(tools)가 오해를 "받는" 쪽이라 수동이 됩니다.
- 예문: The status code lets the client retry without being confused with a permanent error.
- 유사어: without being mistaken for (더 흔한 짝), so it isn't read as (평이), distinguishable from (형용사형)

## "a silent skip would hide a broken check forever"
- 레지스터: technical, professional
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 오류를 조용히 삼키면 안 되는 이유를 짧게 댈 때(설계 리뷰·글)
- 한국어: 조용히 건너뛰면 고장 난 점검이 영영 묻힌다
- 설명: 가정법 `would` 로 "그렇게 설계했다면 생길 일"을 보여 주며 반대 선택을 정당화합니다. silent skip / broken check 처럼 형용사+명사 짝이 대칭입니다.
- 예문: Catching every exception here would hide a broken connection forever, so we let it fail loudly.
- 유사어: fail silently (흔한 개발 용어), swallow the error (구어), mask a fault (격식)
- 반의어: fail loudly, fail fast

## "Revisit if a real use appears."
- 레지스터: professional, technical
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 거절한 대안을 문서에 남기며 재검토 조건을 붙일 때(ADR·리뷰 코멘트)
- 한국어: 실제 쓸 곳이 생기면 다시 본다
- 설명: 주어를 생략한 명령형 메모체입니다. "지금은 안 하지만 영영 닫힌 건 아니다"를 조건 하나로 깔끔하게 남깁니다. YAGNI 를 정중하게 말하는 문장입니다.
- 예문: We're not adding export to PDF yet; revisit if a customer actually asks for it.
- 유사어: Parking this until there's demand (구어), Deferred pending a concrete use case (격식), Cross that bridge when we come to it (관용)

## "dropped, never queued"
- 레지스터: technical
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 밀린 작업을 버리는지 쌓는지 정책을 한 줄로 밝힐 때(기술 문서)
- 한국어: 버려질 뿐, 대기열에 쌓이지 않는다
- 설명: "Occurrences are dropped, never queued." 수동태 두 개를 `never` 로 맞세워 정책의 대비를 또렷하게 만듭니다. 문서에서 "A, never B" 는 "절대 B는 아니다"를 강하게 보증합니다.
- 예문: Alerts that arrive during maintenance are dropped, never queued, so you won't get a flood afterwards.
- 유사어: discarded rather than buffered (격식), thrown away, not saved for later (평이)
- 반의어: queued up, backlogged

## "nothing broke, somebody decided"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 실패와 의도적 중단을 구분해 동료를 안심시킬 때(구어·문서 모두)
- 한국어: 고장 난 게 아니라 누가 그렇게 정한 것이다
- 설명: 짧은 두 절을 쉼표로 붙인 대구입니다. 원인(장애) vs 의지(결정)를 대비해 "cancelled is not a failure"를 한 번 더 못 박습니다.
- 예문: The batch didn't fail last night — nothing broke, somebody decided to pause it for the audit.
- 유사어: It was intentional, not an error (평이), a deliberate stop (격식), by design (기술 구어)

## "spends agent quota"
- 레지스터: technical, professional
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 자원·사용량이 헛되이 소모되는 문제를 말할 때(문서·회의)
- 한국어: 에이전트 사용 한도를 써 버린다
- 설명: "the automation starts, provisions a workspace and a worktree, spends agent quota, and the agent finds nothing to do." 동사 셋을 나열한 뒤 마지막 절로 허무한 결과를 보여 주는 문장 리듬도 함께 익혀 둘 만합니다.
- 예문: Every empty run still spends agent quota, so we added a precheck.
- 유사어: burns through (구어, 빠르게 소진), eats into (일부를 갉아먹음), consumes (중립·격식)

## "hands back"
- 레지스터: technical, conversational
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 함수·서비스가 결과물을 돌려준다고 쉽게 말할 때(기술 구어)
- 한국어: 돌려준다, 넘겨준다
- 설명: "What `host.Provision` hands back." returns 의 구어 버전입니다. 사람이 손에서 손으로 건네는 이미지라 설명문을 부드럽게 만듭니다.
- 예문: The login endpoint hands back a short-lived token and a refresh token.
- 유사어: returns (기술 표준), gives back (더 평이), yields (격식·제너레이터 맥락)

## "the unit the user thinks in"
- 레지스터: professional
- 출처: transcript:pm_notes (CONTEXT.md)
- 맥락: 어떤 개념이 사용자 관점의 기본 단위임을 강조할 때(제품·설계 글)
- 한국어: 사용자가 머릿속에서 다루는 단위
- 설명: 관계사 생략 + 전치사로 끝나는 구조(`the unit (that) the user thinks in`)입니다. 문장 끝 전치사는 현대 영어 문어에서도 자연스럽습니다. "in which the user thinks" 는 지나치게 딱딱합니다.
- 예문: For our customers, the project is the unit they think in, not the individual file.
- 유사어: the user's mental model (UX 용어), how users frame it (평이), the primary abstraction (기술 격식)

## "say 'not now'"
- 레지스터: conversational, technical
- 출처: transcript:pm_notes (ADR 0014)
- 맥락: 시스템·사람이 거절이 아닌 "지금은 아님"을 표현할 때(구어·문서 비유)
- 한국어: "지금은 아니야"라고 말하다 — 나중엔 될 수 있다는 보류
- 설명: "Users asked for a cheap check that runs first and can say 'not now'." 점검 스크립트를 사람처럼 말하게 하는 의인화로 개념을 쉽게 전합니다. no 와 달리 미루는 것이지 막는 게 아닙니다.
- 예문: The rate limiter doesn't block you; it just says "not now" and asks you to retry in a minute.
- 유사어: hold off (미루다), defer (격식), take a rain check (구어: 다음에 하자)
- 반의어: go ahead, give the green light
