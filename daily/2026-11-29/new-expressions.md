# 2026-11-29 — 새 표현

오늘 배치는 arc-engine 의 논문 정리 문서 10편입니다. GUI agent, 탐색, 사람의 감독을 다룬 논문들이에요. 본문은 한국어라 영어는 주로 **논문 제목**과 본문에 섞인 용어·인용구에서 나왔습니다. 논문 제목은 짧은 글자 수 안에 주장을 담느라 영어 압축 기술이 몰려 있어서 공부 재료로 좋습니다. 대화 기록에는 직접 쓴 글이 없어서 오늘은 코칭 카드가 없습니다.

## "Knowing When to STOP, RECOVER, and SEARCH"
- 레지스터: technical, professional
- 출처: repo:arc-engine docs/reference/vlaa-gui.md (논문 제목)
- 맥락: 시스템이나 사람이 "무엇을 할지"보다 "언제 할지"를 판단하는 능력을 내세울 때(제목·발표 슬라이드)
- 한국어: 언제 멈추고, 언제 복구하고, 언제 검색할지 아는 것
- 설명: `know when to + 동사` 는 "그 행동의 타이밍을 안다"는 뜻입니다. `knowing how to` 가 방법이라면 `knowing when to` 는 판단이에요. 동명사 `Knowing` 으로 시작해 제목 전체가 명사구가 되고, 동사 셋을 대문자로 늘어놓아 논문의 세 모듈(완료 검증, 루프 차단, 검색)을 한 줄에 담았습니다. 일상에서도 `know when to quit`, `know when to say no` 처럼 자주 씁니다.
- 예문: A good on-call engineer knows when to stop debugging alone and escalate.
- 유사어: judging when to (격식, 판단 과정 강조), having the sense to (구어, "~할 줄 아는 눈치"), timing one's moves (비유적)
- 반의어: not knowing when to quit (멈출 때를 모름), pressing on blindly

## "Right Tools, Wrong Amount"
- 레지스터: technical, professional
- 출처: repo:arc-engine docs/reference/goldibench.md (논문 제목)
- 맥락: "방향은 맞았는데 정도가 틀렸다"를 짧게 진단할 때(제목·리뷰 코멘트)
- 한국어: 도구는 맞고 양이 틀렸다
- 설명: `Right A, Wrong B` 대구(對句)는 무엇이 맞았고 무엇이 틀렸는지를 동사 없이 갈라 보여 줍니다. 논문 결과(도구 이름은 알아도 조정량을 틀린다)를 제목 네 단어로 요약했어요. `right idea, wrong timing`, `right person, wrong role` 처럼 틀만 빌려 쓰기 좋습니다.
- 예문: The fix was right idea, wrong layer: the retry belongs in the client, not in the database driver.
- 유사어: on the right track but off in degree (평이하게 풀어 씀), directionally correct (비즈니스 문어), close but not quite (구어)
- 반의어: wrong tool entirely (도구부터 틀림)

## "Overseeing Agents Without Constant Oversight"
- 레지스터: professional, technical
- 출처: repo:arc-engine docs/reference/overseeing-agents.md (논문 제목)
- 맥락: 사람이 내내 지켜보지 않으면서도 결과를 책임지는 감독 방식을 말할 때(연구·정책 문서)
- 한국어: 계속 지켜보지 않으면서 agent 를 감독하기
- 설명: 동사 `oversee`(감독하다)와 명사 `oversight`(감독)를 한 제목에 넣은 말장난입니다. 주의할 점: `oversight` 에는 "감독" 말고 "실수로 빠뜨림"이라는 뜻도 있어요(`it was an oversight` = 깜빡했다). 감독 뜻일 때는 보통 `oversight of ~`, `human oversight`, `regulatory oversight` 처럼 쓰입니다. `constant` 는 "끊임없는"이라 "상시 감시 없이"가 됩니다.
- 예문: The new review dashboard lets one lead oversee five agents without constant oversight of every step.
- 유사어: supervising without micromanaging (구어, 사람 관리 맥락), hands-off supervision (평이), asynchronous review (기술, "나중에 몰아서 검토")
- 반의어: constant monitoring, babysitting (구어, 옆에 붙어 지켜봄)

## "with Imperfect AI"
- 레지스터: professional, technical
- 출처: repo:arc-engine docs/reference/fdm-llm-bo.md (논문 제목 "Programming Manufacturing Robots with Imperfect AI")
- 맥락: 모델이 틀릴 수 있다는 전제를 먼저 깔고 설계를 설명할 때(제목·설계 근거)
- 한국어: 완벽하지 않은 AI 로
- 설명: `with` 가 도구를 가리키고 `imperfect` 가 "그래도 쓴다"는 태도를 드러냅니다. 실제로 논문은 LLM 이 방향만 제안하고 베이지안 최적화가 값을 고르게 해서 모델의 오류를 흡수해요. "AI 가 완벽하다"가 아니라 "불완전한 AI 를 어떻게 안전하게 쓰나"로 문제를 다시 세우는 말투입니다.
- 예문: We designed the pipeline to work with imperfect AI, so a wrong suggestion costs one wasted trial instead of a broken part.
- 유사어: with fallible models (격식, 더 학술적), even when the model is wrong (평이), with a grain of salt (구어 관용, "곧이곧대로 믿지 않고")
- 반의어: assuming a perfect model, with an oracle (이론에서 "정답을 아는 존재")

## "LLMs as Tuning Experts"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/fdm-llm-bo.md (논문 부제)
- 맥락: 어떤 도구에 특정 역할을 맡겼다고 한마디로 규정할 때(제목·아키텍처 설명)
- 한국어: 튜닝 전문가 역할의 LLM
- 설명: `A as B` 는 "A 를 B 로 (삼아)"라는 역할 부여 구조입니다. 동사 없이 쓰면 제목처럼 짧아지고, 문장에서는 `use A as B`, `treat A as B` 로 풀립니다. `tuning expert` 는 "설정값을 손보는 사람", 3D 프린터 출력 조건을 잡는 숙련자에게 붙이는 말이에요.
- 예문: In this setup we treat the LLM as a tuning expert that suggests a direction, not as the optimizer itself.
- 유사어: LLMs in the role of (평이, 풀어 씀), LLM-as-a-judge (같은 틀로 굳은 용어), LLMs serving as (격식)

## "Teaching AI Agents to Explore"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/exact.md (논문 제목)
- 맥락: 모델에 새 행동 습관을 학습시킨다는 연구 목표를 사람 교육처럼 표현할 때(제목·발표)
- 한국어: AI agent 가 탐색하도록 가르치기
- 설명: `teach + 목적어 + to 부정사` 는 "~가 ...하도록 가르치다"입니다. ML 논문은 `train` 대신 `teach` 를 자주 고르는데, 단순 학습이 아니라 "습관·전략을 익힌다"는 느낌이 납니다. ExACT 는 탐색 궤적 전체(시도, 되돌아감)로 미세조정해서 탐색 알고리즘 없이도 탐색하듯 행동하게 했어요.
- 예문: We want to teach the agent to explore alternatives before it commits to the first plausible action.
- 유사어: training agents to (기술, 중립), getting agents to (구어), instilling exploratory behavior in agents (격식)
- 반의어: teaching agents to exploit (탐색 대신 아는 길만 씀; explore ↔ exploit 은 RL 의 짝)

## "learning ... from demonstrations"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/gpa.md (논문 제목 "Learning GUI Process Automation from Demonstrations")
- 맥락: 사람이 한 번 보여 준 작업에서 자동화를 만든다는 접근을 말할 때(기술 문어)
- 한국어: 시연에서 배우기
- 설명: `learn A from B` 는 "B 에서 A 를 배우다". `demonstration` 은 "사람이 직접 해 보인 기록"으로 RPA·로보틱스에서 굳은 용어입니다(`learning from demonstration`, 줄여서 LfD). GPA 는 시연 한 번을 UI 그래프로 저장해 재생해요.
- 예문: The tool learns the workflow from a single demonstration and replays it with no model calls.
- 유사어: programming by demonstration (오래된 HCI 용어), imitation learning (ML 쪽, 더 넓은 개념), learning by watching (구어)
- 반의어: learning by trial and error (시행착오로 배움)

## "Execution-Level Replayable Memory"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/echopath.md (논문 제목)
- 맥락: 무엇을 어느 수준에서 저장하는지를 명사 앞 수식어로 한꺼번에 밝힐 때(제목·설계 문서)
- 한국어: 실행 수준에서 다시 재생할 수 있는 기억
- 설명: 명사 `memory` 앞에 두 겹의 수식어가 붙었습니다. `Execution-Level` 은 하이픈 복합 형용사(실행 단계 수준의), `Replayable` 은 `replay + -able`(재생 가능한). 영어 기술 제목은 이렇게 명사 앞에 정보를 쌓아 관계절을 피합니다. 풀어 쓰면 `memory that can be replayed at the execution level` 이에요. 비교 대상은 프롬프트에 넣는 요약 기억(`trajectory-prompt memory`)입니다.
- 예문: Unlike prompt-level notes, execution-level replayable memory stores the clicks themselves, so a known task runs without asking the model again.
- 유사어: replayable procedures (평이), executable memory (더 짧은 조어)
- 반의어: prompt-level memory (프롬프트에 글로 넣는 기억)

## "record-and-replay"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/gpa.md
- 맥락: 녹화한 그대로 다시 실행하는 자동화 방식을 가리킬 때(기술, 장단점 논의)
- 한국어: 녹화 후 재생 (방식)
- 설명: 두 동사를 `and` 로 묶고 하이픈으로 붙여 명사·형용사로 씁니다(`a record-and-replay system`). 문서에서는 "record-and-replay 일 뿐 추론·판단 능력이 없다"처럼 한계를 짚을 때도 등장해요. `just record-and-replay` 라고 하면 살짝 낮춰 부르는 뉘앙스가 생깁니다.
- 예문: Classic record-and-replay breaks as soon as the window moves or the resolution changes.
- 유사어: macro recording (일반 사용자 용어), capture-replay (테스트 도구 쪽 표기)
- 반의어: model-driven execution (매번 모델이 판단해 실행)

## "proof of concept project for research"
- 레지스터: professional, technical
- 출처: repo:arc-engine docs/reference/gpa.md (저자의 자기 소개 문구 인용)
- 맥락: 결과물이 제품이 아니라 가능성 검증용임을 미리 밝혀 기대치를 낮출 때(README·논문·보고)
- 한국어: 연구용 개념 검증 프로젝트
- 설명: `proof of concept`(PoC) 는 "아이디어가 실제로 되는지 보여 주는 최소 구현"입니다. 명사 앞에 붙일 때는 `a proof-of-concept project` 처럼 하이픈을 넣는 편이 표준이에요. 원문은 하이픈 없이 썼습니다. 이 문구 하나로 "검증 범위가 좁다(데스크톱 과제 16개 파일럿)"는 사실도 함께 전해집니다.
- 예문: This repository is a proof-of-concept project for research and is not meant for production use.
- 유사어: a prototype (더 일반적), a research spike (애자일 쪽 구어), an exploratory implementation (격식)
- 반의어: a production-ready system, a hardened release

## "prefer a false negative over a false positive"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/vlaa-gui.md (Judge 판정 규칙 "false positive 보다 false negative 를 택한다")
- 맥락: 판정기가 애매할 때 어느 쪽으로 틀리는 편이 나은지 설계 원칙을 밝힐 때(설계 문서·리뷰)
- 한국어: 거짓 양성보다 거짓 음성을 택한다
- 설명: `prefer A over B` 는 "B 보다 A 를 택하다"입니다(`prefer A to B` 도 맞음). 여기서 positive 는 "완료"라는 판정이라, 끝나지 않았는데 끝났다고 하느니 끝났는데 아직이라고 하는 쪽을 고른다는 뜻이에요. 같은 원칙을 `err on the side of caution`(조심하는 쪽으로 틀린다)으로도 말합니다.
- 예문: When the evidence is ambiguous, the judge should prefer a false negative over a false positive and keep the task open.
- 유사어: err on the side of caution (일상 관용), be conservative (기술 구어), when in doubt, reject (규칙 문구)
- 반의어: give the benefit of the doubt (애매하면 좋게 봐 줌)

## "naive comparison"
- 레지스터: technical
- 출처: repo:arc-engine docs/reference/echopath.md
- 맥락: 조건을 맞추지 않은 단순 비교라서 결론을 조심해야 한다고 지적할 때(논문 리뷰·평가 글)
- 한국어: 순진한(단순) 비교, 조건을 통제하지 않은 비교
- 설명: 기술 영어에서 `naive` 는 "어리숙한"이 아니라 "아무 보정 없이 가장 단순하게 한"이란 뜻입니다(`a naive implementation`, `naive baseline`). 저자가 스스로 `naive comparison` 이라고 쓰면 "공정한 대조는 아니다"라는 단서를 미리 단 셈이에요. 철자는 `naïve` 로도 씁니다.
- 예문: The authors call it a naive comparison because the baseline ran with a different memory budget.
- 유사어: an apples-to-oranges comparison (구어, 비교 대상 자체가 다름), an uncontrolled comparison (격식), a rough comparison (평이)
- 반의어: a controlled comparison, an apples-to-apples comparison

## "Not at all confident … Extremely confident"
- 레지스터: professional
- 출처: repo:arc-engine docs/reference/overseeing-agents.md (확신 7점 척도의 양 끝)
- 맥락: 설문·사용자 연구에서 리커트 척도 양 끝 이름을 붙일 때(연구 문서·설문지)
- 한국어: 전혀 확신하지 않음 … 매우 확신함
- 설명: `not at all + 형용사` 는 "전혀 ~하지 않은", `extremely + 형용사` 는 "극도로 ~한"으로 척도의 양 끝을 대칭으로 만듭니다. 중간값은 보통 `somewhat`, `moderately`, `very` 로 채워요. 설문 문장은 `How confident are you in your previous answer?` 꼴이 표준입니다.
- 예문: Participants rated their confidence on a seven-point scale from "Not at all confident" to "Extremely confident."
- 유사어: strongly disagree … strongly agree (동의 척도), very unlikely … very likely (가능성 척도)

## "no visible change"
- 레지스터: technical, conversational
- 출처: repo:arc-engine docs/reference/vlaa-gui.md (Micro-Verification 표의 행)
- 맥락: 조작 뒤 화면에 아무 반응이 없는 상태를 보고하거나 규칙으로 적을 때(명세·버그 리포트)
- 한국어: 눈에 보이는 변화 없음
- 설명: `visible` 이 핵심입니다. "변화가 없다"고 단정하지 않고 "보이는 변화가 없다"로 관찰 범위를 한정해요. 논문 규칙은 이때 `wait(1)` 뒤 다시 보고 바로 반복하지 않는다는 것입니다. 버그 리포트에서 `Clicking Save produces no visible change.` 처럼 쓰면 정확하고 공정한 문장이 됩니다.
- 예문: After the click there was no visible change, so the agent waited a second and looked again instead of clicking twice.
- 유사어: nothing happens (구어), no observable effect (격식·기술), the screen stays the same (평이)
- 반의어: a visible confirmation (성공 토스트, 새 대화상자 등)

## "not sure / unclear / cannot verify"
- 레지스터: technical, conversational
- 출처: repo:arc-engine docs/reference/vlaa-gui.md (Judge 후처리가 잡는 불확실 표현)
- 맥락: 확신이 없음을 드러내는 헤지(hedge) 표현을 모아 볼 때(평가 규칙·일상 대화)
- 한국어: 잘 모르겠다 / 불분명하다 / 확인할 수 없다
- 설명: 논문은 Judge 가 "완료"라고 하면서 이런 표현을 쓰면 판정을 미완으로 덮어씁니다. 세 표현은 강도가 달라요. `not sure` 는 말하는 사람의 심리(구어), `unclear` 는 대상의 상태(중립), `cannot verify` 는 검증 수단이 없다는 사실(기술·격식)입니다. 보고서에는 `cannot verify` 쪽이 책임 소재가 분명해서 좋습니다.
- 예문: I cannot verify that the file was saved, because the dialog closed before the status bar updated.
- 유사어: I can't tell (구어), it remains unconfirmed (격식), I have no way to check (평이)
- 반의어: confirmed, verified on screen

## "with more than a thousand CAD parameters"
- 레지스터: technical, professional
- 출처: repo:arc-engine docs/reference/cad-fea-stent.md (논문 제목 "AI agents can redesign engineering parts with more than a thousand CAD parameters and nonlinear simulations")
- 맥락: 규모를 강조하는 숫자를 문장 속에 자연스럽게 넣을 때(제목·초록)
- 한국어: CAD 파라미터 천 개가 넘는 (부품을)
- 설명: `more than a thousand` 는 `1,000+` 를 글로 푼 형태로, 제목에서는 숫자보다 읽기 편합니다. 앞의 `with` 는 부품이 "그런 특성을 지닌"이라는 뜻이에요. 제목 전체가 완전한 문장(`AI agents can redesign ...`)이라 주장이 그대로 드러나는 것도 볼 만합니다. 요즘 논문은 명사구 제목 대신 이런 문장형 제목을 자주 씁니다.
- 예문: The model we deploy handles assemblies with more than a thousand parts without manual setup.
- 유사어: with over a thousand (조금 더 구어), with 1,000+ (슬라이드·표), with thousands of (규모가 더 큼, 막연함)
- 반의어: with only a handful of (몇 개 안 되는)
