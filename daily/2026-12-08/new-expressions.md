# 2026-12-08 — 새 표현

출처는 세 갈래입니다. pm_notes 대화(ARC TF 장표의 요약 문구·KPI 장표 손질)의 짧은 영어 진행 보고, auto_recipe_creator 서브에이전트에게 보낸 가격 조사 지시문과 커밋 메시지, 그리고 skewnono 데이터 계약 문서 속 기술 용어입니다. 장표 레이아웃 보고("넘친다·밀려난다")와 조사 지시("추측 말고 인용") 영어가 중심입니다.

## "a conclusion, not a table of contents"
- 레지스터: professional
- 출처: transcript:pm_notes [assistant]
- 맥락: 보고서·장표의 요약 줄을 어떻게 써야 하는지 원칙을 말할 때(문서 리뷰·격식)
- 한국어: 목차가 아니라 결론
- 설명: 원문은 "summary line should be a conclusion, not a table of contents". `A, not B` 구조로 무엇이어야 하는지와 무엇이면 안 되는지를 한 번에 대비합니다. 요약 문구가 "이 장에 뭐가 있다"만 말하면 목차고, "그래서 무엇이다"를 말해야 결론입니다.
- 예문: Your executive summary should be a conclusion, not a table of contents, so lead with what we decided.
- 유사어: lead with the takeaway (구어, 결론부터 말하라), bottom line up front / BLUF (보고 문화 용어, 군·컨설팅에서 유래)
- 반의어: a list of topics (주제 나열)

## "This applies beyond one doc"
- 레지스터: professional, conversational
- 출처: transcript:pm_notes [assistant]
- 맥락: 한 번 고친 규칙이 다른 곳에도 해당돼서 공통 지침으로 올리자고 할 때(작업 보고)
- 한국어: 이건 문서 하나에만 해당하는 게 아니다
- 설명: 원문은 "This applies beyond one doc (...), so add it to the style guide." `apply beyond X` 는 "X 범위를 넘어 적용된다". 개별 수정이 일반 규칙이 되는 순간을 짚는 말이라, 뒤에 `so` 로 조치를 붙이는 흐름이 자연스럽습니다.
- 예문: This applies beyond the login page, so let's move the validation into the shared form component.
- 유사어: this isn't specific to X (구어), this generalizes to (기술·격식)
- 반의어: this is a one-off (이번 한 번뿐)

## "changed nothing else"
- 레지스터: technical
- 출처: transcript:pm_notes [assistant]
- 맥락: 재생성·리빌드 뒤 의도한 곳 말고는 안 바뀌었는지 확인할 때(개발 보고)
- 한국어: 다른 건 아무것도 바꾸지 않았다
- 설명: 원문은 "Check that rebuilding team and exec changed nothing else." 동명사 주어(`rebuilding ...`)가 `changed` 의 주어입니다. 이어서 결과를 "Each deck changed only on that line." 으로 보고했습니다. 확인 계획(`changed nothing else`)과 확인 결과(`changed only on that line`)가 짝을 이룹니다.
- 예문: I diffed the output to confirm the refactor changed nothing else.
- 유사어: had no side effects (기술, 더 일반적), left everything else untouched (서술체)

## "stay as reported"
- 레지스터: professional
- 출처: transcript:pm_notes [assistant]
- 맥락: 이미 보고·제출한 버전을 건드리지 않고 그대로 둔다고 밝힐 때(문서 관리·격식)
- 한국어: 보고한 그대로 남는다
- 설명: 원문은 "rev1 is not rebuilt from the script, so other slides stay as reported." `as reported` 는 "보고된 상태 그대로". `as submitted`, `as approved` 처럼 `as + 과거분사` 로 "~된 그 상태" 를 짧게 표현합니다.
- 예문: We only fixed the typo, so the figures stay as reported to the board last week.
- 유사어: remain as submitted (더 격식), stay untouched (구어)
- 반의어: get revised (수정된다)

## "overstated"
- 레지스터: professional
- 출처: transcript:pm_notes [assistant]
- 맥락: 효과·성과를 실제보다 부풀려 쓴 문장을 고칠 때(리뷰·보고서)
- 한국어: 과장된
- 설명: 원문은 "Fixing one overstated effect line in the md (90% of requests ≠ 90% time cut)". 의뢰의 90% 를 자동화해도 시간이 90% 줄진 않으니 그 줄이 과장이라는 지적입니다. `overstate` 는 거짓말보다 약하고, 근거 대비 주장이 크다는 뉘앙스입니다.
- 예문: The deck overstated the savings, since automating 90% of requests doesn't cut 90% of the hours.
- 유사어: inflated (수치에 많이 씀, 부정적), a stretch (구어, 무리한 주장)
- 반의어: understated (축소된), conservative (보수적으로 잡은)

## "slightly overflows at the bottom"
- 레지스터: technical, conversational
- 출처: transcript:pm_notes [assistant]
- 맥락: 장표·UI 에서 글자나 표가 칸을 넘칠 때(레이아웃 보고)
- 한국어: 아래쪽이 조금 넘친다
- 설명: 원문은 "The right panel slightly overflows at the bottom. Shrinking the text a little." 자동사 `overflow` 를 그대로 씁니다. 다음 문장은 주어 없이 현재분사로 시작해 "지금 하는 조치"를 알리는 진행 보고 말투입니다.
- 예문: The last cell slightly overflows at the bottom, so I'll drop the font to 12pt.
- 유사어: spill over (구어), get clipped (넘친 부분이 잘려 안 보일 때)

## "runs past the bottom of"
- 레지스터: technical, conversational
- 출처: transcript:pm_notes [assistant]
- 맥락: 표·본문이 정해진 영역의 끝선을 넘어갈 때(레이아웃)
- 한국어: ~의 아래 끝선을 넘어가다
- 설명: 원문은 "The table already runs past the bottom of the body area, and the new footnote is pushed off the slide." `run past` 는 "~을 지나쳐 계속 이어지다". `already` 로 새 변경 전부터 있던 문제임을 알립니다.
- 예문: The chart legend runs past the bottom of the card on small screens.
- 유사어: extends beyond (격식), goes off the edge (구어)

## "pushed off the slide"
- 레지스터: technical, conversational
- 출처: transcript:pm_notes [assistant]
- 맥락: 다른 요소에 밀려 화면·장표 밖으로 나간 요소를 설명할 때
- 한국어: 장표 밖으로 밀려났다
- 설명: 같은 문장의 후반부입니다. 수동태 `is pushed off` 로 각주가 스스로 나간 게 아니라 표에 밀렸다는 인과를 담습니다. `off` 는 "표면·영역에서 벗어나"를 뜻합니다.
- 예문: Adding the third row pushed the caption off the page.
- 유사어: bumped off (구어), displaced (격식)

## "traces back to a specific deliverable"
- 레지스터: professional
- 출처: transcript:pm_notes [assistant]
- 맥락: 지표·숫자마다 근거가 되는 산출물이 있다고 설명할 때(계획·KPI 문서)
- 한국어: 각각 구체적인 산출물로 거슬러 올라간다
- 설명: 원문은 "Progress is measured by completed milestones, so each percentage traces back to a specific deliverable." 앞 절이 측정 방식(수동태 `is measured by`), 뒤 절이 그 결과를 말합니다. `trace back to` 는 "근원을 추적하면 ~에 닿는다". 감사·품질 문서에서 추적 가능성(traceability)을 말할 때 자주 씁니다.
- 예문: Every number in the forecast traces back to a signed contract.
- 유사어: is backed by (구어, 근거가 있다), maps to (기술, 1:1 대응)
- 반의어: is pulled out of thin air (근거 없이 지어낸)

## "before drafting"
- 레지스터: professional
- 출처: transcript:pm_notes [assistant]
- 맥락: 글을 쓰기 전에 자료부터 읽는다고 진행 상황을 알릴 때(업무 보고)
- 한국어: 초안을 쓰기 전에
- 설명: 원문은 "Reading the existing ARC TF material ... before drafting." 함께 나온 "checking the BP사 review conclusion first so the 2026 review is accurate" 도 같은 구조입니다. 무엇을 먼저 하고 왜 그런지(`so ... is accurate`)를 한 줄에 담습니다.
- 예문: I'm going through last quarter's notes before drafting the proposal.
- 유사어: before writing it up (구어), prior to drafting (격식)

## "quoting the page where possible"
- 레지스터: professional, technical
- 출처: transcript:auto_recipe_creator [agent-prompt]
- 맥락: 조사를 맡기며 근거를 원문 인용으로 달라고 할 때(지시문·격식)
- 한국어: 가능한 곳은 페이지를 인용해서
- 설명: 원문은 "Fetch https://huggingface.co/pricing and report, quoting the page where possible". 분사구문 `quoting ...` 이 보고 방식을 덧붙이고, `where possible` 은 "가능한 경우에"를 두 단어로 줄인 격식 표현입니다.
- 예문: Summarize the policy changes, quoting the handbook where possible.
- 유사어: citing the source (격식), with direct quotes (구어)

## "answer precisely"
- 레지스터: professional
- 출처: transcript:auto_recipe_creator [agent-prompt]
- 맥락: 대략적인 답이 아닌 정확한 답을 요구할 때(지시·질문)
- 한국어: 정확하게 답하라
- 설명: 원문은 "Fetch ... and answer precisely, quoting the page where possible". 끝에 "If the page does not state something, say 'not stated' rather than guessing." 이 붙어 정확성의 기준을 정의합니다. `precisely` 는 `exactly` 보다 문어적이고 세부까지 맞추라는 뉘앙스입니다.
- 예문: Please answer precisely: which version introduced the change?
- 유사어: be specific (구어), give an exact answer (평이)
- 반의어: give a ballpark (어림 답)

## "markup over the provider's price"
- 레지스터: professional
- 출처: transcript:auto_recipe_creator [agent-prompt]
- 맥락: 중개 업체가 원가에 웃돈을 얹는지 물을 때(가격·계약)
- 한국어: 공급자 가격에 붙이는 웃돈
- 설명: 원문은 "Is there any markup by Hugging Face over the provider's price when routed by HF?" `markup` 은 원가 대비 얹는 마진. `markup over X` 로 기준 가격을 밝힙니다. 동사로는 `mark up the price` 입니다.
- 예문: The reseller adds a 10% markup over the list price.
- 유사어: margin (판매 측 관점), surcharge (추가 요금, 수수료 느낌)
- 반의어: discount (할인), at cost (원가 그대로)

## "pay-as-you-go beyond the included credits"
- 레지스터: professional, conversational
- 출처: transcript:auto_recipe_creator [agent-prompt]
- 맥락: 기본 제공량을 다 쓴 뒤 쓴 만큼 내는 요금제를 물을 때(클라우드·구독)
- 한국어: 포함된 크레딧을 넘어서면 쓴 만큼 지불
- 설명: 원문은 "Can a Free account pay-as-you-go beyond the included credits ...?" `pay-as-you-go` 는 명사·형용사로 흔하지만 여기서는 동사처럼 썼습니다. 구어에서는 이렇게 품사를 바꿔 쓰는 일이 흔합니다.
- 예문: Once you use up the free tier, you pay as you go at the standard rate.
- 유사어: usage-based billing (기술·격식), metered (기술)
- 반의어: flat-rate (정액제), prepaid (선불)

## "breaking change"
- 레지스터: technical
- 출처: repo:skewnono_v3_nuxt docs/datatables/hitachi/meas_hist.txt
- 맥락: 필드·API 를 바꾸면 기존 사용자 코드가 깨진다고 경고할 때(설계 문서)
- 한국어: 하위 호환을 깨는 변경
- 설명: 원문(한국어 문서 속 영어 용어)은 "필드 제거는 다른 소비자에게 breaking change 이며 여기서는 보이지 않습니다." 내 코드에서는 안전해 보여도 바깥 소비자에게는 깨지는 변경이라는 경고입니다. 릴리스 노트에서는 "BREAKING:" 으로 표시합니다.
- 예문: Removing the `msr` field would be a breaking change for every downstream consumer.
- 유사어: backward-incompatible change (격식), it'll break callers (구어)
- 반의어: backward-compatible change (호환 유지 변경)

## "not meaningful for a PoC report"
- 레지스터: professional
- 출처: transcript:auto_recipe_creator (커밋 메시지)
- 맥락: 지표를 빼는 이유를 짧게 밝힐 때(커밋 메시지·보고서 리뷰)
- 한국어: PoC 보고서에는 의미가 없다
- 설명: 원문은 "drop commit/test-count metrics (not meaningful for a PoC report), keep code lines". 무엇을 빼고(`drop`) 무엇을 남기는지(`keep`) 동사 원형 두 개로 대비하고, 이유는 괄호에 넣었습니다. 커밋 메시지다운 압축입니다.
- 예문: I dropped the page-view chart because it isn't meaningful for an internal tool.
- 유사어: doesn't tell us much (구어), not a useful signal (분석 용어)

## "stop tracking ... (local-only)"
- 레지스터: technical
- 출처: transcript:auto_recipe_creator (커밋 메시지)
- 맥락: 파일은 남기되 git 관리에서 빼는 변경을 설명할 때(커밋 메시지)
- 한국어: ~을 더 이상 추적하지 않음 (로컬 전용)
- 설명: 원문은 "chore: stop tracking .agents/skills (local-only)". git 에서 `track` 은 버전 관리 대상에 넣는다는 뜻입니다. `stop tracking` 은 파일을 지우는 게 아니라 관리에서 빼는 것이라 `delete` 와 구분됩니다.
- 예문: Let's stop tracking the build folder and add it to `.gitignore`.
- 유사어: untrack (구어 개발자 용어), remove from version control (격식)
- 반의어: start tracking / add to the repo
