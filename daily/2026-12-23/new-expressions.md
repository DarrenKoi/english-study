# 2026-12-23 — 새 표현

오늘 배치는 문서 10개와 대화 기록 1개입니다. 문서는 skewnono endpoint 점검 메모와 레시피 FTP 앱 설계 묶음인데, 본문이 한국어라 고를 영어 문장이 없었습니다. 대화 기록은 pm_notes 에서 돌린 자료 조사로, 후면 전력 공급(backside power delivery, BSPDN)의 발열을 다룬 논문과 기사를 읽고 영어로 보고한 내용입니다. 표현은 거의 다 여기서 나왔습니다. 앞쪽 셋은 조사를 맡기거나 방법을 정하기 전에 쓰는 말, 가운데 여덟은 기술 기사와 논문의 문장, 뒤쪽 다섯은 읽은 것과 못 읽은 것을 가르는 보고 문장입니다. 내가 쓴 한글이나 영어, 한국어로 된 답변은 배치에 없어 코칭 카드는 만들지 않았습니다.

## "report exact figures with the sentence they come from"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 조사를 맡기며 숫자마다 근거 문장까지 달라고 할 때(업무 요청, 중립)
- 한국어: 정확한 수치를 그 수치가 나온 문장과 함께 보고해라
- 설명: 여기서 `figures` 는 그림이 아니라 수치입니다. 같은 보고서에 `Figure 2`(그림 2)도 나오니 대문자와 번호로 구분하세요. `the sentence they come from` 은 관계대명사를 빼고 전치사를 끝에 남긴 꼴이고, 격식체로 쓰면 `the sentence from which they come` 입니다. 근거 문장을 함께 받으면 나중에 숫자가 맞는지 바로 대조됩니다.
- 예문: Please report exact figures with the sentence they come from so I can check them against the paper.
- 유사어: quote the source sentence for each number (직접적, 평이), cite the supporting passage for every figure (격식)
- 반의어: give me a ballpark figure (어림수만 달라, 구어)

## "Say plainly when something is not stated"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 요청문
- 맥락: 자료에 없는 것은 없다고 말해 달라고 미리 못 박을 때(조사·검토 요청)
- 한국어: 적혀 있지 않은 것은 그렇다고 분명히 말해라
- 설명: `plainly` 는 돌려 말하지 않고 꾸밈없이. `clearly` 가 알아듣기 쉬운 정도를 말한다면 `plainly` 는 숨기거나 얼버무리지 않는 태도 쪽입니다. `state` 는 문서가 글로 명시한다는 동사라 자료 얘기에서는 `written` 보다 자연스럽습니다.
- 예문: Say plainly when something is not stated in the contract instead of guessing what they meant.
- 유사어: be upfront about what's missing (구어), state explicitly where information is absent (격식)
- 반의어: gloss over the gaps (빠진 데를 얼버무리고 넘어가다)

## "before you settle on an approach"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(claude-platform docs)
- 맥락: 방법을 확정하기 전에 먼저 할 일을 일러 줄 때(회의·리뷰, 구어에서 중립)
- 한국어: 방법을 하나로 정하기 전에
- 설명: `settle on` 은 여러 후보를 저울질한 끝에 하나로 정하다. `decide on` 보다 고민하다가 자리를 잡았다는 느낌이 납니다. 전치사가 바뀌면 뜻도 바뀝니다. `settle for` 는 성에 안 차지만 그걸로 만족하다, `settle in` 은 새 환경에 적응하다.
- 예문: Let's run a quick test on real data before we settle on an approach.
- 유사어: before you commit to a design (되돌리기 어렵다는 느낌), before you pick one (아주 평이), prior to selecting an approach (격식)
- 반의어: keep your options open (정하지 않고 열어 두다)

## "This configuration necessitates an ultra-thin silicon substrate"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고(arXiv 2508.02284 인용)
- 맥락: 구조나 조건 때문에 무엇이 꼭 있어야 한다고 쓸 때(논문·기술 보고서, 격식)
- 한국어: 이 구성에서는 초박형 실리콘 기판이 꼭 필요하다
- 설명: `necessitate` 는 상황이 주어가 되어 무엇을 불가피하게 만든다는 격식 동사입니다. 사람을 주어로 쓰지 않습니다(`I necessitate` 는 틀린 말). 목적어는 명사나 동명사이고 to 부정사는 오지 않습니다(`necessitates redesigning`). 말로 할 때는 `need` 나 `mean` 이면 됩니다.
- 예문: The new layout necessitates a second round of thermal testing.
- 유사어: requires (중립, 어디서나), calls for (조금 부드러움), means we need (구어)
- 반의어: removes the need for (필요를 없애다)

## "requires thinning the substrate to about 1 µm"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(IEEE Spectrum, James Myers 글 인용)
- 맥락: 공정이나 작업에 어떤 단계가 반드시 들어간다고 설명할 때(기술 기사·발표)
- 한국어: 기판을 약 1 µm 까지 얇게 깎아야 한다
- 설명: `require + 동명사` 로 필요한 작업을 바로 목적어로 받았습니다. `thin` 은 여기서 얇게 만들다라는 동사이고 `to about 1 µm` 의 `to` 는 도달한 두께입니다. `by 1 µm` 라면 1 µm 만큼 깎는다는 말이 되니 전치사를 조심하세요. 사람을 넣을 때는 `require us to thin` 으로 바꿉니다.
- 예문: Stacking the dies requires thinning each wafer to about 50 µm first.
- 유사어: involves thinning (과정에 포함된다, 덜 강함), means grinding the wafer down to (구어, 연삭 공정)
- 반의어: leaves the substrate at full thickness (두께를 그대로 두다)

## "can raise hot-spot temperatures by as much as 14 °C"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(IEEE Spectrum, James Myers 글 인용)
- 맥락: 변화 폭의 최댓값을 강조해 말할 때(기술 기사·보고, 중립)
- 한국어: 핫스폿 온도를 최대 14 °C 까지 높일 수 있다
- 설명: `by` 가 차이의 폭을, `as much as` 가 "많게는 그만큼이나"를 맡습니다. `by` 를 빼고 `raise temperatures to 14 °C` 라고 하면 14도가 된다는 엉뚱한 말이 됩니다. 같은 수치를 논문은 `up to 14 °C higher than comparable FSPDN designs` 라고 비교급으로 적었습니다. `up to` 는 담담하고 `as much as` 는 크다는 놀라움이 살짝 섞입니다.
- 예문: Turning on debug logging can raise response times by as much as 200 milliseconds.
- 유사어: by up to 14 °C (담담한 상한), by a maximum of 14 °C (격식, 규격서)
- 반의어: by as little as (적게는 ~만큼만), by at least (적어도 ~만큼)

## "can be as thick as 750 micrometers"
- 레지스터: technical, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 보고(IEEE Spectrum, James Myers 글 인용)
- 맥락: 크기나 양이 어느 정도까지 가는지 실감 나게 말할 때(설명·발표)
- 한국어: 두께가 750 마이크로미터에 이르기도 한다
- 설명: `as + 형용사 + as + 숫자` 는 비교가 아니라 "무려 ~까지"입니다. 형용사만 바꾸면 길이, 무게, 시간에 다 통합니다(`as long as three weeks`, `as heavy as 40 kg`). 원문은 바로 앞의 1 µm 와 맞세우려고 이 틀을 썼습니다.
- 예문: The queue can be as long as two hours on Monday mornings.
- 유사어: up to 750 micrometers thick (중립, 가장 흔함), reaches a thickness of 750 micrometers (격식)
- 반의어: as thin as 5 micrometers (얇게는 5 마이크로미터까지)

## "consistently shows higher peak temperatures than FSPDN under realistic conditions"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고(arXiv 2508.02284 인용)
- 맥락: 여러 조건에서 같은 결과가 되풀이됐다고 쓸 때(논문 결과 절, 격식)
- 한국어: 현실적인 조건에서 FSPDN 보다 최고 온도가 일관되게 높다
- 설명: `consistently` 는 잴 때마다 빠짐없이 같은 방향이라는 말입니다. 끊임없이라는 `constantly`, 쉬지 않고 이어진다는 `continuously` 와 헷갈리기 쉽습니다. `under … conditions` 는 전치사가 `in` 이 아니라 `under` 로 굳었습니다. `peak temperature` 는 가장 뜨거운 지점의 온도이고 평균은 `average temperature`.
- 예문: The new parser consistently shows lower memory use than the old one under realistic workloads.
- 유사어: always runs hotter than (구어), exhibits systematically higher temperatures than (더 격식)
- 반의어: shows no clear trend (뚜렷한 경향이 없다), under idealized conditions (이상적으로 가정한 조건에서)

## "may introduce new thermal problems even as it solves old ones"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes 892ca8a9 조사 보고(IEEE Spectrum, James Myers 글 인용)
- 맥락: 해결책이 다른 문제를 함께 들여온다고 짚을 때(기술 검토·발표)
- 한국어: 예전 문제를 풀면서 동시에 새로운 발열 문제를 들여올 수도 있다
- 설명: `even as` 는 두 일이 같은 순간에 벌어지는데 방향이 엇갈린다는 접속사입니다. 비록이라는 `even though`, 설령이라는 `even if` 와 다릅니다. `introduce` 는 문제나 버그를 새로 들여온다는 뜻으로 코드 리뷰에서도 매일 씁니다(`introduce a regression`). `ones` 는 `problems` 를 받아 `new` 와 `old` 만 맞섭니다.
- 예문: The cache may introduce new consistency bugs even as it solves the latency problem.
- 유사어: while solving old ones (중립, 대비가 약함), trades one problem for another (구어, 문제를 맞바꾸다)
- 반의어: solves the problem without side effects (부작용 없이 해결하다)

## "Design and technology tweaks … can improve the situation"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(IEEE Spectrum, James Myers 글 인용)
- 맥락: 큰 변경 없이 조금 손봐서 나아진다고 말할 때(회의·기사, 구어에 가까움)
- 한국어: 설계와 공정을 조금씩 손보면 사정이 나아질 수 있다
- 설명: `tweak` 은 원래 살짝 비틀다라는 말이고, 작은 조정을 뜻하는 명사와 동사로 다 씁니다. 원문은 가운데에 줄표로 예를 끼웠습니다(`—such as increasing the density of the metal on the backside—`). `improve the situation` 은 나아지지만 다 풀리지는 않는다는 여지를 남깁니다. 해결된다고 하려면 `fix` 나 `resolve`.
- 예문: A few tweaks to the query plan can improve the situation until we redesign the schema.
- 유사어: minor adjustments can help (중립), incremental refinements may alleviate the problem (격식)
- 반의어: make matters worse (사정을 더 나쁘게 하다), a complete overhaul (전면 개편)

## "It is still unclear how backside technologies will affect heat management"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고(IEEE Spectrum, James Myers 글 인용)
- 맥락: 아직 결론이 나지 않았다고 밝힐 때(보고서·기사의 한계 서술)
- 한국어: 후면 기술이 열 관리에 어떤 영향을 줄지는 아직 분명하지 않다
- 설명: `it` 은 자리만 채운 주어이고 진짜 주어는 `how` 절입니다. 의문사절 안은 평서문 어순이라 `how will backside technologies affect` 로 뒤집지 않습니다. `I don't know` 는 내가 모르는 것이고 `it is unclear` 는 알려진 답이 없다는 말이라 보고서에 어울립니다.
- 예문: It is still unclear how the new pricing will affect our cloud bill.
- 유사어: it remains to be seen how (격식, 두고 봐야 안다), the jury is still out on (구어 관용구), we don't know yet how (평이)
- 반의어: it is well established that (이미 정설이다)

## "may carry numbers that the text extraction did not capture"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 내가 못 본 곳에 정보가 있을 수 있다고 한계를 밝힐 때(조사 보고, 격식)
- 한국어: 텍스트 추출로는 잡지 못한 수치가 들어 있을 수도 있다
- 설명: 원문 주어는 `Figures 3 and 4` 입니다. `carry` 는 그림이나 글이 정보를 싣고 있다는 말이고 `contain` 보다 조금 가볍습니다. `capture` 는 도구가 놓치지 않고 담아내다. 사람이 `I missed` 라고 하는 대신 도구를 주어로 세워 왜 빠졌는지까지 말했습니다. "없다"와 "내가 못 봤다"를 구분하는 문장입니다.
- 예문: The scanned appendix may carry dates that the text search did not capture.
- 유사어: there may be numbers in the figures I couldn't see (구어), may contain data not reflected in the extracted text (격식)
- 반의어: the extracted text is complete (추출본에 빠진 것이 없다)

## "These values are presumably in Figure 2, which I could not read"
- 레지스터: professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 근거는 있지만 확인하지 못한 추정임을 표시할 때(보고서, 약간 격식)
- 한국어: 이 값들은 아마 그림 2에 있을 텐데 그 그림은 읽지 못했다
- 설명: `presumably` 는 정황상 그럴 것이라는 추정입니다. `probably` 는 단순히 확률이 높다는 말이고 `supposedly` 는 다들 그렇다는데 나는 미덥지 않다는 기색이 섞입니다. 뒤의 `, which I could not read` 가 왜 추정에 그쳤는지를 밝힙니다. 추정과 이유를 한 문장에 묶는 틀로 외워 두면 좋습니다.
- 예문: The limit is presumably set in the vendor's config file, which I could not open.
- 유사어: most likely (중립), I'd guess (구어), it can be inferred that (격식)
- 반의어: as stated in Figure 2 (그림 2에 적힌 대로, 확인된 사실)

## "the two figures come from different sources and should not be merged"
- 레지스터: professional, technical
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 비슷해 보이는 숫자를 하나로 합치지 말라고 주의를 줄 때(데이터 검토·보고서 각주)
- 한국어: 두 수치는 출처가 다르니 하나로 합치면 안 된다
- 설명: `merge` 는 브랜치뿐 아니라 숫자나 기록을 하나로 합칠 때도 씁니다. 여기서는 두 14 °C 를 같은 근거로 묶지 말라는 주의입니다. `should not be merged` 는 누가 합치는지를 빼서 규칙처럼 들리는 수동태. 노트에 있는 `conflate A with B` 는 다른 것을 같은 것으로 착각한다는 말이라 비난이 섞이고 `merge` 는 중립입니다.
- 예문: The survey and the server logs count users differently, so the two totals should not be merged.
- 유사어: should be kept separate (중립), don't lump them together (구어), must not be treated as a single data point (격식)
- 반의어: can be combined (합쳐도 된다), are directly comparable (바로 비교된다)

## "These are inputs to the simulation"
- 레지스터: technical, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 숫자가 결과가 아니라 가정으로 넣은 값임을 밝힐 때(논문 검토·데이터 설명)
- 한국어: 이 값들은 시뮬레이션에 넣은 입력값이다
- 설명: `input` 은 전치사 `to` 와 짝을 이룹니다(`an input to the model`). 원문은 바로 뒤에 `They are not measured results.` 를 붙여 입력과 측정 결과를 갈랐습니다. 표에 실린 열전도도를 실측값으로 잘못 옮기는 일을 막는 문장이지요. `result` 를 꾸미는 과거분사 `measured` 와 `simulated` 를 짝으로 기억하세요.
- 예문: These are inputs to the simulation, so don't quote them as test results.
- 유사어: assumed values (가정한 값, 짧음), parameters fed into the model (구어에 가까움), boundary conditions (경계 조건, 전문 용어)
- 반의어: measured results (실측 결과), outputs of the simulation (시뮬레이션이 내놓은 값)

## "repeated here in brief"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes 892ca8a9 조사 보고
- 맥락: 이미 보낸 내용을 짧게 다시 적는다고 알릴 때(메일·메신저 후속 글)
- 한국어: 여기에 짧게 다시 적는다
- 설명: 앞에 `it is` 가 빠진 메모체입니다. 원문은 `full report sent in earlier handback attempts; repeated here in brief` 로, 전문은 이미 보냈고 이건 줄인 판이라는 안내입니다. `in brief` 는 분량을 줄였다는 말이고 `in short` 는 한마디로 하면이라며 결론을 꺼내는 말입니다.
- 예문: The full notes went out on Monday; the action items are repeated here in brief.
- 유사어: here's the short version (구어), summarized below (중립, 메일), to recap (말로 되짚을 때)
- 반의어: in full (전문 그대로), at length (길게)
