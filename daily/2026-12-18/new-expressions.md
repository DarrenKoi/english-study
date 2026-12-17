# 2026-12-18 — 새 표현

오늘 배치는 대화 2개입니다. 하나는 skewnono_v3_nuxt 에서 VeritySEM 레시피 검색에 열 세 개를 더한 작업이고 다른 하나는 pm_notes 의 논문 출처 확인 보고입니다. 작업을 마무리해 알리는 말과 어디까지 확인했는지 밝히는 말이 주로 나왔습니다. 함께 실린 프로젝트 규칙과 도구 지침의 표현은 대부분 이미 노트에 있어 건너뛰었습니다.

## "need to know why before changing that"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt [assistant] (VeritySEM id 를 나누지 말라는 규약을 발견한 대목)
- 맥락: 기존 규칙이나 코드가 이상해 보여도 이유부터 알아보겠다고 말할 때(리뷰, 회의·구어)
- 한국어: 그걸 바꾸기 전에 이유부터 알아야 한다
- 설명: 원문은 `The contract says VeritySEM ids are "NEVER split". I need to know why before changing that.` 입니다. `why` 뒤에 올 `they are never split` 을 통째로 생략했습니다. 앞 문장에 이미 나온 내용이라 `why` 하나로 충분합니다. `before` 뒤는 `-ing` 입니다.
- 예문: This timeout is set to 90 seconds, and I need to know why before changing that.
- 유사어: I'd like to understand the reasoning first (정중, 회의), let me find out why it's there (구어)
- 반의어: just change it and see (일단 바꿔 보다, 구어)

## "one fair finding"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant] (Codex 리뷰 결과를 받은 대목)
- 맥락: 리뷰에서 나온 지적 하나를 타당하다고 받아들일 때(코드 리뷰)
- 한국어: 타당한 지적 하나
- 설명: 원문은 `One fair finding: no test pins that ...` 입니다. `fair` 는 '공정한'에서 넓어져 '그렇게 말할 만한'이라는 뜻으로 씁니다. 콜론 앞에 평가를 먼저 두고 뒤에 내용을 적는 메모식 문장이라 동사가 없습니다.
- 예문: The reviewer had one fair finding: the error message never says which file failed.
- 유사어: a valid point (가장 무난), a legitimate concern (격식, 우려에 가까움)
- 반의어: a false positive (잘못 짚은 지적)

## "no test pins that ..."
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [assistant] (빠진 테스트를 설명한 대목)
- 맥락: 어떤 동작을 보장해 주는 테스트가 없다고 짚을 때(코드 리뷰, PR 본문)
- 한국어: ~라는 점을 고정해 주는 테스트가 없다
- 설명: `pin` 은 핀으로 꽂아 움직이지 못하게 한다는 말이고 테스트에서는 '이 동작이 바뀌면 바로 실패하게 묶어 둔다'는 뜻입니다. `that` 뒤에는 명사가 아니라 완전한 절이 옵니다. `There is no test that ...` 보다 짧고 주어 `no test` 가 앞에서 바로 부정합니다.
- 예문: No test pins that an empty list returns 200 instead of 404.
- 유사어: nothing locks in that ... (같은 비유, 구어), ... is not covered by a test (평이함)
- 반의어: a test guards this behavior (테스트가 지켜 준다)

## "the wider suite"
- 레지스터: technical
- 출처: transcript:skewnono-v3-nuxt [assistant] (커밋 직전 보고)
- 맥락: 새 테스트 하나가 아니라 주변까지 넓혀 돌린 테스트를 가리킬 때(작업 보고)
- 한국어: 범위를 넓힌 테스트 묶음
- 설명: 원문은 `The new test fails when that guard is removed, and the wider suite passes.` 입니다. `wider` 는 '방금 말한 것보다 넓은'이라는 비교라서 `than` 없이도 통합니다. 전부 돌렸다면 `the full suite` 라고 해야 정확합니다. `the wider team`, `the wider context` 처럼 사람이나 맥락에도 붙입니다.
- 예문: My new test passes, and the wider suite is still green.
- 유사어: the full suite (전체를 다 돌렸을 때만), the surrounding tests (주변 테스트)
- 반의어: the single test (그 테스트 하나)

## "the same way X handles Y"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant] (형식이 다른 id 처리 설명)
- 맥락: 새 동작을 상대가 이미 아는 동작에 빗대어 설명할 때(기능 설명, 말과 글 모두)
- 한국어: X 가 Y 를 처리하는 것과 똑같이
- 설명: 원문은 `the same way Provision handles odd ids` 입니다. `in the same way that` 에서 `in` 과 `that` 이 빠진 꼴이고 뒤에 절이 바로 붙습니다. 처음부터 다시 설명하지 않고 아는 화면에 기대므로 짧습니다. 오늘 내가 쓴 `like we have done for provision` 도 이 틀로 바꾸면 깔끔합니다.
- 예문: The app retries failed uploads the same way it handles failed downloads.
- 유사어: just as X does (조금 격식), like X does (구어)
- 반의어: unlike X (X 와 달리)

## "sort to the bottom"
- 레지스터: technical, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant] (빈 값의 정렬 위치 설명)
- 맥락: 정렬했을 때 어떤 행이 맨 아래로 간다고 설명할 때(표·목록 UI)
- 한국어: 정렬하면 맨 아래로 가다
- 설명: 원문은 `Those leave the three columns blank and sort to the bottom` 입니다. 사람이 행을 정렬하는 것이 아니라 행이 스스로 가는 것처럼 자동사로 썼습니다. `The door opens` 와 같은 쓰임입니다. `to` 는 도착점을 나타냅니다.
- 예문: Rows without a date sort to the bottom of the table.
- 유사어: end up at the bottom (평이한 구어), are listed last (격식)
- 반의어: sort to the top (맨 위로 가다)

## "That was my reading"
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant] (Product 매핑 확인 요청)
- 맥락: 자료를 보고 내가 그렇게 해석했을 뿐 확정은 아니라고 밝힐 때(확인 요청)
- 한국어: 제가 그렇게 이해했습니다(해석입니다)
- 설명: 원문은 `That was my reading, so it's marked OFFICE-VERIFY in the docs.` 입니다. `reading` 은 '읽기'가 아니라 '해석'입니다. 사실과 해석을 갈라 두어 상대가 편하게 고쳐 줄 수 있습니다. 과거형 `was` 는 작업할 때의 판단이었다는 뜻이고 지금 의견이면 `That's my reading` 입니다.
- 예문: The spec seems to allow empty names; that was my reading, so please correct me if I'm wrong.
- 유사어: That's how I understood it (평이함), my interpretation was (격식)
- 반의어: That's confirmed (확인된 사실이다)

## "Nothing is left open on this one except ..."
- 레지스터: professional, conversational
- 출처: transcript:skewnono-v3-nuxt [assistant] (작업 마무리 보고)
- 맥락: 이 건은 끝났고 남은 것은 하나뿐이라고 알릴 때(마무리 보고)
- 한국어: 이 건에서 남은 것은 ~뿐이다
- 설명: 원문은 `Nothing is left open on this one except your normal office pull or deploy.` 입니다. `open` 은 이슈가 닫히지 않은 상태를 말합니다. `this one` 은 지금 이야기하는 건을 가볍게 받습니다. `except` 뒤에 상대가 할 일을 두어 다음 행동이 문장 끝에 남습니다.
- 예문: Nothing is left open on this one except your final sign-off.
- 유사어: All that's left is ... (구어, 긍정문), the only outstanding item is ... (격식)
- 반의어: There are still a few loose ends (아직 자잘하게 남았다)

## "what your engineers call X"
- 레지스터: conversational, professional
- 출처: transcript:skewnono-v3-nuxt [assistant] (용어 확인 질문)
- 맥락: 현장에서 쓰는 말과 내가 쓴 말이 같은지 물을 때(용어 확인)
- 한국어: 그쪽 엔지니어들이 X 라고 부르는 것
- 설명: 원문은 `is the second part of a VeritySEM id (S2) what your engineers call the Product` 입니다. `call A B`(A 를 B 라고 부르다)에서 A 가 `what` 으로 빠져나가고 B 만 남았습니다. 의문문이지만 `what` 절 안은 `your engineers call` 로 평서문 어순입니다.
- 예문: Is this what your engineers call the golden sample?
- 유사어: what you refer to as X (격식), what's known as X (널리 통하는 이름)

## "this needs only X"
- 레지스터: professional
- 출처: transcript:skewnono-v3-nuxt [assistant] (배포 방법 안내)
- 맥락: 상대가 할 일이 X 하나로 끝난다고 안심시킬 때(배포 안내, 글)
- 한국어: X 만 하면 된다
- 설명: 원문은 `this needs only the normal pull or deploy` 입니다. `only` 를 꾸미는 말 바로 앞에 두는 것이 글의 기본이고 말할 때는 `this only needs X` 가 더 흔합니다. 원문은 바로 뒤에서 하지 않아도 되는 일(`you don't need to re-copy`)까지 적어 헷갈릴 틈을 없앴습니다.
- 예문: This needs only a page refresh; you don't have to log in again.
- 유사어: all you need is X (구어), X is sufficient (격식)
- 반의어: this also requires X (X 도 필요하다)

## "in smaller slices"
- 레지스터: conversational, technical
- 출처: transcript:skewnono-v3-nuxt [assistant] (잘리는 출력을 나눠 읽는 대목)
- 맥락: 한 번에 다루기 큰 것을 잘게 나눠 처리한다고 할 때(작업 설명·구어)
- 한국어: 더 작게 나눠서
- 설명: 원문은 `Output over about 5 KB gets cut, so I'll read in smaller slices` 입니다. `in` 은 방식을 나타내어 `in batches`, `in stages` 와 같은 틀입니다. `slice` 는 이어진 덩어리에서 얇게 잘라 낸 한 조각이라 파일이나 로그의 일부 구간에 잘 맞습니다.
- 예문: The log is huge, so let's go through it in smaller slices.
- 유사어: in chunks (가장 흔함), bit by bit (구어, 조금씩)
- 반의어: all at once (한꺼번에), in one go (한 번에, 구어)

## "only partly confirmed"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] (조사 보고 첫 문장)
- 맥락: 답은 찾았지만 일부는 확인하지 못했다고 먼저 밝힐 때(조사 보고, 글)
- 한국어: 일부만 확인된
- 설명: 원문은 `I read all seven sources, but three of the answers are only partly confirmed.` 입니다. `only` 가 붙어 '확인된 부분이 있다'보다 '모자라다' 쪽으로 무게가 갑니다. 보고서 맨 앞에서 한계를 숫자로 밝혀(`three of the answers`) 읽는 사람이 어디를 조심할지 압니다.
- 예문: The root cause is only partly confirmed, so treat this as a working theory.
- 유사어: not fully verified (비슷한 격식), still a bit shaky (구어, 미덥지 않음)
- 반의어: fully confirmed (완전히 확인된), confirmed verbatim (원문 그대로 확인된)

## "That is my calculation, not a reported number."
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] (테스트 표본 수를 추산한 대목)
- 맥락: 출처에 적힌 값이 아니라 내가 계산한 값이라고 구분할 때(보고서, 조사 메모)
- 한국어: 제가 계산한 값이며 원문에 보고된 수치가 아닙니다
- 설명: 원문은 685개를 60/40 으로 나눈다는 말에서 약 274개를 계산한 뒤 이 문장을 붙였습니다. `A, not B` 로 상대가 할 법한 오해를 바로 막습니다. `reported` 는 '논문에 실린'이라는 뜻의 과거분사 형용사입니다.
- 예문: That works out to about 40 users a day, but that is my calculation, not a reported number.
- 유사어: by my own math (구어), derived rather than reported (격식, 논문투)
- 반의어: as reported in the paper (논문에 실린 대로)

## "tie A to B"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] (표 6 과 표 7 의 관계 설명)
- 맥락: 두 정보가 서로 이어진다고, 또는 이어진다는 근거가 없다고 말할 때(분석 글)
- 한국어: A 를 B 와 연결 짓다
- 설명: 원문은 요약에 단계 수가 나오지만 `does not tie these to Table 7` 이라고 적었습니다. 숫자는 있으나 그 표의 숫자라는 근거가 없다는 말입니다. 끈으로 묶는다는 그림이 그대로 살아 있어 `connect` 보다 관계가 단단합니다. 수동형 `be tied to` 도 자주 씁니다.
- 예문: The report lists three outages but does not tie them to the new release.
- 유사어: link A to B (중립), attribute A to B (격식, 원인으로 돌림)
- 반의어: treat A and B separately (따로 다루다)

## "everything here comes from the abstract"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] (PDF 를 읽지 못한 항목의 단서)
- 맥락: 아래 내용의 출처가 한정되어 있다고 미리 알릴 때(조사 보고)
- 한국어: 여기 적은 내용은 모두 초록에서 가져왔다
- 설명: 원문은 `The PDF was unreadable as text, so everything here comes from the abstract.` 입니다. 본문을 못 읽었다는 이유와 그래서 근거가 초록뿐이라는 결과를 `so` 로 이었습니다. `everything` 은 단수라 `comes` 입니다.
- 예문: I couldn't open the full report, so everything here comes from the abstract.
- 유사어: this is based solely on the abstract (격식), I only got to read the abstract (구어)
- 반의어: drawn from the full text (본문 전체에서 뽑은)

## "originally formulated as X"
- 레지스터: professional, technical
- 출처: transcript:pm-notes [assistant] (QuALITY 데이터셋 설명)
- 맥락: 원래 모습과 지금 쓰는 모습이 다르다고 설명할 때(논문, 기술 문서)
- 한국어: 원래는 X 로 만들어진
- 설명: 원문은 `"originally formulated as a multiple-choice QA task", but the authors used ...` 로 이어집니다. `originally` 가 나오면 뒤에 `but` 이나 `now` 로 달라진 점이 따라오기 쉽습니다. `formulate` 는 문제나 정책을 형식을 갖춰 세운다는 격식체 동사입니다.
- 예문: The task was originally formulated as a ranking problem, but we treat it as classification.
- 유사어: first designed as X (평이함), started out as X (구어)
- 반의어: later recast as X (나중에 X 로 다시 짜인, 격식)
