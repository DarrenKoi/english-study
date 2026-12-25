# 2026-12-26 — 새 표현

오늘 배치는 문서 36개와 대화 기록 2개입니다. 문서는 전부 skewnono-design-refresh 에서 왔고 그중 영어로 된 것은 FTP 다운로더 설계 기록과 리뷰 티켓 묶음입니다. 전에 한 번씩 다룬 문서가 많아 이미 노트에 있는 표현은 빼고 아직 안 고른 문장만 모았습니다. 대화 기록은 pm_notes 에서 HBM 패키징 기사를 조사한 내용입니다. 앞쪽 열 개는 리뷰 티켓에서 문제를 짚는 말, 가운데 다섯은 반도체 기사 문장, 뒤쪽 셋은 조사 보고에서 쓰는 말입니다. 내가 쓴 한글이나 영어도, 한국어로 된 답변도 배치에 없어 코칭 카드는 만들지 않았습니다.

## "the motivation is genuine, but it is unsanctioned"
- 레지스터: professional
- 출처: repo:skewnono-design-refresh docs/tickets/fail-issue/03-record-recipe-tat-edit-decision.md
- 맥락: 이유는 이해하지만 승인 없이 한 일이라고 짚을 때(리뷰·감사 문서, 격식)
- 한국어: 동기는 정당하지만 승인받지 않은 변경이다
- 설명: 먼저 인정하고 `but` 뒤에서 문제를 짚습니다. `genuine` 은 꾸며 낸 핑계가 아니라 진짜 이유가 있었다는 말. `unsanctioned` 는 허가 절차를 거치지 않았다는 뜻이고 나쁜 짓이라는 비난은 약합니다. `sanction` 은 동사로는 "승인하다"인데 명사 복수 `sanctions` 는 "제재"라서 거의 반대가 됩니다.
- 예문: The motivation is genuine, but the change is unsanctioned, so please get it approved first.
- 유사어: well-meant but not approved (평이), made without authorization (격식, 더 딱딱함)
- 반의어: signed off (정식으로 승인된)

## "reads §10 as true when it no longer is"
- 레지스터: professional, technical
- 출처: repo:skewnono-design-refresh docs/tickets/fail-issue/03-record-recipe-tat-edit-decision.md
- 맥락: 문서가 낡아서 읽는 사람이 옛 내용을 사실로 믿게 될 때(문서 리뷰, 중립)
- 한국어: 이제는 사실이 아닌데도 10절을 사실로 읽는다
- 설명: `read A as B` 는 A 를 B 로 받아들이다. 뒤의 `when` 은 시간이 아니라 "~인데도"라는 대조입니다. `no longer is` 다음에는 `true` 가 생략됐습니다. 이렇게 뒤가 생략되면 be 동사를 줄여 쓰지 못합니다(`when it no longer's` 는 틀린 말).
- 예문: New hires read the old guide as current when it no longer is.
- 유사어: still takes it at face value (적힌 그대로 믿다), is misled by an outdated section (격식)

## "this ticket is about the record, not the code behavior"
- 레지스터: professional, conversational
- 출처: repo:skewnono-design-refresh docs/tickets/fail-issue/03-record-recipe-tat-edit-decision.md
- 맥락: 논의가 옆길로 새기 전에 이 건의 범위를 못 박을 때(티켓·회의, 중립)
- 한국어: 이 티켓은 기록에 관한 것이지 코드 동작에 관한 것이 아니다
- 설명: `X is about A, not B` 는 범위를 한 문장으로 자르는 틀입니다. 버리는 쪽을 뒤에 두어 "그 얘기는 여기서 안 한다"가 분명해집니다. `the record` 는 남겨 둔 공식 기록. `for the record`(분명히 해 두자면), `off the record`(비공개로)와 같은 단어입니다.
- 예문: This meeting is about the schedule, not the budget.
- 유사어: The question here is A, not B (논점을 짚는 느낌), this concerns A rather than B (격식)

## "A contract that contradicts itself on ordering is worse than no contract"
- 레지스터: professional, technical
- 출처: repo:skewnono-design-refresh docs/tickets/fail-issue/02-yaml-eqp-ids-field-order.md
- 맥락: 잘못된 문서가 없는 문서보다 해롭다고 주장할 때(리뷰 근거, 격식에서 중립)
- 한국어: 순서를 두고 스스로 모순되는 계약 문서는 없느니만 못하다
- 설명: `contradict itself` 는 한 문서 안에서 앞뒤 말이 서로 어긋나다. 어느 대목이 어긋나는지는 `on` 으로 붙입니다. 여기서 `contract` 는 API 응답 형식을 정한 약속 문서입니다. `worse than no + 명사` 는 "없느니만 못하다"에 딱 맞는 틀입니다. 앞에 이미 나온 명사라면 `worse than none` 으로 줄입니다(같은 묶음의 다른 티켓에 `false comments are worse than none` 이 있습니다).
- 예문: A map that contradicts itself is worse than no map at all.
- 유사어: does more harm than good (득보다 실이 많다, 회화에서도 흔함), you'd be better off without it (구어)
- 반의어: better than nothing (없는 것보다는 낫다)

## "will trust the stronger claim"
- 레지스터: professional
- 출처: repo:skewnono-design-refresh docs/tickets/docs-provenance/01-wafer-map-provenance-mark.md
- 맥락: 두 자료의 말이 다를 때 사람들이 단정적인 쪽을 믿는다고 경고할 때(문서 리뷰)
- 한국어: 더 단정적인 쪽 주장을 믿게 된다
- 설명: 여기서 `stronger` 는 근거가 탄탄하다는 말이 아니라 말투가 더 단정적이라는 말입니다. 한쪽은 "추론"이라 적고 다른 쪽은 "확인된 사실"이라 적으면 읽는 사람은 뒤쪽을 따라갑니다. `make a strong claim`(세게 주장하다)도 같은 쓰임입니다.
- 예문: If the two reports disagree, most readers will trust the stronger claim.
- 유사어: go with the more confident version (구어), defer to the more assertive source (격식)
- 반의어: take it with a grain of salt (걸러 듣다)

## "a reader may wait forever for a cleanup that never runs"
- 레지스터: professional, conversational
- 출처: repo:skewnono-design-refresh docs/tickets/docs-provenance/02-stale-comment-fixes.md
- 맥락: 틀린 설명 때문에 헛되이 기다리게 되는 상황을 그릴 때(리뷰·구어 모두)
- 한국어: 읽는 사람이 결코 실행되지 않을 정리 작업을 하염없이 기다릴지도 모른다
- 설명: `wait for + 명사 + that never 동사` 는 오지 않을 것을 기다린다는 틀입니다. 앞으로의 일인데도 `never runs` 로 현재형을 썼습니다. 어쩌다 안 도는 게 아니라 애초에 돌 일이 없다는 사실이라서입니다.
- 예문: We waited an hour for a bus that never came.
- 유사어: wait in vain for (문어체), hold your breath for (주로 `don't hold your breath`, 구어)

## "so nobody trusts a green home run as coverage of the filter"
- 레지스터: technical, professional
- 출처: repo:skewnono-design-refresh docs/tickets/docs-provenance/02-stale-comment-fixes.md
- 맥락: 테스트가 통과했다고 그 기능까지 검증된 것은 아니라고 미리 막을 때(개발 문서)
- 한국어: 집에서 돌린 테스트가 통과했다고 필터까지 검증됐다고 믿는 사람이 없도록
- 설명: `green` 은 테스트가 모두 통과한 상태. `home run` 은 야구 홈런이 아니라 집 환경에서 한 번 돌린 실행입니다(`run` 이 명사). `trust A as B` 는 A 를 B 로 믿고 기대다. `so nobody …` 는 `so that nobody …` 에서 `that` 이 빠진 꼴로 목적을 나타냅니다.
- 예문: Label the demo data clearly so nobody trusts it as real sales figures.
- 유사어: mistake a passing run for real coverage (착각에 초점), read too much into a green build (구어, 지나치게 해석하다)

## "has already confused one reader"
- 레지스터: professional, conversational
- 출처: repo:skewnono-design-refresh docs/tickets/dedup-refactors/04-compare-column-shared-type.md
- 맥락: 고치자는 근거로 실제 피해 사례를 들 때(리뷰 의견, 중립)
- 한국어: 벌써 한 사람이 헷갈렸다
- 설명: `may confuse readers` 는 추측이지만 `has already confused one reader` 는 일어난 일입니다. 현재완료와 `already` 가 만나 "걱정이 아니라 벌써 벌어졌다"가 됩니다. 숫자가 고작 하나라도 추측보다 설득력이 셉니다.
- 예문: The new button label has already confused one customer, so let's change it today.
- 유사어: has already tripped someone up (구어), has caused confusion at least once (격식)
- 반의어: hasn't caused any trouble so far (아직 탈이 없었다)

## "the copies disagree … one day after landing"
- 레지스터: technical, conversational
- 출처: repo:skewnono-design-refresh docs/tickets/dedup-refactors/01-variant-chips-component.md
- 맥락: 코드가 들어간 지 얼마 안 돼 벌써 문제가 생겼다고 말할 때(개발팀 대화·리뷰)
- 한국어: 들어간 지 하루 만에 사본끼리 어긋난다
- 설명: `land` 는 변경이 본 브랜치에 들어가다. 비행기 착륙에서 온 개발자 말입니다. 사물이 주어인 `disagree` 는 서로 값이나 이름이 맞지 않는다는 뜻이고 무엇이 어긋나는지는 `on` 으로 붙입니다(원문은 `disagree on the index name`). `one day after` 앞에 `only` 를 더하면 놀라움이 커집니다.
- 예문: The two price lists disagree on shipping costs only one day after the update.
- 유사어: are already out of sync (흔한 말), have diverged (격식)
- 반의어: still match (아직 일치한다)

## "the first time someone forgets one file"
- 레지스터: conversational, professional
- 출처: repo:skewnono-design-refresh docs/tickets/dedup-refactors/02-shared-table-ui-map.md
- 맥락: 사람의 기억에 기대는 방식은 언젠가 깨진다고 말할 때(회의·리뷰, 구어에서 중립)
- 한국어: 누군가 파일 하나를 빠뜨리는 순간
- 설명: `the first time + 절` 은 접속사처럼 쓰여 "처음 ~하는 그때"를 뜻합니다. 앞으로의 일이어도 절 안은 현재형입니다(`will forget` 아님). `if someone forgets` 보다 "반드시 한 번은 온다"는 뉘앙스가 들어 있습니다.
- 예문: This checklist will fail the first time someone skips a step.
- 유사어: as soon as someone slips up (구어), sooner or later someone will forget (언젠가는)

## "If any film pinches off at the top, a void will form"
- 레지스터: technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고(semiengineering TSV 기사 인용)
- 맥락: 좁은 구멍의 입구가 먼저 막혀 속이 비는 현상을 설명할 때(반도체 공정)
- 한국어: 어느 막이든 위쪽에서 먼저 막혀 버리면 보이드가 생긴다
- 설명: `pinch off` 는 손가락으로 집듯 좁아지다가 닫혀 끊기다. 여기서는 목적어 없이 막이 스스로 막히는 자동사로 썼습니다. `If + 현재형, will + 동사` 는 조건이 맞으면 그렇게 된다는 틀이고 `any` 는 "어느 것이든 하나라도"입니다.
- 예문: If the opening pinches off too early, a void will form inside the trench.
- 유사어: close up at the top (평이), seal prematurely (격식)
- 반의어: fill completely from the bottom up (바닥부터 빈틈없이 채워지다)

## "cut chip thickness, gap height, and bump pitch roughly in half to fit the taller stack"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(ServeTheHome SK hynix Hot Chips 2026 기사 인용)
- 맥락: 치수나 비용을 절반쯤 줄였다고 전할 때(기술 기사·업무 보고, 중립)
- 한국어: 더 높은 적층을 넣으려고 칩 두께, 간격 높이, 범프 피치를 대략 절반으로 줄였다
- 설명: `cut A in half` 는 A 를 절반으로 줄이다. 목적어가 길어도 `in half` 는 맨 뒤에 갑니다. `roughly` 는 정확히 절반은 아니라는 단서라서 `in half` 바로 앞에 붙습니다. `fit` 은 정해진 공간 안에 들여놓다. HBM4 모듈의 전체 높이가 775 µm 로 묶여 있어 더 쌓으려면 층마다 얇아져야 합니다.
- 예문: We cut the meeting roughly in half to fit the client's schedule.
- 유사어: halved (한 단어, 격식), slashed by about 50% (기사체, 극적)
- 반의어: doubled (두 배로 늘렸다)

## "handles thin-die warpage better at the cost of higher thermal resistivity"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고(ServeTheHome SK hynix Hot Chips 2026 기사 인용)
- 맥락: 장점과 그 대가를 한 문장에 담을 때(기술 비교·제안서, 격식에서 중립)
- 한국어: 얇은 다이의 휨은 더 잘 다루지만 대신 열저항률이 높아진다
- 설명: `at the cost of + 명사` 는 무언가를 얻는 대신 잃는 것을 밝히는 말입니다. 돈 얘기가 아닙니다. 금액을 말하려면 `at a cost of $500` 처럼 관사가 `a` 로 바뀝니다. 원문은 앞에 다른 공법을 두고 `while` 로 이어 두 방식의 장단점을 맞세웠습니다.
- 예문: The new schedule gives us more time to test at the cost of a later launch.
- 유사어: at the expense of (잃는 쪽을 더 아깝게 봄), but you pay for it with (구어)
- 반의어: with no downside (단점 없이)

## "12-high in production and 16-high under qualification"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(ServeTheHome SK hynix Hot Chips 2026 기사 인용)
- 맥락: 제품마다 어느 단계에 와 있는지 짧게 알릴 때(제품 발표·현황 보고)
- 한국어: 12단은 양산 중, 16단은 인증 평가 중
- 설명: `in production` 은 양산 중, `under qualification` 은 고객이나 규격의 합격 판정을 받는 중. `under + 명사` 는 무엇을 받는 중이라는 틀이라 `under review`, `under construction`, `under investigation` 이 다 같은 구조입니다. `12-high` 는 12단으로 쌓았다는 업계 말입니다.
- 예문: The first model is in production, and the second is still under qualification.
- 유사어: being qualified (동사로 풀기), still being tested (평이)
- 반의어: fully qualified (인증을 마친)

## "only if yield levels can be maintained as bumps scale below 20 microns"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(semiengineering HBM 범프 기사 인용)
- 맥락: 장점을 말하면서 그 장점이 성립하는 조건을 붙일 때(기술 기사·제안서, 격식)
- 한국어: 범프가 20미크론 아래로 작아져도 수율이 유지될 때에만
- 설명: 원문은 앞에 "범프 기술이 하이브리드 본딩보다 싸다"고 하고 `but only if` 로 조건을 걸었습니다. `if` 는 조건 하나를 드는 말이고 `only if` 는 그 조건이 깨지면 성립하지 않는다는 말. `scale` 은 반도체 글에서 크기를 줄여 간다는 뜻으로 쓰입니다. 일반 업무에서 `scale` 은 `scale up` 처럼 오히려 키우는 쪽이 흔합니다.
- 예문: The plan saves money, but only if quality can be maintained as we grow.
- 유사어: provided that yields hold (격식, 짧음), as long as yields don't drop (구어)
- 반의어: regardless of yield (수율과 상관없이)

## "gives two footprints for HBM4 … and does not reconcile them"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(에이전트가 쓴 문장, 줄임)
- 맥락: 한 자료 안에서 숫자가 엇갈리는데 설명이 없다고 보고할 때(조사·검수, 격식)
- 한국어: HBM4 의 면적을 두 가지로 적어 놓고 왜 다른지 설명하지 않는다
- 설명: `reconcile` 은 어긋난 두 수치나 주장을 맞춰 보고 앞뒤가 맞게 정리하다. 회계에서 장부를 맞출 때도 쓰는 말입니다. 어느 쪽이 맞는지 고르지 않고 어긋난다는 사실만 그대로 전하는 문장이라 보고서에 쓰기 좋습니다. `footprint` 는 부품이 차지하는 바닥 면적.
- 예문: The report gives two different totals and does not reconcile them.
- 유사어: leaves the discrepancy unexplained (격식), never says which one is right (구어)

## "Nothing from memory has been filled in"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(에이전트가 쓴 문장)
- 맥락: 확인하지 못한 칸을 기억이나 짐작으로 메우지 않았다고 밝힐 때(조사 보고)
- 한국어: 기억에 기대어 채워 넣은 것은 없다
- 설명: 주어를 `Nothing` 으로 세워 하나도 없다고 못 박습니다. `I didn't fill in anything from memory` 와 뜻은 같지만 보고하는 사람 대신 보고서의 상태에 초점이 갑니다. `fill in` 은 빈칸을 채우다. 양식에는 `fill in`, 양식 전체를 작성할 때는 `fill out` 도 씁니다.
- 예문: Two answers are still blank, and nothing from memory has been filled in.
- 유사어: I haven't guessed at anything (구어), no figures have been supplied from recall (격식)
- 반의어: the gaps were filled with estimates (빈 곳은 추정치로 채웠다)

## "answered part of the question"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 조사 중 진행 보고(에이전트가 쓴 문장)
- 맥락: 찾긴 했는데 아직 모자란다고 중간 상황을 알릴 때(업무 대화·진행 보고)
- 한국어: 질문의 일부에는 답이 됐다
- 설명: 원문은 `The abstracts answered part of the question, but …` 로 시작해 모자란 점을 대고 다음에 할 일(`I'll try the PDF versions to fill those gaps`)로 끝납니다. 사물이 주어라 "초록을 읽어 보니 일부는 풀렸다"가 짧게 표현됐습니다. `part of` 앞에는 보통 관사를 붙이지 않습니다.
- 예문: Your email answered part of the question, but I still need the delivery date.
- 유사어: got us halfway there (구어), partially addressed the question (격식)
- 반의어: settled the question (질문을 완전히 매듭지었다)
