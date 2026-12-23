# 2026-12-24 — 새 표현

오늘 배치는 문서 7개와 대화 기록 4개입니다. 문서는 모두 레시피 FTP 앱 설계 묶음이고 본문이 한국어라 고를 영어 문장이 없었습니다. 대화 기록 둘은 `/clear` 같은 명령만 남아 있습니다. 나머지 둘은 pm_notes 에서 돌린 자료 조사이고, 표현은 전부 여기서 나왔습니다. 앞쪽 열 개는 EUV 펠리클(노광 마스크를 덮는 얇은 보호막)의 방사율 논문과 그 보고서에서, 뒤쪽 여섯 개는 조사를 맡기고 결과를 알리는 문장과 기사 제목에서 골랐습니다. 내가 쓴 한글이나 영어가 없어 코칭 카드는 만들지 않았습니다.

## "leaving radiative heat transfer as the dominant thermal dissipation pathway"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 인용)
- 맥락: 다른 길이 막혀 하나만 남았다고 결과를 이어 쓸 때(논문·기술 보고서, 격식)
- 한국어: 그 결과 복사 열전달이 주된 방열 경로로 남는다
- 설명: `leave A as B` 는 A 를 B 인 상태로 남기다. 여기서는 앞 문장 전체가 원인이고 쉼표 뒤 `leaving` 이 결과를 받는 분사구문입니다. `, which leaves ...` 로 풀어도 뜻이 같습니다. `dominant` 는 유일하다가 아니라 비중이 가장 크다는 말이라 다른 경로가 조금 있어도 맞는 문장입니다.
- 예문: The API was shut down in March, leaving the nightly export as the only way to get the data.
- 유사어: so radiation becomes the main way heat escapes (구어), making radiation the primary heat-loss mechanism (중립)

## "considerably suppresses convective cooling"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 인용)
- 맥락: 어떤 조건이 현상을 크게 억누른다고 쓸 때(논문·기술 발표, 격식)
- 한국어: 대류 냉각을 상당히 억제한다
- 설명: `suppress` 는 일어나려는 것을 눌러 약하게 만들다. 완전히 없앤다면 `eliminate` 입니다. `considerably` 는 정도가 크다는 부사로, 수치 없이 쓰는 말이라 독자가 "얼마나?"를 물을 자리에서는 숫자를 붙이는 편이 낫습니다.
- 예문: Adding a small delay between retries considerably suppresses the traffic spikes.
- 유사어: greatly reduces (중립, 어디서나), cuts down on ... a lot (구어)
- 반의어: enhances (높이다), promotes (촉진하다)

## "were 0.375, 0.439, and 0.277, respectively"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 인용)
- 맥락: 대상 여럿과 값 여럿을 한 문장에서 순서대로 짝지을 때(논문·보고서, 격식)
- 한국어: 각각 0.375, 0.439, 0.277 이었다
- 설명: 앞에 나온 대상의 순서와 뒤에 나온 값의 순서가 같다는 약속입니다. 문장 끝에 쉼표를 찍고 붙이는 것이 보통이고, 대상과 값의 개수가 맞아야 합니다. 한국어 "각각"과 달리 `each` 의 뜻이 없습니다. 둘 다 3초 걸렸다면 `They took three seconds each` 이고 `respectively` 는 틀립니다. 짝이 네 개를 넘으면 표가 읽기 쉽습니다.
- 예문: The dev and staging builds took 4 and 11 minutes, respectively.
- 유사어: in that order (구어, 순서만 짚음), A was 0.375 and B was 0.439 (풀어 쓰기, 가장 분명)

## "Note that the order is not monotonic"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 독자가 잘못 읽기 쉬운 점을 미리 짚어 줄 때(보고서·코드 주석)
- 한국어: 순서가 한 방향으로 늘거나 줄지 않는다는 점에 유의
- 설명: `Note that + 문장` 은 주의를 돌리는 명령문입니다. `monotonic` 은 계속 오르기만 하거나 내리기만 한다는 수학 용어. 어닐링 온도가 오르면 방사율도 따라 오를 것 같지만 600 °C 에서 가장 높고 900 °C 에서 가장 낮아서 이렇게 적었습니다. 이메일에서 `Note that` 을 자주 쓰면 지시조로 들리니 `Just a heads-up` 정도로 낮추세요.
- 예문: Note that the order is not monotonic, so you can't guess the middle value from the two ends.
- 유사어: It doesn't go up steadily (구어), the trend is non-linear (비슷하지만 다른 말. 직선이 아닐 뿐 계속 오를 수도 있음)
- 반의어: increases steadily (꾸준히 오르다)

## "due to fabrication constraints"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 인용)
- 맥락: 원래 하려던 대로 못 한 이유를 담담하게 밝힐 때(논문·보고서, 격식)
- 한국어: 제작 여건의 한계 때문에
- 설명: `constraint` 는 선택의 폭을 좁히는 조건입니다. `problem` 과 달리 잘못이 있다는 느낌이 없어 한계를 설명하기에 좋습니다. `time constraints`, `budget constraints` 처럼 앞에 명사를 붙이고 대개 복수로 씁니다. `due to` 뒤에는 명사만 옵니다. 문장을 쓰려면 `because` 로 바꾸세요.
- 예문: We tested only two of the five sites due to time constraints.
- 유사어: because we couldn't make them any bigger (구어), owing to manufacturing limitations (더 격식)

## "When scaled to full-size pellicles"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 인용)
- 맥락: 작은 시편이나 시범 운영의 결과가 실제 크기에서도 통할지 말할 때(논문·기획 검토)
- 한국어: 실물 크기의 펠리클로 키우면
- 설명: `When it is scaled to` 에서 주어와 be 동사를 뺀 꼴입니다. 이렇게 줄이려면 생략한 주어가 주절의 주어와 같아야 깔끔합니다. 원문은 주절 주어가 `additional factors` 라 엄밀히는 어긋나지만 논문에서 흔히 봅니다. 내 글에서는 예문처럼 주어를 맞추세요.
- 예문: When scaled to the whole company, the pilot process needs two more reviewers.
- 유사어: once you go full size (구어), at production scale (전치사구, 업무)
- 반의어: at lab scale (실험실 규모에서)

## "uncertainties may arise from factors such as grain boundary scattering"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 인용)
- 맥락: 결과가 틀어질 만한 원인을 미리 열어 둘 때(논문의 한계 절, 격식)
- 한국어: 결정립계 산란 같은 요인에서 불확실성이 생길 수 있다
- 설명: `arise from` 은 어떤 원인에서 생겨나다라는 자동사라 수동태로 쓰지 않습니다(`is arisen` 은 틀린 말). 과거형은 `arose`, 과거분사는 `arisen`. `arouse`(감정을 불러일으키다)와 철자가 비슷하니 조심하세요. `may` 와 `such as` 가 겹쳐 "이것 말고도 있을 수 있다"는 여지를 남깁니다.
- 예문: Delays may arise from factors such as customs checks and bad weather.
- 유사어: stem from (뿌리가 되는 원인을 짚음), come from (구어, 가장 평이)

## "is not a true EUV exposure"
- 레지스터: technical, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 흉내 낸 조건과 실제 조건을 구분할 때(보고·토론, 중립에서 구어)
- 한국어: 진짜 EUV 노광은 아니다
- 설명: 명사 앞의 `true` 는 "이름에 걸맞은, 진짜 의미의"입니다. 가짜라고 깎아내리는 `fake` 와 달리 기준에 못 미친다고만 말합니다. `real` 로 바꿔도 통하지만 `true` 쪽이 정의를 따지는 느낌입니다. `not a true comparison`, `not a true backup` 처럼 응용하세요.
- 예문: Copying the folder to the same disk is not a true backup.
- 유사어: isn't really an EUV exposure (구어), does not constitute an actual EUV exposure (격식)

## "in place of the 13.5 nm source"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 원래 쓸 것 대신 무엇을 넣었다고 밝힐 때(보고서·절차 문서, 중립에서 격식)
- 한국어: 13.5 nm 광원 대신
- 설명: `in place of` 는 그 자리에 들어가 역할을 맡았다는 말입니다. `instead of` 는 둘 중 이쪽을 골랐다는 선택에 무게가 있어서 뒤에 동명사도 자주 오지만(`instead of waiting`) `in place of` 뒤에는 거의 명사가 옵니다. 같은 문장의 `To replicate this condition` 은 조건을 똑같이 재현하려고.
- 예문: We used a recorded response in place of the live server.
- 유사어: instead of (어디서나), as a stand-in for (구어, 임시 대역), in lieu of (법률·공문)

## "Emissivity is derived from the Stefan–Boltzmann relation"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 직접 잰 값이 아니라 식이나 다른 값에서 구했다고 밝힐 때(논문·데이터 설명)
- 한국어: 방사율은 슈테판-볼츠만 관계식에서 구한 값이다
- 설명: `be derived from` 은 계산이나 추론으로 끌어냈다는 말입니다. 잰 값(`measured`)인지 구한 값(`derived`)인지는 믿을 만한 정도가 달라지는 구분이라 보고서에서 꼭 밝힙니다. 데이터 쪽에서는 `a derived column`(계산해 만든 열)처럼 형용사로도 씁니다.
- 예문: The monthly total is derived from the daily logs, not entered by hand.
- 유사어: calculated from (가장 분명), worked out from (구어)
- 반의어: measured directly (직접 재다)

## "mostly read, with limits noted"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 다 하지는 못했고 못 한 데는 적어 두었다고 제목이나 상태란에 쓸 때(업무 보고, 메모체)
- 한국어: 대부분 읽음, 한계는 적어 둠
- 설명: 주어와 be 동사를 뺀 메모체입니다. `with + 명사 + 과거분사` 가 "한계를 적어 둔 상태로"를 맡습니다. 같은 꼴로 `done, with one test skipped`, `approved, with changes requested` 를 만들어 쓰세요. 완료라고만 쓰는 것보다 정직하고 길이는 거의 같습니다.
- 예문: Status: mostly done, with two open questions noted at the bottom.
- 유사어: mostly done, see caveats below (구어), substantially complete, subject to the limitations below (격식)
- 반의어: done in full (빠짐없이 끝남)

## "The summary's claim that the page lacks the full text is wrong"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 다른 자료의 주장을 콕 집어 바로잡을 때(검토·보고, 중립. 사람에게 직접 쓰면 셈)
- 한국어: 그 페이지에 전문이 없다는 요약의 말은 틀렸다
- 설명: `claim that + 문장` 의 `that` 은 동격입니다. 뒤 문장이 주장의 내용이고 빠진 성분이 없습니다. 주어가 길어 동사 `is` 가 멀리 있으니 `The claim ... is wrong` 으로 뼈대를 먼저 잡으세요. `lack` 은 타동사라 `lack of` 로 쓰지 않습니다. `of` 는 명사일 때만(`a lack of time`). `claim` 에는 아직 확인되지 않았다는 기색이 있습니다.
- 예문: The report's claim that the tool lacks an export feature is wrong.
- 유사어: The summary says there's no full text, but there is (구어), the assertion ... is inaccurate (격식, 덜 날카로움)

## "Do not try to get around any bot check or paywall"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 막힌 데를 편법으로 뚫지 말라고 선을 그을 때(업무 지시, 중립)
- 한국어: 봇 확인이나 유료 장벽을 우회하려 하지 마라
- 설명: `get around` 는 규칙이나 장애물을 피해 가다. 꼼수라는 느낌이 날 때가 많습니다. `get around to + 동명사` 는 전혀 다른 말로 "미루던 일을 드디어 하다"입니다(`I finally got around to fixing it`). `paywall` 은 돈을 내야 열리는 벽.
- 예문: If the article is behind a paywall, don't try to get around it; just tell me.
- 유사어: bypass (중립, 기술 문서), circumvent (격식, 법률·보안)
- 반의어: comply with (따르다, 격식)

## "Nothing from this patent is reported"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 못 읽은 자료의 내용은 보고에 넣지 않았다고 밝힐 때(조사·감사 보고, 격식)
- 한국어: 이 특허의 내용은 하나도 싣지 않았다
- 설명: `nothing` 을 주어로 세워 부정을 문장 맨 앞에 둡니다. `We don't report anything from this patent` 보다 짧고 단호합니다. `nothing` 은 단수라 `is` 로 받고 이미 부정이니 `not` 을 또 넣지 않습니다. 이렇게 적어 두면 읽는 사람이 빈칸을 "해당 없음"으로 오해하지 않습니다.
- 예문: The site was down, so nothing from that source is reported here.
- 유사어: I left that patent out entirely (구어), no data from this source are included (격식, 데이터 보고)

## "up to the task"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 조사 요청문(Excillum 글 주소 `are-x-ray-methods-up-to-the-task`)
- 맥락: 사람이나 도구가 그 일을 감당할 만한지 말할 때(기사 제목·회의, 중립에서 구어)
- 한국어: 그 일을 해낼 만한
- 설명: `be up to` 에 `the task` 가 붙어 능력이 일의 요구 수준에 닿는다는 말입니다. 제목처럼 의문문으로 쓰면 "과연 될까?"라는 의심이 살짝 섞입니다. `It's up to you`(네가 정할 일)와 `What are you up to?`(뭐 해?)는 같은 `up to` 라도 뜻이 다릅니다.
- 예문: The old laptop isn't up to the task of running three containers at once.
- 유사어: can handle it (구어, 가장 흔함), capable of doing the job (중립), adequate for the purpose (격식)
- 반의어: not cut out for (적성에 안 맞는, 주로 사람)

## "postponing hybrid bonding"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 요청문(Semiconductor Engineering 기사 주소 `hbm4-sticks-with-microbumps-postponing-hybrid-bonding`)
- 맥락: 계획했던 도입이나 일정을 뒤로 미룬다고 말할 때(기사·일정 공지, 중립)
- 한국어: 하이브리드 본딩 도입을 뒤로 미루며
- 설명: 앞의 `sticks with microbumps`(마이크로범프를 계속 쓴다)에 붙은 분사구문으로, 한쪽을 유지하니 다른 쪽이 밀린다는 관계를 쉼표 하나로 잇습니다. 영어 기사 제목은 지난 일도 현재형으로 씁니다. `postpone` 뒤에는 명사나 동명사가 오고 to 부정사는 오지 않습니다(`postpone releasing`).
- 예문: The team is sticking with the current database, postponing the migration until spring.
- 유사어: push back (구어, 일정), put off (구어, 하기 싫어 미루는 느낌도 있음), defer (격식)
- 반의어: move up (일정을 앞당기다), bring forward (앞당기다, 영국식)
