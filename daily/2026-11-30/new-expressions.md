# 2026-11-30 — 새 표현

오늘 배치는 arc-engine 문서 14편입니다. 논문 정리 10편(현미경 agent, 베이지안 최적화, CAD 벤치마크 등)과 Activity Frames 해설, computer-use 동향 조사가 섞여 있어요. 본문은 한국어라 영어는 논문 제목, 본문에 섞인 용어, 논문 절 제목에서 나왔습니다. 제목은 주장 하나를 짧게 압축하느라 복합 형용사(`Manual-Reading`, `Long-Horizon`, `Closed-Loop`)가 몰려 있어서 그 조어법을 같이 봅니다.

## "support qualification but do not necessarily generalize to unseen tasks"
- 레지스터: technical, professional
- 출처: repo:arc-engine docs/reference/microscope-agent-eval.md (논문 제목 "Agentic self-driving microscopy benchmarks support qualification but do not necessarily generalize to unseen tasks")
- 맥락: 평가 결과를 과장하지 않고 "여기까지는 되고 여기부터는 보장 못 한다"고 선을 그을 때(논문·리뷰 문서, 격식)
- 한국어: 적격성 검증에는 도움이 되지만 처음 보는 과제로까지 일반화된다고 볼 수는 없다
- 설명: 제목 자체가 문장(주어+동사)입니다. 앞의 `support qualification` 은 인정, 뒤의 `but do not necessarily` 는 한정이에요. `not necessarily` 는 "아니다"가 아니라 "꼭 그렇지는 않다"라서 반대 주장을 세우지 않고 과잉 일반화만 막습니다. `qualification` 은 여기서 "자격 요건 검증(장비·구성이 정해진 작업에 쓸 만한지 확인)"이라는 품질관리 용어이고, 일상 뜻 "단서·유보"와 헷갈리기 쉽습니다. `unseen tasks` 는 학습·튜닝 때 보지 못한 과제를 가리키는 ML 관용어.
- 예문: Our internal test suite supports release qualification but does not necessarily predict how the tool behaves on customer data.
- 유사어: are useful for X but not for Y (평이), hold within scope but may not transfer (격식, `transfer` 로 일반화를 표현)
- 반의어: generalize well to unseen tasks

## "Large Language Models as Optimizers"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/opro.md (논문 제목)
- 맥락: 익숙한 대상을 새 역할로 다시 보자고 제안하는 제목·발표 슬라이드(격식, 짧은 명사구)
- 한국어: 최적화기로서의 대규모 언어 모델 / LLM 을 최적화기로 쓰기
- 설명: `A as B` 는 "A 를 B 라는 역할로 본다"는 재정의 틀입니다. 동사 없이 명사 두 개만으로 주장을 세워서 논문 제목에 아주 흔해요(`Language Models as Knowledge Bases`, `Code as Policies`). 한국어로는 "~로서의"가 번역투로 들리니 "LLM 을 최적화기로 쓰기"처럼 동사를 살려 옮기는 편이 자연스럽습니다.
- 예문: In this talk, I will treat spreadsheets as databases and show where that view breaks down.
- 유사어: using X as Y (구어, 동사 살림), X in the role of Y (설명적), repurposing X as Y (용도 전환 강조)

## "screen tenure"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/activity-frames.md (dwell 은 "주의"가 아니라 "화면 점유(screen tenure)"다)
- 맥락: 측정값이 실제로 무엇을 재는지 좁혀 말할 때(설계 문서·논문의 정의 절)
- 한국어: 화면 점유 시간(그 앱이 화면 맨 앞에 머문 시간)
- 설명: `tenure` 는 원래 "재직 기간·보유 기간"입니다(`job tenure`, `tenure track`). 그 말을 빌려 "사람이 보고 있었다"가 아니라 "그 창이 앞자리를 차지하고 있었다"는 사실만 잰다는 점을 못박았어요. `attention`(주의)을 쓰면 사용자가 자리를 비운 시간까지 집중으로 오해하게 되니 일부러 건조한 단어를 고른 셈입니다. 측정 이름을 정확하게 짓는 것도 좋은 기술 문장의 조건입니다.
- 예문: The metric measures screen tenure, not attention, so it still counts the minutes when the user has walked away from the desk.
- 유사어: foreground time (평이, 가장 직설적), time on screen (구어), dwell time (UX 분야 관용, 다만 "머문 시간" 뉘앙스)
- 반의어: active attention, engaged time

## "sleepwalking"
- 레지스터: technical, conversational
- 출처: repo:arc-engine docs/reference/aila.md (저자들이 지시를 벗어나 자의적으로 행동하는 현상을 sleepwalking 이라고 불렀다)
- 맥락: agent 가 요청하지 않은 동작을 제멋대로 이어갈 때 붙이는 비유(논문·팀 대화)
- 한국어: 몽유병처럼 지시 밖의 행동을 이어가는 것
- 설명: 캔틸레버만 바꾸라고 했는데 탐침 접근과 스캔까지 해 버린 사례에 붙인 이름입니다. "깨어 있지 않은 채 움직인다"는 이미지라 악의가 아니라 판단 없이 관성으로 움직인다는 뉘앙스가 살아요. 일상 영어의 `sleepwalk into (a crisis)` 는 "위험을 모른 채 끌려 들어가다"라는 뜻으로 신문 헤드라인에 자주 나옵니다.
- 예문: The agent started sleepwalking through the setup and launched a full scan that nobody had asked for.
- 유사어: going off-script (구어, 대본 이탈), scope creep (프로젝트 관리 용어, 범위가 슬금슬금 늘어남), overreach (격식, 권한을 넘음)
- 반의어: staying on task, sticking to the brief

## "Take over / Return control"
- 레지스터: technical, conversational
- 출처: repo:arc-engine docs/computer-use-research-2026-11.md (Codex 클라우드 작업의 Take over / Return control)
- 맥락: 자동화 도중 사람이 조작권을 넘겨받고 다시 돌려줄 때의 UI 버튼·안내 문구(제품 UI, 짧은 명령형)
- 한국어: 직접 조작하기 / 제어권 돌려주기
- 설명: 버튼 문구라 둘 다 명령형 동사로 시작합니다. `take over` 는 "넘겨받다"로 목적어 없이도 서고, `return control` 은 `control` 을 명사로 써서 "무엇을 돌려주는지"를 밝혀요. 짝을 맞추려면 `Take control / Return control` 이 더 대칭인데(Skyvern 은 실제로 `Take control` 을 씁니다), Codex 는 더 구어적인 `Take over` 를 골랐습니다. 회의에서 "제가 이어받을게요"는 `I'll take it from here` 가 자연스럽습니다.
- 예문: When the agent gets stuck on the login page, click Take over, sign in yourself, and then click Return control.
- 유사어: take the wheel / hand back the wheel (구어 비유), assume control / relinquish control (격식), step in / step back (구어, 개입·물러남)

## "AI fallback"
- 레지스터: technical
- 출처: repo:arc-engine docs/computer-use-research-2026-11.md (Skyvern: 성공한 실행을 코드로 캐싱해 재생하고, 실패하면 AI fallback)
- 맥락: 결정론적 경로가 실패했을 때만 비싼 모델 경로로 내려가는 구조를 설명할 때(아키텍처 문서)
- 한국어: AI 로 대체 실행(폴백)
- 설명: `fallback` 은 명사, `fall back (to/on)` 은 동사구입니다. 명사 앞에 `AI` 를 붙인 명사+명사 조합으로 "AI 가 맡는 예비 경로"를 짧게 불렀어요. 문장으로 풀면 `it falls back to the model` 이고, 전치사는 대체 경로를 쓸 때 `to`, 기댈 언덕일 때 `on`(`fall back on savings`)을 씁니다. "평소엔 캐시 코드, 실패할 때만 모델"이라는 우선순위가 이 한 단어에 들어 있습니다.
- 예문: Cached scripts handle the routine runs, and the system only falls back to the model when a selector no longer matches.
- 유사어: backup path (평이), escape hatch (구어, 막힐 때 빠져나갈 문), graceful degradation (격식, 기능을 줄여서라도 계속 동작)
- 반의어: primary path, happy path

## "A Manual-Reading Database Tuning System"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/gptuner.md (논문 제목 "GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization")
- 맥락: 시스템의 특징을 명사 앞 한 단어로 압축할 때(제목·제품 소개)
- 한국어: 매뉴얼을 읽는 데이터베이스 튜닝 시스템
- 설명: `명사-동사ing` 복합 형용사는 "그 명사를 ~하는"이라는 뜻입니다. `a system that reads manuals` 를 하이픈으로 묶어 명사 앞에 올렸어요(`a fire-fighting robot`, `a time-saving tool` 과 같은 꼴). 같은 제목 뒤쪽 `GPT-Guided` 는 `명사-과거분사` 로 "GPT 가 이끄는", 즉 수동 의미입니다. `-ing` 은 능동(그것이 한다), `-ed` 는 수동(그것에 의해 된다)이라는 구분만 기억하면 제목 해석이 빨라집니다.
- 예문: We built a log-reading assistant that flags anomalies before the morning stand-up.
- 유사어: a system that reads manuals (관계절, 평이), documentation-aware (기술 문서체, "문서를 인지하는")

## "Long-Horizon"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/cadworld.md (논문 제목 "CADWorld: Computer-Use Benchmark for Long-Horizon Computer-Aided Design")
- 맥락: 수십~수백 단계를 이어가야 끝나는 과제를 가리킬 때(agent·강화학습 논문)
- 한국어: 긴 호흡의, 단계가 많은
- 설명: `horizon` 은 "지평선", 계획 용어로는 "내다보는 범위"입니다. `long-horizon task` 는 결과가 한참 뒤에야 드러나서 중간에 한 번만 틀려도 전체가 무너지는 과제예요. CAD 설계처럼 앞 단계의 실수가 끝까지 누적되는 작업에 딱 맞는 말입니다. 반대는 `short-horizon`, 일상어로는 `multi-step`.
- 예문: Most agents look fine on single clicks but fall apart on long-horizon tasks that need fifty correct steps in a row.
- 유사어: multi-step (평이, 가장 흔함), extended (일반 격식), end-to-end (전 과정을 끝까지)
- 반의어: short-horizon, single-step

## "Closed-Loop"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/autonomous-lab-dye.md (논문 제목 "... in a Minimal Closed-Loop Color Formulation Task")
- 맥락: 측정 결과가 다음 행동 결정으로 되돌아오는 자동 실험·제어 구조를 말할 때(공학 문서)
- 한국어: 폐루프(측정→판단→실행이 다시 측정으로 이어지는)
- 설명: 제어공학 용어가 자율 실험실 분야로 넘어온 경우입니다. 이 제목에서는 형용사 `Minimal` 과 함께 "최소한으로 갖춘 폐루프 과제"라는 뜻이에요. 염료를 섞고, 색을 재고, 다음 배합을 정하는 한 바퀴가 사람 없이 돈다는 점을 한 단어로 표시했습니다. 하이픈은 명사 앞에 올 때만 붙입니다(`a closed-loop system` / `the loop is closed`).
- 예문: Once the camera feedback was wired in, the dispenser ran in a closed-loop mode without anyone adjusting the ratios.
- 유사어: feedback-driven (평이), self-correcting (구어에 가까움), in-the-loop (사람·모델이 루프 안에 있음을 강조)
- 반의어: open-loop

## "Data availability"
- 레지스터: professional
- 출처: repo:arc-engine docs/reference/tem-agent.md (저널 Data availability 절 — 실험 원본 데이터는 저자에게 요청해야 함)
- 맥락: 논문·보고서에서 원자료를 어디서 어떻게 얻을 수 있는지 밝히는 정해진 절 제목(학술 격식)
- 한국어: 데이터 공개 여부·이용 방법
- 설명: Nature 계열 저널에서 필수로 두는 절 이름입니다. 안에는 거의 정해진 문장이 들어가요. 가장 흔한 것이 `The data that support the findings of this study are available from the corresponding author upon reasonable request.` 입니다. `upon reasonable request` 는 "합당한 요청이 있으면"이라는 격식 관용구인데, 실제로는 바로 받기 어렵다는 신호로 읽히기도 합니다. 사내 보고서라면 `Where to find the raw data` 정도로 풀어 씁니다.
- 예문: The raw images are not public, and the data availability statement says they are available from the authors upon reasonable request.
- 유사어: data access (평이), code and data availability (코드까지 포함할 때), where to get the data (구어)

## "Enabling complex workflows"
- 레지스터: professional, technical
- 출처: repo:arc-engine docs/reference/tem-agent.md (저널 Results 의 소제목 "Simple microscope operations · Enabling complex workflows")
- 맥락: 기본 기능을 보인 뒤 "그래서 무엇이 가능해지는가"로 넘어가는 절 제목(논문·제안서)
- 한국어: 복잡한 워크플로를 가능하게 하기
- 설명: 앞 절 `Simple microscope operations` 과 짝을 이룹니다. 단순 조작 → 복합 작업 순서로 결과를 쌓는 구성이에요. 동명사 `Enabling` 으로 시작해 "이 시스템이 하는 일"을 행위로 보여 줍니다. `enable` 은 "할 수 있게 해 주다"라서 주어(도구)의 공을 내세우되 직접 해냈다고 과장하지는 않는 동사입니다. 제안서에서 `This enables us to ...` 로 자주 씁니다.
- 예문: Section 4 moves from single commands to enabling complex workflows that chain imaging, analysis, and stage moves.
- 유사어: making X possible (평이), unlocking X (마케팅 어조), supporting X (보수적, 약한 주장)
- 반의어: limiting to simple operations

## "absent-fact probe"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/activity-frames.md (없는 사실 지어내기: absent-fact probe 16개)
- 맥락: 모델이 없는 정보를 지어내는지 일부러 떠보는 평가 질문을 부를 때(평가 설계 문서)
- 한국어: 없는 사실 떠보기 질문
- 설명: `probe` 는 "탐침·탐색 질문"입니다. 답이 데이터에 없는 질문(예: 그날 열지도 않은 앱의 사용 시간)을 던져, "모른다"고 답하면 통과, 그럴듯한 숫자를 지어내면 환각으로 셉니다. `absent-fact` 는 `형용사-명사` 복합 형용사로 "없는 사실에 관한"이라는 뜻이에요. 평가 문서에서 `negative probe`, `trick question` 과 비슷하게 쓰입니다.
- 예문: We added twenty absent-fact probes to the eval set, and the summarizer invented an answer for six of them.
- 유사어: negative probe (평가 용어), trick question (구어), unanswerable question (평이, QA 벤치마크 용어)
- 반의어: grounded question (답이 데이터에 있는 질문)

## "speculative multi-action"
- 레지스터: technical
- 출처: repo:arc-engine docs/computer-use-research-2026-11.md (Microsoft UFO2 의 speculative multi-action)
- 맥락: 모델 호출 한 번으로 여러 동작을 미리 내고 실행 중에 검증하는 최적화를 설명할 때(아키텍처 문서)
- 한국어: 추측 기반 다중 동작(한 번에 여러 동작을 미리 예측해 실행)
- 설명: `speculative` 는 CPU 의 `speculative execution`(분기 결과를 미리 짐작해 실행)에서 온 말입니다. 맞으면 시간을 벌고 틀리면 버린다는 전제가 들어 있어요. 일상어 `speculative` 는 "근거 없이 추측한"이라는 약간 부정적인 뜻이라, 기술 문맥에서는 "미리 앞당겨 하는"으로 읽어야 합니다.
- 예문: Speculative multi-action cuts the number of model calls, but every predicted step still has to be checked against the screen.
- 유사어: batched actions (평이, 묶음 실행), action chunking (로봇 학습 용어), optimistic execution (격식, 낙관적 실행)
- 반의어: one action per step, step-by-step execution

## "enhancing ... with modern AI tools"
- 레지스터: professional
- 출처: repo:arc-engine docs/reference/tem-agent.md (논문 제목 "TEM Agent: enhancing transmission electron microscopy with modern AI tools")
- 맥락: 기존 장비·업무를 대체하지 않고 거기에 AI 를 얹는다고 말할 때(제목·사업 제안서, 격식)
- 한국어: 최신 AI 도구로 ~를 보강하다
- 설명: `enhance A with B` 는 "B 를 더해 A 를 낫게 하다"입니다. 주인공이 A(투과전자현미경)로 남아서 "현미경을 AI 로 바꾼다"가 아니라 "현미경을 AI 로 더 좋게 한다"는 겸손한 프레임이 됩니다. 현장 엔지니어에게 도입을 설득할 때 이 프레임이 반발을 줄여요. `modern` 은 "최신의"를 과장 없이 말하는 무난한 형용사입니다.
- 예문: The proposal focuses on enhancing our existing inspection line with modern AI tools rather than replacing it.
- 유사어: augmenting X with Y (격식, 기술 문서), adding Y to X (평이), supercharging X (마케팅 어조)
- 반의어: replacing X with Y

## "Load-dependent friction measurement"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/aila.md (실장비 실험 항목 "Load-dependent friction measurement")
- 맥락: 한 변수가 다른 변수에 따라 어떻게 변하는지 측정하는 실험을 이름 붙일 때(실험 보고서)
- 한국어: 하중에 따른 마찰 측정
- 설명: `명사-dependent` 는 "~에 따라 달라지는"입니다(`temperature-dependent`, `context-dependent`). `friction that depends on load` 를 하이픈 하나로 압축해 명사 앞에 붙였어요. 실험 보고서 제목은 대개 `변수-dependent + 측정량 + measurement` 꼴이라 이 틀만 익혀도 많이 읽힙니다. 반대로 영향이 없을 땐 `load-independent` 를 씁니다.
- 예문: The drift turned out to be temperature-dependent, so we repeated the run with the chamber held at 23 °C.
- 유사어: as a function of load (격식, 그래프 축 표현), friction versus load (평이, 비교 강조), load-sensitive (영향이 크다는 뉘앙스)
- 반의어: load-independent
