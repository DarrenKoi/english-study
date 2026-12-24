# 2026-12-25 — 새 표현

오늘 배치는 문서 16개와 대화 기록 2개입니다. 문서는 FOUP 장부 앱 설계와 `ops_store`·`minio_handler`·`ftp_handler` 사용 가이드인데 본문이 한국어와 코드라 고를 영어 문장이 없었습니다. 표현은 모두 대화 기록에서 나왔습니다. 앞쪽 여섯 개는 archify 스킬의 보안 감사 페이지를 확인한 보고, 뒤쪽 열한 개는 웨이퍼 접합면의 보이드(붙인 면에 남은 빈틈)를 열로 찾는 논문과 학회 발표를 조사한 보고입니다. 내가 쓴 한글이나 영어가 없어 코칭 카드는 만들지 않았습니다.

## "The premise that Socket rates this skill "critical risk" does not match the page"
- 레지스터: professional
- 출처: transcript:hht-file-manager bc5b497c 감사 페이지 확인 보고
- 맥락: 질문에 깔린 전제가 자료와 다르다고 알릴 때(보고서·리뷰 답변, 격식)
- 한국어: Socket 이 이 스킬을 "심각한 위험"으로 평가했다는 전제는 페이지 내용과 맞지 않는다
- 설명: `the premise that + 문장` 에서 `that` 절은 전제의 내용을 풀어 주는 동격절입니다. `You are wrong` 대신 전제를 주어로 세워 사람이 아니라 정보가 틀렸다고 말합니다. `match` 는 타동사라 `match with the page` 로 쓰지 않습니다.
- 예문: The premise that the outage started on Monday does not match the server logs.
- 유사어: is not supported by the source (격식, 근거가 없음을 짚음), that's not what the page says (구어)
- 반의어: is consistent with the page (페이지 내용과 일치한다)

## "If you saw that label somewhere else, it did not come from this page"
- 레지스터: conversational, professional
- 출처: transcript:hht-file-manager bc5b497c 감사 페이지 확인 보고
- 맥락: 상대가 본 것을 부정하지 않으면서 출처가 다르다고 말할 때(메일·채팅, 중립)
- 한국어: 그 표시를 다른 데서 보셨다면 이 페이지에서 나온 것은 아닙니다
- 설명: `saw` 가 과거형이어도 가정법이 아닙니다. 정말 봤을지도 모르는 과거의 일을 조건으로 건 문장이고, 뒤 절도 `would` 없이 사실을 말하는 `did not come` 입니다. 상대가 착각했다고 몰지 않아 부드럽습니다.
- 예문: If you got a second invoice, it did not come from our system.
- 유사어: it must have come from another source (다른 출처일 거라고 추측), that wasn't us (구어, 우리 쪽이 아님)

## "persist across all future sessions and projects"
- 레지스터: technical
- 출처: transcript:hht-file-manager bc5b497c 감사 페이지 확인 보고(Gen Agent Trust Hub 지적 요약)
- 맥락: 설정이나 상태가 한 번으로 끝나지 않고 계속 따라다닌다고 쓸 때(문서·보안 검토)
- 한국어: 앞으로의 모든 세션과 프로젝트에 걸쳐 계속 남는다
- 설명: `persist` 는 사라지지 않고 남다. `across` 가 붙으면 경계를 넘어도 유지된다는 그림이 생겨 `across restarts`, `across devices` 처럼 씁니다. 원문은 `makes the behavior persist` 로, `make + 목적어 + 동사원형` 이라 `persists` 나 `to persist` 가 아닙니다.
- 예문: Your theme setting will persist across restarts and browser updates.
- 유사어: carry over to (다음으로 이어지다, 구어), stick (구어, 설정이 그대로 먹다)
- 반의어: reset every session (매번 초기화되다)

## "fetch icons from arbitrary HTTP(S) URLs"
- 레지스터: technical
- 출처: transcript:hht-file-manager bc5b497c 감사 페이지 확인 보고
- 맥락: 제한 없이 아무 값이나 받는다고 지적할 때(보안 검토·API 문서)
- 한국어: 임의의 HTTP(S) 주소에서 아이콘을 가져온다
- 설명: 기술 문서의 `arbitrary` 는 "어떤 값이든 제한 없이"입니다. 보안 글에 나오면 대개 경고로, 공격자가 고른 주소도 통한다는 말입니다. 일상 영어에서는 "근거 없이 제멋대로인"이라 `an arbitrary decision` 은 비판입니다. `random` 은 무작위로 뽑았다는 뜻이라 여기에 맞지 않습니다.
- 예문: The import tool should not accept arbitrary file paths from the user.
- 유사어: any URL at all (구어), user-supplied URLs (사용자가 넣은 주소라는 점을 짚음)
- 반의어: allowlisted URLs (허용 목록에 있는 주소)

## "hides the vendored logic from human review"
- 레지스터: technical, professional
- 출처: transcript:hht-file-manager bc5b497c 감사 페이지 확인 보고
- 맥락: 코드가 읽기 어려워 사람이 검토하지 못한다고 지적할 때(보안 검토·코드 리뷰)
- 한국어: 저장소에 넣어 둔 외부 코드의 동작을 사람이 검토하지 못하게 가린다
- 설명: `hide A from B` 는 A 를 B 에게서 숨기다. `vendored` 는 외부 라이브러리를 내려받아 자기 저장소에 함께 넣어 둔 상태를 말합니다. 원문의 주어는 압축된(minified) JavaScript 라 누가 일부러 숨겼다는 말은 아닙니다.
- 예문: Squashing everything into one commit hides the risky change from human review.
- 유사어: makes the bundled code hard to audit (풀어 쓰기), obscures (격식, 흐릿하게 가리다)
- 반의어: exposes ... to review (검토할 수 있게 드러내다)

## "significant control over the local execution environment"
- 레지스터: professional, technical
- 출처: transcript:hht-file-manager bc5b497c 감사 페이지 확인 보고(Gen Agent Trust Hub 인용)
- 맥락: 권한이 넓다는 우려를 격식 있게 적을 때(보안 보고서)
- 한국어: 로컬 실행 환경을 상당한 수준으로 좌우하는 권한
- 설명: 명사 `control` 은 전치사 `over` 와 짝입니다(`have control over the budget`). 동사일 때는 전치사 없이 `control the budget`. `significant` 는 크다는 판단만 전하고 얼마나 큰지는 말하지 않습니다.
- 예문: The new role gives contractors significant control over the billing settings.
- 유사어: a lot of say over (구어, 발언권이 크다), broad access to (접근 범위를 짚음)
- 반의어: limited control over (제한된 통제권)

## "This conflicts with the verbatim 10–100 μm range, so treat it as unconfirmed"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고
- 맥락: 두 자료의 숫자가 어긋나 하나를 보류하자고 할 때(보고서·검토 의견)
- 한국어: 원문에 적힌 10~100 μm 범위와 어긋나니 확인되지 않은 값으로 보라
- 설명: 원문 인용은 10~100 μm 인데 요약에는 15~108 μm 가 나와서 붙인 단서입니다. `conflict with` 는 둘이 함께 참일 수 없다는 말이고 동사일 때 강세는 뒤(con-FLICT)에 옵니다. `verbatim` 은 글자 그대로 옮긴. `unconfirmed` 는 틀렸다가 아니라 아직 모른다는 표시입니다.
- 예문: The date in the email conflicts with the contract, so treat it as unconfirmed.
- 유사어: doesn't line up with (구어), is inconsistent with (격식, 조금 더 부드러움)
- 반의어: agrees with, matches (일치하다)

## "I mark which items rely on it"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고
- 맥락: 덜 믿을 만한 근거를 쓴 항목을 따로 표시했다고 밝힐 때(보고서 머리말)
- 한국어: 어느 항목이 그것에 기댄 것인지 표시해 둔다
- 설명: `which items rely on it` 이 통째로 `mark` 의 목적어인 간접의문문입니다. 의문문이 아니라서 `do` 를 넣지 않습니다. `rely on` 은 믿고 기대다. 근거의 질이 고르지 않을 때 이 한마디가 있으면 독자가 숫자를 가려 읽습니다.
- 예문: Some of these prices are estimates, and I mark which rows rely on them.
- 유사어: I flag the items based on it (중립), items that depend on it are noted (격식, 수동)

## "yes, but only briefly"
- 레지스터: conversational
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고
- 맥락: 질문에 "그렇다"고 답하되 정도가 약하다고 덧붙일 때(대화·짧은 보고)
- 한국어: 그렇긴 한데 잠깐 언급만 된다
- 설명: 원문은 `Thermal signals: yes, but only briefly.` 입니다. 주어와 동사를 다 빼고 답과 단서만 남겼습니다. `briefly` 는 시간이 짧다와 분량이 적다를 다 가리킵니다. 풀어 쓰면 `Yes, it mentions them, but only briefly.`
- 예문: "Did they talk about the budget?" "Yes, but only briefly."
- 유사어: just in passing (지나가는 말로), it's touched on (중립, 살짝 다루다)
- 반의어: yes, at length (길게, 자세히)

## "Re-fetching either page will not change this result"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고
- 맥락: 다시 해 봐도 소용없다고 미리 알려 헛수고를 막을 때(보고 끝맺음)
- 한국어: 어느 쪽 페이지를 다시 받아 와도 이 결과는 달라지지 않는다
- 설명: 동명사 `Re-fetching` 이 주어라 "다시 받는 일"이 문장 앞에 섭니다. `either` 뒤에는 단수 명사(`either page`)가 오고 부정문에서는 "둘 중 어느 쪽도"가 됩니다. 원문은 뒤에 `as` 로 이유를 붙였습니다. 받아 온 본문이 중간에서 잘렸기 때문입니다.
- 예문: Restarting either server will not change the result, because the disk is full.
- 유사어: there's no point in trying again (구어), a retry would give the same result (중립)

## "gave the best balance between measurement sensitivity ... and signal-to-noise ratio"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(J. Appl. Phys. 136, 155303 인용)
- 맥락: 서로 당기는 두 조건 사이에서 고른 값을 설명할 때(논문·설계 근거)
- 한국어: 측정 감도와 신호 대 잡음비 사이에서 균형이 가장 좋았다
- 설명: `balance between A and B` 는 하나를 올리면 다른 하나가 나빠지는 관계를 깔고 있습니다. 여러 값을 시험해 보고 골랐다는 말이라 과거형 `gave` 를 썼습니다. 한쪽을 포기했다는 점을 드러내려면 `trade-off` 가 낫습니다.
- 예문: A batch size of 200 gave the best balance between speed and memory use.
- 유사어: was the sweet spot (구어), offered the best compromise between (중립, 양보의 느낌)

## "could be varied from 7 to 100 μm"
- 레지스터: technical
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(J. Appl. Phys. 136, 155303 인용)
- 맥락: 장비나 설정의 조절 범위를 적을 때(논문·사양서)
- 한국어: 7~100 μm 범위에서 바꿀 수 있었다
- 설명: 여기서 `vary` 는 사람이 값을 바꾸는 타동사라 수동태가 됩니다. `The size varies from 7 to 100 μm` 로 쓰면 크기가 제각각이라는 자동사 문장이 되어 뜻이 달라집니다. 이 `could` 는 추측이 아니라 그때 가능했다는 과거의 능력입니다.
- 예문: The fan speed could be varied from 800 to 2,400 rpm during the test.
- 유사어: was adjustable between 7 and 100 μm (사양 설명), we could set it anywhere from 7 to 100 (구어)
- 반의어: was fixed at (~로 고정되어 있었다)

## "was thinned to a desired thickness in the range of 10–100 μm"
- 레지스터: technical
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(J. Appl. Phys. 136, 155303 인용)
- 맥락: 시편을 어떤 치수로 가공했는지 적을 때(논문의 실험 방법 절, 격식)
- 한국어: 10~100 μm 범위에서 원하는 두께로 얇게 갈아 냈다
- 설명: `thin` 이 동사로 쓰였습니다. 도달한 값은 `to`, 줄어든 양은 `by` 입니다. `thinned to 50 μm` 는 결과가 50, `thinned by 50 μm` 는 50 만큼 깎았다는 말입니다. `desired` 는 "원하던"이라는 뜻의 과거분사로 실험 글에서 목표값 앞에 자주 붙습니다.
- 예문: The images were scaled to a desired width in the range of 600–1,200 pixels.
- 유사어: ground down to (구어, 갈아서 줄이다), reduced to a target thickness of (격식)

## "the thermal boundary resistance was measured to be"
- 레지스터: technical
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(J. Appl. Phys. 136, 155303 초록 인용)
- 맥락: 측정한 값을 보고할 때(논문·시험 성적서, 격식)
- 한국어: 열 경계 저항은 ~로 측정되었다
- 설명: `be measured to be + 값` 은 재 보니 그 값이었다는 정형 문장입니다. `measured as` 도 쓰지만 논문에서는 `to be` 가 흔합니다. 계산한 값이면 `was calculated to be`, 어림값이면 `was estimated to be` 로 동사만 바꿔 근거의 종류를 밝힙니다.
- 예문: The average response time was measured to be 180 milliseconds.
- 유사어: came out to (구어, 재거나 계산해 보니 ~였다), we measured ... at (능동, 중립)

## "chosen according to a thermal model"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(J. Appl. Phys. 136, 155303 초록 인용)
- 맥락: 값을 감으로 고르지 않고 기준에 따라 정했다고 밝힐 때(논문·설계 문서)
- 한국어: 열 모델에 따라 고른
- 설명: `according to` 는 두 갈래입니다. 사람이나 자료 앞에서는 "~에 따르면"(`according to the report`), 기준이나 규칙 앞에서는 "~에 맞추어"입니다. 여기는 뒤쪽입니다. `chosen` 은 앞의 `specific frequencies` 를 꾸미는 과거분사로 `that were` 가 빠져 있습니다.
- 예문: Seats are assigned according to the order in which people sign up.
- 유사어: based on (중립, 가장 흔함), in line with (방침이나 규정에 맞추어)
- 반의어: chosen at random (무작위로 고른)

## "struggle to detect sub-micron voids"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(Onto Innovation 발표 초록 인용)
- 맥락: 기존 방법의 약점을 부드럽게 짚을 때(발표 초록·제안서)
- 한국어: 1 μm 보다 작은 보이드는 잘 찾아내지 못한다
- 설명: `struggle to + 동사` 는 애를 쓰지만 잘 안 된다는 말입니다. `cannot detect` 는 불가능이라고 못 박고 `struggle to` 는 가끔은 된다는 여지를 남깁니다. 사람이 아닌 도구나 방법도 주어로 옵니다. 자기 제품을 소개하는 글에서 기존 방식을 이렇게 적는 일이 많으니 가려 읽으세요.
- 예문: Most speech tools struggle to understand two people talking at once.
- 유사어: have a hard time -ing (구어), have difficulty -ing (중립)
- 반의어: reliably detect (안정적으로 찾아내다)

## "enables high-resolution imaging of voids as small as 1 µm"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 보이드 열 검출 조사 보고(Onto Innovation 발표 초록 인용)
- 맥락: 장비나 기술의 한계 성능을 내세울 때(발표 초록·제품 소개, 격식)
- 한국어: 1 µm 크기의 작은 보이드까지 고해상도로 영상화한다
- 설명: `enable` 뒤에 명사(`imaging`)를 바로 놓은 꼴입니다. 사람을 넣으면 `enable us to image` 처럼 `to` 부정사가 옵니다. `as small as 1 µm` 은 가장 작은 쪽의 한계를 말하며 "이렇게 작은 것까지"라는 자랑이 섞입니다. 큰 쪽 한계는 `as large as` 입니다.
- 예문: The new camera enables clear tracking of objects as small as a coin.
- 유사어: lets you see voids down to 1 µm (구어), resolves features down to 1 µm (기술, 분해능을 짚음)
