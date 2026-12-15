# 2026-12-16 — 새 표현

오늘 배치는 pm_notes 대화 1개(sLLM fine-tuning 조사 발표 자료 수정)입니다. 대화는 한국어라 영어는 조사 에이전트 세 편의 보고서와 어시스턴트의 짧은 진행 보고에서 골랐습니다. 보고서는 모델 카드와 논문을 읽고 쓴 글이어서 성능 차이를 과장 없이 말하는 법, 확인한 범위를 밝히는 법, 완성품이 아니라고 선을 긋는 법이 많습니다. 함께 실린 herdr, computer-use 지침의 표현은 이미 노트에 있어 건너뛰었습니다.

## "Closed loop, not one-shot."
- 레지스터: technical
- 출처: transcript:pm_notes [subagent report] (Dexter-1 모델 조사)
- 맥락: 시스템이 중간 결과를 보면서 계속 고쳐 나가는지, 한 번에 끝내는지를 가를 때(기술 설명, 설계 리뷰)
- 한국어: 한 번에 끝내는 방식이 아니라 결과를 보며 계속 조정하는 방식입니다.
- 설명: `closed loop` 는 제어 공학 용어로 출력이 다시 입력으로 돌아오는 고리입니다. 여기서는 마우스를 조금 움직이고 화면을 다시 보는 동작을 가리킵니다. `X, not Y` 로 주어와 동사를 빼고 성격만 못박았습니다. 형용사로 명사 앞에 쓰면 `a closed-loop controller` 처럼 하이픈을 넣습니다.
- 예문: The new controller is closed loop, not one-shot, so it can correct itself while the stage is still moving.
- 유사어: feedback-driven (일반 독자에게 더 쉬움), iterative (반복한다는 뜻만 있고 피드백은 암시)
- 반의어: open loop (피드백 없이 명령만 내보내는), one-shot (한 번에 끝내는)

## "as fast as the network and the GPU allow"
- 레지스터: technical, professional
- 출처: transcript:pm_notes [subagent report] (Dexter-1 발표문 인용)
- 맥락: 속도가 정해진 값이 아니라 환경에 달렸다고 말할 때(사양 설명, 기술 문서)
- 한국어: 네트워크와 GPU 가 받쳐 주는 만큼 빠르게
- 설명: 상한을 숫자 대신 조건으로 적는 틀입니다. `as + 형용사/부사 + as + 주어 + allow` 에서 주어가 둘이라 `allows` 가 아니라 `allow` 입니다. 주어를 바꿔 `as early as the schedule allows`, `as much as the budget allows` 로 넓게 씁니다.
- 예문: The export job writes files as fast as the disk and the network allow.
- 유사어: as fast as possible (조건을 밝히지 않음), limited only by the network (제약을 앞세움, 격식)
- 반의어: at a fixed rate (정해진 속도로)

## "built to be a manipulator for an LLM planner"
- 레지스터: professional, technical
- 출처: transcript:pm_notes [subagent report] (Dexter-1 발표문 인용)
- 맥락: 다른 용도로도 쓸 수 있지만 원래 설계 의도는 이것이라고 밝힐 때(제품 소개, 기술 문서)
- 한국어: LLM 이 계획을 세우면 손발 노릇을 하도록 만든 것
- 설명: 원문은 `"can be used on its own"` 을 먼저 말하고 `but it is "built to be ..."` 로 받습니다. 가능한 것과 의도한 것을 나누는 짝입니다. `built to + 동사원형` 은 설계 목적이고, `built for + 명사` 는 대상입니다. `manipulator` 는 로봇 팔처럼 실제로 움직이는 쪽.
- 예문: The script can run on its own, but it is built to be a step in the nightly pipeline.
- 유사어: designed to (가장 중립), intended as (격식, 뒤에 명사), meant to be (회화체)
- 반의어: repurposed as (원래 용도가 아닌데 돌려쓰는)

## "a preview of our approach, rather than a production-ready solution"
- 레지스터: professional
- 출처: transcript:pm_notes [subagent report] (Dexter-1 발표문 인용)
- 맥락: 공개는 하지만 아직 실무에 쓸 단계가 아니라고 기대치를 낮출 때(릴리스 글, 발표)
- 한국어: 바로 실무에 쓸 완성품이라기보다 우리 접근법을 미리 보여 주는 것
- 설명: 원문은 `consider Dexter-1 0.8B a preview of ...` 로, `consider A B` 는 "A 를 B 로 여기다"입니다. 사이에 `as` 를 넣지 않습니다. `rather than` 은 `not` 보다 부드럽게 뒤쪽을 물립니다. `production-ready` 는 실제 서비스에 올려도 될 만큼 검증된 상태.
- 예문: Please consider this build a preview of our approach, rather than a production-ready solution.
- 유사어: a proof of concept (가능성 확인용), an early look (회화체), not ready for prime time (구어, 조금 익살스러움)
- 반의어: battle-tested (실전에서 검증된), generally available (정식 출시된)

## "not yet reliable at knowing when to stop"
- 레지스터: professional, conversational
- 출처: transcript:pm_notes [subagent report] (Dexter-1 한계 항목)
- 맥락: 기능은 되지만 믿고 맡길 수준은 아니라고 말할 때(한계 고지, 리뷰)
- 한국어: 언제 멈춰야 하는지 아직 안정적으로 판단하지 못합니다.
- 설명: `reliable at + -ing` 는 "어떤 일을 꾸준히 해내는"입니다. `not` 에 `yet` 을 붙여 앞으로 나아질 여지를 남겼습니다. `bad at` 으로 쓰면 평가가 되고 `not yet reliable at` 으로 쓰면 현황 보고가 됩니다.
- 예문: The model finds buttons well, but it is not yet reliable at reading small numbers.
- 유사어: still hit-or-miss at (회화체, 될 때도 안 될 때도), inconsistent at (중립)
- 반의어: dependable at (믿을 만한), consistently good at (한결같이 잘하는)

## "which the model was not trained to deal with"
- 레지스터: conversational, technical
- 출처: transcript:pm_notes [subagent report] (Dexter-1 한계 항목. 원문은 `which the model "was not trained to deal with."`)
- 맥락: 실패 원인이 능력 부족이 아니라 겪어 본 적 없는 조건임을 설명할 때
- 한국어: 모델이 다루도록 학습된 적이 없는
- 설명: 앞에 나온 `"700 ms+" round trip` 을 `which` 로 받습니다. 전치사 `with` 가 끝에 남은 꼴이라 빠뜨리기 쉽습니다. `deal with` 는 "처리하다, 감당하다"로 사람에게도 씁니다. 격식을 올리면 `handle` 입니다.
- 예문: The remote screen adds a one-second delay, which the model was not trained to deal with.
- 유사어: was never exposed to (겪은 적이 없음), can't cope with (감당을 못함, 구어), falls outside the training data (학술·기술)

## "quality is not great"
- 레지스터: conversational, casual
- 출처: transcript:pm_notes [subagent report] (원문은 `Some gestures may fail and quality is "not great."`)
- 맥락: 나쁘다는 말을 부드럽게 돌려 할 때(회의, 채팅, 솔직한 릴리스 글)
- 한국어: 품질이 썩 좋지는 않습니다.
- 설명: `bad` 를 피하고 `great` 를 부정했습니다. 겉으로는 "아주 좋지는 않다"지만 실제로는 "꽤 별로다"로 들립니다. 듣는 사람도 그렇게 알아듣습니다. 공식 보고서라면 `below expectations` 처럼 기준을 대는 편이 낫습니다.
- 예문: It runs on a laptop, but the response time is not great.
- 유사어: leaves something to be desired (격식, 완곡), so-so (구어, 그저 그런), underwhelming (기대에 못 미치는)
- 반의어: solid (탄탄한), surprisingly good (의외로 좋은)

## "No row shows it worse or equal."
- 레지스터: professional, technical
- 출처: transcript:pm_notes [subagent report] (Holo4 조사)
- 맥락: 표 전체를 훑고 예외가 하나도 없다고 보고할 때(벤치마크 요약, 데이터 리뷰)
- 한국어: 더 나쁘거나 같게 나온 행은 하나도 없습니다.
- 설명: `It is better in every row` 라고 하면 주장이 되고, `No row shows ...` 라고 하면 찾아봤는데 반례가 없었다는 보고가 됩니다. `shows it worse` 는 `show + 목적어 + 형용사` 로 "그것이 더 나쁜 것으로 나타내다"입니다. 바로 뒤에 `The margins are small` 을 붙여 과장을 막은 점도 볼 만합니다.
- 예문: No row shows the new version slower, although two results are nearly identical.
- 유사어: it comes out ahead in every row (회화체, 긍정문), without exception (격식, 부사구)
- 반의어: the results are mixed (결과가 엇갈리다)

## "The margins are small"
- 레지스터: professional
- 출처: transcript:pm_notes [subagent report] (Holo4 조사)
- 맥락: 이기긴 했지만 차이가 크지 않다고 덧붙일 때(보고서, 발표)
- 한국어: 격차가 작습니다.
- 설명: `margin` 은 이기고 진 두 값의 폭입니다. 여러 항목을 비교했으므로 복수로 썼고, 원문은 `small on OSWorld (85.2 vs 84.3)` 처럼 `on + 벤치마크` 로 이어집니다. 같은 배치의 다른 보고서에는 `margin is narrow` 도 나옵니다. "근소한 차로 이기다"는 `win by a narrow margin`.
- 예문: Our model wins on all three tests, but the margins are small.
- 유사어: the gap is narrow (중립), it's a close call (회화체), only marginally better (부사로 쓸 때)
- 반의어: by a wide margin (큰 차이로), it's not even close (구어, 비교가 안 됨)

## "trails only the strongest closed models on long workflows"
- 레지스터: professional
- 출처: transcript:pm_notes [subagent report] (Holo4 발표문 인용)
- 맥락: 지는 상대를 밝히면서도 순위가 높다는 인상을 줄 때(발표문, 경쟁 비교)
- 한국어: 긴 작업에서는 가장 강한 비공개 모델들에만 뒤집니다.
- 설명: `trail` 은 경주에서 뒤를 따라가는 그림입니다. `only` 하나가 "뒤진다"를 "이들 말고는 다 이긴다"로 바꿉니다. 홍보 문구에 흔한 꼴이라 읽을 때는 얼마나 뒤지는지 숫자를 같이 봐야 합니다. 보고서도 바로 뒤에 61.7% 대 81.8% 를 적어 두었습니다.
- 예문: Our team trails only the Seoul office in response time.
- 유사어: second only to (2위임을 밝힘), lags behind (뒤처진다, 부정적), falls short of (기준에 못 미치는)
- 반의어: leads (앞서다), outperforms (성능이 더 좋다)

## "in our harness, where no public score exists"
- 레지스터: professional, technical
- 출처: transcript:pm_notes [subagent report] (Holo4 표 각주 인용)
- 맥락: 공개된 값이 없어 직접 잰 값임을 각주로 밝힐 때(표 각주, 논문)
- 한국어: 공개 점수가 없는 경우 우리 실행 환경에서 잰 값
- 설명: `where` 는 장소가 아니라 "~인 경우에는"입니다. 표의 별표 하나에 측정 주체와 이유를 같이 담았습니다. `harness` 는 원래 말에 채우는 마구이고 소프트웨어에서는 모델이나 테스트를 얹어 돌리는 틀을 말합니다.
- 예문: Starred numbers were measured in our harness, where no public score exists.
- 유사어: measured in-house (직접 쟀다는 점만), if no published result is available (풀어 쓴 격식체)
- 반의어: as reported by the vendor (제조사가 발표한 값 그대로)

## "rejects near misses"
- 레지스터: technical
- 출처: transcript:pm_notes [subagent report] (Holo4 학습 과제 선별 기준)
- 맥락: 거의 맞은 답도 틀린 것으로 걸러낸다고 할 때(검증기, 테스트, 채점 기준)
- 한국어: 거의 맞은 답도 탈락시킨다.
- 설명: `near miss` 는 "아슬아슬하게 빗나감"입니다. 안전 분야에서는 사고가 날 뻔한 일, 채점에서는 정답에 가깝지만 틀린 답을 가리킵니다. 원문은 검증기의 조건 셋을 `fails on the untouched seed, passes the golden state, and rejects near misses` 로 나란히 세웠습니다.
- 예문: A good checker passes the correct answer and rejects near misses.
- 유사어: rules out almost-right answers (풀어 쓴 말), is strict about the exact result (회화체)
- 반의어: gives partial credit (부분 점수를 주다)

## "held-out, not used in training"
- 레지스터: technical
- 출처: transcript:pm_notes [subagent report] (Holo4 평가 항목 설명)
- 맥락: 평가 문제가 학습에 섞이지 않았다고 밝힐 때(논문, 벤치마크 설명)
- 한국어: 따로 빼 둔, 학습에 쓰지 않은
- 설명: `hold out` 은 "내놓지 않고 남겨 두다"이고 과거분사 `held-out` 이 형용사로 굳었습니다. 명사 앞에서 `a held-out set` 이 가장 흔합니다. 원문은 바로 뒤에 `not used in training` 을 붙여 용어를 모르는 독자도 알아듣게 했습니다.
- 예문: We report accuracy on a held-out set of 120 screens, not used in training.
- 유사어: unseen (모델이 본 적 없는), reserved for testing (일반 독자용)
- 반의어: in the training split (학습용 묶음에 든), leaked into training (학습에 새어 들어간)

## "CONFIRMED, with a qualifier."
- 레지스터: professional
- 출처: transcript:pm_notes [subagent report] (논문 수치 대조)
- 맥락: 사실은 맞지만 조건이 붙는다고 보고할 때(사실 확인, 리뷰 회신)
- 한국어: 확인됨. 단, 단서가 붙습니다.
- 설명: `qualifier` 는 말의 범위를 좁히는 단서입니다. `qualify` 에 "자격을 얻다" 말고 "조건을 달다"라는 뜻이 있습니다. 이 보고서는 `CONFIRMED`, `CONFIRMED, with a qualifier`, `PARTLY CONFIRMED`, `Half confirmed` 로 확인 정도를 네 단계로 나눴습니다. 판정을 먼저 적고 설명을 뒤에 두면 바쁜 사람도 첫 단어에서 답을 얻습니다.
- 예문: Confirmed, with a qualifier: the 80% pass rate holds only when the model gets three tries.
- 유사어: yes, but (회화체), true with one caveat (중립), subject to (계약·규정)
- 반의어: confirmed without reservation (조건 없이 확인된)

## "The upper ends of your ranges are NOT FOUND in the parts I read."
- 레지스터: professional
- 출처: transcript:pm_notes [subagent report] (원문은 `ranges` 뒤에 괄호로 수치가 들어감)
- 맥락: 받은 수치 가운데 일부를 원문에서 못 찾았다고 알릴 때(검증 보고)
- 한국어: 주신 범위의 위쪽 값은 제가 읽은 부분에는 없었습니다.
- 설명: 틀렸다고 하지 않고 못 찾았다고 했고, 그마저 `in the parts I read` 로 범위를 좁혔습니다. 안 읽은 곳에 있을 가능성을 열어 둔 것입니다. 범위의 위쪽 끝은 `the upper end`, 아래쪽 끝은 `the lower end` 입니다. `parts` 뒤에는 관계대명사 `that` 이 빠졌습니다.
- 예문: The upper end of your estimate does not appear in the sections I read.
- 유사어: I couldn't find the higher figures (회화체), the maximum values are not documented (문서에 없다고 단정)
- 반의어: the figures match the source (원문과 일치하다)

## "in the same order"
- 레지스터: professional, technical
- 출처: transcript:pm_notes [subagent report] (VerilogEval 수치 대조)
- 맥락: 앞서 나열한 조건 순서대로 값만 이어 적을 때(보고서, 메일)
- 한국어: 같은 순서로
- 설명: 원문은 GPT-4o 값 네 개에 조건을 하나하나 달고, RTL-Coder 는 `36.8%, 30.9%, 34.9%, 33.5% in the same order` 로 줄였습니다. 뜻은 `respectively` 와 가까우나 쓰임이 다릅니다. `respectively` 는 한 문장 안의 두 목록을 짝짓고, `in the same order` 는 앞 문장의 순서를 끌어옵니다.
- 예문: Line A took 12, 15, and 9 minutes on the three recipes; Line B took 14, 15, and 11 in the same order.
- 유사어: respectively (한 문장 안에서 짝지을 때, 격식), in that order (방금 말한 순서대로)
- 반의어: in reverse order (거꾸로), in no particular order (순서 없이)

## "the new slide is one further on"
- 레지스터: conversational
- 출처: transcript:pm_notes [assistant] (장표 렌더 확인 중 진행 보고)
- 맥락: 찾는 것이 바로 다음 자리에 있다고 알려 줄 때(화면을 같이 보며 말할 때)
- 한국어: 새 장표는 한 장 더 뒤에 있습니다.
- 설명: 원문 전체는 `Slide 20 is fine; the new slide is one further on.` 입니다. `one` 은 `one slide` 의 줄임이고 `further on` 은 진행 방향으로 더 간 곳입니다. 길 안내에도 그대로 씁니다. `the next slide` 라고 하면 "그다음 장"이라는 이름이 되고, `one further on` 은 지금 위치에서 얼마나 더 가야 하는지를 말합니다.
- 예문: That's the summary; the chart you want is two slides further on.
- 유사어: the next one along (영국식 회화), one slide later (중립), just after this one (평이)
- 반의어: one slide back (한 장 앞에)

## "The user has not yet been told the result."
- 레지스터: professional
- 출처: transcript:pm_notes [session summary] (대화 압축 요약의 현재 상태 항목)
- 맥락: 일은 끝났지만 보고가 남았다고 인수인계할 때(교대 메모, 업무 전달)
- 한국어: 사용자에게는 아직 결과를 알리지 않았습니다.
- 설명: `tell someone something` 을 수동태로 돌리면 사람이 주어가 되고 내용은 목적어로 남습니다. 그래서 `told about the result` 가 아니라 `told the result` 입니다. 현재완료에 `not yet` 을 넣어 "할 일로 남아 있다"를 전합니다. 누가 안 했는지는 말하지 않아 탓하는 느낌이 없습니다.
- 예문: The fix is live, but the customer has not yet been told the result.
- 유사어: hasn't been informed yet (격식), still needs to be told (할 일임을 강조, 회화체)
- 반의어: has already been notified (이미 통보받은)
