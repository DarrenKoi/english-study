# 2026-12-12 — 새 표현

오늘 배치는 pm_notes 대화 한 개와 거기서 갈라진 하위 에이전트 대화 두 개입니다. 직접 쓴 말은 파인튜닝과 RAG 질문, SEM 시각 지시 학습 조사 요청 두 건이고 둘 다 한국어입니다. 영어는 논문 페이지를 읽어 오라는 하위 에이전트 프롬프트와 그 보고서, 대화에 실려 온 Herdr 스킬 문서에서 골랐습니다. 보고서 쪽은 "읽은 것과 못 읽은 것을 가르는 말"이 많아 조사 결과를 영어로 전할 때 그대로 쓸 만합니다.

## "Report only what you can read on them."
- 레지스터: professional, technical
- 출처: transcript:pm-notes [agent-prompt] (논문 페이지 조사 요청)
- 맥락: 조사를 맡기면서 짐작을 섞지 말라고 범위를 그을 때(지시문·업무 메일, 중간 격식)
- 한국어: 그 페이지에서 실제로 읽은 것만 보고해라.
- 설명: `only` 가 목적어 `what you can read` 바로 앞에 붙어 "읽은 것 말고는 안 된다"로 좁힙니다. `what` 관계절이 명사 자리를 통째로 차지하고, `on them` 은 앞 문장의 pages 를 받습니다.
- 예문: Report only what you can read on the vendor's pricing page, and leave the rest blank.
- 유사어: stick to what the page says (회화체, 조금 느슨), limit your report to verifiable facts (문어체, 더 격식), don't fill in the gaps (구어, 금지 쪽에서 말함)
- 반의어: make an educated guess (근거로 추정해라), extrapolate (자료 밖으로 넓혀 추론하다)

## "exactly as printed"
- 레지스터: professional
- 출처: transcript:pm-notes [agent-prompt] (author affiliations exactly as printed)
- 맥락: 이름·소속·문구를 손대지 말고 원문 표기대로 옮기라고 할 때(조사 지시·교정, 격식)
- 한국어: 인쇄된(적힌) 그대로
- 설명: `as + 과거분사` 는 `as it is printed` 를 줄인 꼴입니다. `as written`, `as shown`, `as agreed` 가 같은 틀이고, `exactly` 가 "한 글자도 바꾸지 말고"를 더합니다.
- 예문: Please copy the model number exactly as printed on the label, including the hyphens.
- 유사어: verbatim (한 단어, 문어·학술), word for word (회화체), as written (가장 평범)
- 반의어: paraphrased (풀어서 옮긴), roughly (대충)

## "whether Samsung appears and in what role"
- 레지스터: professional
- 출처: transcript:pm-notes [agent-prompt]
- 맥락: 누가 관여했는지와 관여 방식을 한꺼번에 물을 때(조사 요청·보고, 격식)
- 한국어: 삼성이 나오는지, 나온다면 어떤 역할로 나오는지
- 설명: `whether ~ and in what role` 로 간접의문문 둘을 이었습니다. 뒤쪽은 `in what role (it appears)` 에서 반복되는 부분을 지운 꼴입니다. 전치사를 의문사 앞에 둔 `in what role` 은 글말이고, 말로는 `what role it plays` 가 편합니다.
- 예문: Check whether the vendor is named in the contract and in what role.
- 유사어: in what capacity (더 격식, 직책·자격), how they are involved (회화체), what part they played (구어, 지난 일)

## "headline numbers on the SEM dataset"
- 레지스터: professional, technical
- 출처: transcript:pm-notes [agent-prompt]
- 맥락: 논문·보고서에서 맨 앞에 내세우는 대표 수치만 달라고 할 때(리뷰·보고, 중간 격식)
- 한국어: (그 데이터셋의) 대표 수치
- 설명: 신문 headline 처럼 맨 위에 걸리는 숫자입니다. 세부 표 전체가 아니라 저자가 요약에 쓰는 한두 개를 가리킵니다. 같은 보고서의 `Headline detection (Table 1 ...)` 처럼 형용사 자리에도 옵니다.
- 예문: The headline numbers look strong, but the test set has only 58 defect images.
- 유사어: top-line results (경영·재무 말투), key figures (중립), the main result (가장 평범)
- 반의어: the fine print (작은 글씨로 묻힌 조건), per-category breakdown (세부 분해)

## "should be checked against the paper if they matter"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (Facts marked [summary] ...)
- 맥락: 2차 출처에서 온 수치를 넘기면서 원문 대조가 남았다고 단서를 달 때(보고서·리뷰, 격식)
- 한국어: 중요한 수치라면 논문과 대조해 봐야 한다.
- 설명: `check A against B` 는 A 를 기준 B 에 대어 맞는지 본다는 뜻입니다. `against` 뒤가 기준입니다. 수동태라 누가 확인할지는 비워 두었고, 끝의 `if they matter` 가 "전부 다 할 필요는 없다"로 부담을 덜어 줍니다.
- 예문: These totals came from a screenshot, so they should be checked against the ledger before we publish.
- 유사어: verify against the source (더 격식), double-check with the original (회화체), cross-check (짧게, 두 출처를 서로 대조)
- 반의어: take at face value (적힌 대로 믿다)

## "not stated in the text I read"
- 레지스터: professional, technical
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (여러 항목에서 반복)
- 맥락: "없다"가 아닌 "내가 읽은 범위에는 없다"로 한정해서 보고할 때(조사 보고·감사, 격식)
- 한국어: 제가 읽은 본문에는 적혀 있지 않습니다.
- 설명: `the text I read` 는 관계대명사 that 이 빠진 관계절입니다. 이 꼬리 덕분에 주장 범위가 "논문 전체"에서 "내가 본 부분"으로 줄어듭니다. 잘린 페이지를 읽었을 때 정직한 말투입니다.
- 예문: The batch size is not stated in the section I read, so it may be in the appendix.
- 유사어: I didn't see it mentioned (회화체), not specified (짧은 표기, 범위 한정 없음), no mention of X in what I reviewed (문어체)
- 반의어: stated explicitly (명시돼 있다), spelled out (풀어서 적혀 있다)

## "The page does not map authors to affiliations."
- 레지스터: technical, professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (IADGPT 항목)
- 맥락: 두 목록은 있는데 누가 어디 소속인지 짝이 안 지어져 있다고 말할 때(자료 검토·데이터 설명)
- 한국어: 그 페이지에는 저자와 소속을 짝지어 놓은 표시가 없다.
- 설명: `map A to B` 는 A 의 각 항목을 B 의 항목에 대응시킨다는 뜻입니다. 코드의 mapping 과 같은 그림이고, 사람·부서·비용 같은 일상 대상에도 그대로 씁니다.
- 예문: The spreadsheet lists the tasks and the owners, but it doesn't map tasks to owners.
- 유사어: doesn't say who belongs where (회화체), doesn't link A to B (중립), no A-to-B correspondence is given (문어체)

## "which I could not confirm verbatim"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (LogicQA 항목)
- 맥락: 요약에서 본 내용을 전하되 원문 문장으로는 확인 못 했다고 덧붙일 때(보고서, 격식)
- 한국어: 그 부분은 원문 그대로는 확인하지 못했습니다.
- 설명: 쉼표 뒤 `which` 가 앞 절 전체를 받는 계속적 용법입니다. `verbatim` 은 여기서 부사로 "원문 글자 그대로"입니다. 형용사로도 써서 `verbatim text`, `a verbatim quote` 가 됩니다.
- 예문: The summary says the data came from a global chipmaker, which I could not confirm verbatim.
- 유사어: which I couldn't find in the actual text (회화체), unverified against the original (짧은 문어 표기), word for word (verbatim 의 쉬운 말)
- 반의어: quoted directly (직접 인용한), confirmed in the source (원문에서 확인한)

## "Sending the same URL again would fail the same way."
- 레지스터: technical, conversational
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (PDF 를 못 읽은 항목)
- 맥락: 같은 시도를 되풀이해 봐야 소용없다고 미리 막을 때(장애 보고·코드 리뷰, 중간 격식)
- 한국어: 같은 URL 을 다시 보내도 똑같이 실패합니다.
- 설명: 동명사구 `Sending the same URL again` 이 주어이면서 "만약 다시 보낸다면"이라는 조건을 품습니다. 그래서 동사가 `would fail` 입니다. `the same way` 는 전치사 없이 부사로 쓰입니다.
- 예문: Restarting the job would fail the same way, because the input file is still corrupt.
- 유사어: a retry won't help (짧은 구어), you'd hit the same error (회화체), retrying is unlikely to succeed (문어, 덜 단정)
- 반의어: a retry should go through (다시 하면 될 거다)

## "the gain is maintained but gives no numbers"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (the page says the gain is maintained but gives no numbers)
- 맥락: 자료가 주장만 하고 수치를 안 댄 점을 짚을 때(논문·보고서 리뷰, 격식)
- 한국어: 향상이 유지된다고 하면서 수치는 주지 않는다.
- 설명: 주어 `the page` 에 동사 둘(`says`, `gives`)이 `but` 으로 묶였습니다. 주장과 근거 부재를 한 문장에 나란히 놓는 리뷰 말투입니다. `gain` 은 성능 향상분을 세는 명사이고 `a 5-point gain` 처럼 씁니다.
- 예문: The release notes say startup is faster but give no numbers.
- 유사어: claims X without figures (더 비판적), doesn't back it up with data (회화체), offers no quantitative evidence (학술 문어)
- 반의어: backs it up with numbers (수치로 뒷받침한다)

## "paraphrased here, not quoted"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (the Korean POSTECH pages are paraphrased here, not quoted)
- 맥락: 옮긴 내용이 원문 인용이 아닌 풀어 쓴 것임을 밝힐 때(보고서·번역 메모, 격식)
- 한국어: 여기서는 인용이 아니라 풀어서 옮겼다.
- 설명: `A, not B` 로 두 과거분사를 맞세웠습니다. 번역해서 전할 때는 원문 인용이 될 수 없으니 이 한마디를 붙여 두면 뒤탈이 없습니다.
- 예문: The customer's complaint is paraphrased here, not quoted, because the original email was in Korean.
- 유사어: in my own words (회화체), summarized rather than quoted (문어체), loosely translated (번역일 때)
- 반의어: quoted verbatim (글자 그대로 인용한)

## "in contrast to AnomalyGPT"
- 레지스터: professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (it does "full-parameter training", in contrast to AnomalyGPT)
- 맥락: 두 방법의 차이를 글에서 맞세울 때(논문·설계 문서, 격식)
- 한국어: AnomalyGPT 와 달리
- 설명: 쉼표 뒤에 붙여 앞 절 내용과 반대편 사례를 댑니다. 문두에도 옵니다(`In contrast to X, Y ...`). `by contrast` 는 뒤에 명사 없이 혼자 쓰는 접속 부사라 구분해야 합니다.
- 예문: The new parser streams the file, in contrast to the old one, which loaded everything into memory.
- 유사어: unlike X (가장 평범, 말·글 모두), as opposed to X (대비를 더 세게), whereas X ... (절을 이끄는 접속사)
- 반의어: in line with X (X 와 같은 방향으로), like X (X 처럼)

## "for context"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes [assistant] 하위 에이전트 보고 (MVTec LOCO AD (Table 1, for context))
- 맥락: 본론은 아니지만 비교 기준으로 참고하라고 수치·사실을 곁들일 때(보고·메신저, 격식 무관)
- 한국어: 참고로, 배경 삼아
- 설명: 요청받은 항목 밖의 정보를 붙이면서 "이건 판단에 쓰라고 주는 배경"이라고 표시합니다. 문두에 `For context,` 로 시작하는 쓰임이 슬랙이나 메일에 흔합니다.
- 예문: For context, last quarter's error rate was about 2%, so 5% is a big jump.
- 유사어: for reference (수치·자료를 붙일 때), as background (조금 더 격식), FYI (메신저, 가장 가벼움)

## "Report only actionable findings."
- 레지스터: professional, technical
- 출처: transcript:pm-notes [user] 스킬 본문 (Herdr: Review the current diff and report only actionable findings.)
- 맥락: 리뷰를 맡기면서 고칠 수 있는 지적만 달라고 할 때(코드 리뷰 요청, 중간 격식)
- 한국어: 조치할 수 있는 지적만 보고해라.
- 설명: `actionable` 은 "받은 사람이 바로 손쓸 수 있는"입니다. 취향 지적이나 막연한 인상을 빼 달라는 뜻이 한 단어에 들어 있습니다. `findings` 는 감사·리뷰 결과를 세는 명사로 보통 복수로 씁니다.
- 예문: Review the migration script and report only actionable findings, not style preferences.
- 유사어: things we can actually fix (회화체), concrete issues (중립), no nitpicks (구어, 반대쪽에서 말함)
- 반의어: nitpicks (사소한 트집), general impressions (막연한 인상)
