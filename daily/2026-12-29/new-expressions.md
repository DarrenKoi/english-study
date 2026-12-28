# 2026-12-29 — 새 표현

오늘 배치는 문서 13개와 대화 기록 3개입니다. 문서는 파일 관리자 설계 묶음인데 본문이 모두 한국어라 고를 영어 문장이 없었습니다. 표현은 전부 pm_notes 의 대화 기록 하나에서 나왔습니다. 앞쪽 두 개는 모델 성능표 조사를 맡긴 요청문, 나머지는 그 답으로 온 보고문입니다. 이 보고문의 일부 표현(`No row shows it worse or equal`, `rejects near misses` 등)은 12월 16일에 이미 다뤄서 뺐습니다. 내가 쓴 한글이나 영어도, 한국어로 된 답변도 없어 코칭 카드는 만들지 않았습니다.

## "do not fill gaps from memory"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae 조사 요청문
- 맥락: 자료에 없는 내용을 기억으로 메우지 말라고 못 박을 때(조사·검토 지시, 격식)
- 한국어: 빈 곳을 기억으로 채우지 마라
- 설명: 원문은 `say "not stated on the page" when absent; do not fill gaps from memory` 입니다. 없을 때 쓸 말을 먼저 주고 하지 말 일을 뒤에 붙였습니다. `from memory` 는 "자료를 보지 않고 기억에 의지해서"이고 `recite a poem from memory` 처럼 관사 없이 씁니다.
- 예문: If a date is missing from the form, leave it blank and do not fill gaps from memory.
- 유사어: don't guess (구어, 짧고 직접적), do not supply missing details from recollection (격식)
- 반의어: fill in the blanks yourself (빈칸은 알아서 채워라)

## "where the page admits weakness"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae 조사 요청문
- 맥락: 홍보성 자료에서 스스로 약점을 인정한 대목을 찾을 때(비교 조사, 중립)
- 한국어: 페이지가 약점을 인정하는 대목
- 설명: `admit` 은 숨기고 싶은 것을 마지못해 인정한다는 느낌이 있습니다. `weakness` 를 관사 없이 쓰면 "약함"이라는 성질이고 `a weakness` 는 약점 하나입니다. 답하는 쪽은 `Admitted weakness` 라는 소제목으로 받았는데 과거분사가 명사를 꾸미는 꼴입니다.
- 예문: The most useful part of the brochure is where the company admits weakness in cold weather.
- 유사어: concedes a shortcoming (문어, 논쟁에서 한발 물러서는 느낌), owns up to a flaw (구어)
- 반의어: glosses over its weaknesses (약점을 얼버무리다)

## "was not in my fetch list, so its … details are unread"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 보고서 첫머리에서 보지 않은 자료와 그 이유를 밝힐 때(업무 보고, 중립)
- 한국어: 내가 받은 목록에 없어서 그 부분은 읽지 않았다
- 설명: 원문은 `The Holo4-35B-A3B model page was not in my fetch list, so its license and model-card details are unread.` 입니다. 이유를 앞에, 결과를 `so` 뒤에 뒀습니다. `unread` 는 상태만 말할 뿐 내용이 있는지 없는지는 판단하지 않습니다. `missing` 이라고 했다면 자료에 없다는 말로 들립니다.
- 예문: The appendix was not in my reading list, so its cost details are unread.
- 유사어: I wasn't asked to look at that one, so I haven't read it (회화), fell outside the scope of this review (격식)

## "unless noted"
- 레지스터: professional, technical
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 표나 목록 전체에 걸리는 기본값을 한 번만 적을 때(문서·도면·표의 머리말)
- 한국어: 따로 적지 않은 한
- 설명: 원문은 `source: https://… unless noted` 입니다. `unless it is noted otherwise` 에서 주어와 be 동사, `otherwise` 까지 떨어진 꼴입니다. 완전한 형태인 `unless otherwise noted` 가 더 흔하고 도면에서는 `UON` 으로 줄여 씁니다.
- 예문: All prices are in US dollars unless noted.
- 유사어: unless otherwise stated (격식, 계약서·논문), unless I say otherwise (회화)

## "a different, larger base, listed for reference"
- 레지스터: professional, technical
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 직접 비교 대상은 아니지만 참고로 함께 싣는 값임을 알릴 때(표 설명, 중립)
- 한국어: 더 큰 다른 기반 모델이며 참고용으로 실음
- 설명: `listed for reference` 는 `which is listed for reference` 에서 관계사와 be 동사를 뺀 꼴입니다. `for reference` 는 "나중에 찾아보거나 견줘 보라고"이고 관사가 없습니다. `different` 와 `larger` 사이의 쉼표는 두 형용사가 각각 `base` 를 꾸민다는 표시입니다.
- 예문: Last year's figures are listed for reference and are not part of this report.
- 유사어: just so you have something to compare it with (회화), included for comparison (비교가 목적일 때)

## "about three quarters are …"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 구성 비율을 정확한 숫자 대신 어림으로 말할 때(말·글 모두, 중립)
- 한국어: 약 4분의 3은 ~이다
- 설명: 원문은 `127B tokens. About three quarters are successful trajectories` 입니다. 동사의 수는 분수가 아니라 가리키는 명사를 따릅니다. 셀 수 있는 `tokens` 라서 `are` 이고, 몇 줄 뒤 `The rest (26%) is multimodal reasoning` 은 셀 수 없는 `reasoning` 쪽에 맞춰 `is` 가 됐습니다.
- 예문: We received 200 replies, and about three quarters are from existing customers.
- 유사어: roughly 75% (숫자를 앞세울 때), the bulk of (비율을 밝히지 않고 "대부분")
- 반의어: only a quarter (4분의 1밖에)

## "are merged back with equal weight"
- 레지스터: technical
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 갈라서 만든 결과를 같은 비중으로 다시 합칠 때(기술 설명)
- 한국어: 같은 비중으로 다시 합쳐진다
- 설명: 원문은 `The experts are merged back with equal weight and no further training.` 입니다. `back` 이 "원래 갈라져 나온 곳으로"를 더합니다. `with` 하나에 `equal weight` 와 `no further training` 이 함께 걸려 합치는 방식과 하지 않은 일을 한 번에 말합니다.
- 예문: The two survey samples are merged back with equal weight before the final score is computed.
- 유사어: averaged together (쉬운 말), combined in equal proportions (일반 문어)
- 반의어: split off (따로 떼어 내다)

## "cannot be determined"
- 레지스터: professional, technical
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 근거가 모자라 결론을 내지 못한다고 할 때(보고서·감정서, 격식)
- 한국어: 판단할 수 없다
- 설명: 원문은 `No base-model comparison is readable, so "worse or equal" cannot be determined for Holo3.` 입니다. 수동태라 "내가 못 했다"가 아니라 "이 자료로는 누가 해도 안 된다"로 읽힙니다. 앞에 이유를 붙여야 회피처럼 들리지 않습니다.
- 예문: The log file was deleted, so the exact time of the failure cannot be determined.
- 유사어: there's no way to tell (구어), is inconclusive (증거가 있으나 한쪽으로 기울지 않을 때)
- 반의어: has been established (사실로 확인되었다)

## "neither page makes a statement about …"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 자료 둘을 다 봤는데 언급이 없다고 보고할 때(조사 보고, 격식)
- 한국어: 두 페이지 모두 ~에 관한 언급이 없다
- 설명: `neither` 뒤에는 단수 명사와 단수 동사가 와서 `neither page makes` 입니다. `both pages do not` 은 "둘 다 그런 것은 아니다"로도 읽히니 둘 다 부정하려면 `neither` 를 씁니다. 셋 이상이면 `none of the pages` 입니다.
- 예문: Neither contract makes a statement about late fees.
- 유사어: neither one says anything about it (회화), both are silent on (격식, 규정·계약서)
- 반의어: both pages spell out (두 페이지 모두 분명히 적다)

## "as measured by …"
- 레지스터: professional, technical
- 출처: transcript:pm-notes c3e7edae 조사 보고문에 인용된 각주
- 맥락: 수치를 누가, 또는 무엇으로 쟀는지 밝힐 때(표 각주·논문, 격식)
- 한국어: ~가 측정한 바로는 / ~로 재면
- 설명: 원문은 `Base numbers are "as measured by Qwen for the Qwen3.8 release."` 입니다. 여기서는 `by` 뒤가 잰 사람입니다. `as measured by response time` 처럼 잣대가 오는 쓰임도 흔하니 뒤의 명사를 보고 가리세요.
- 예문: Customer satisfaction, as measured by our yearly survey, has improved.
- 유사어: according to (출처를 넓게 밝힘, 측정이 아니어도 됨), going by (구어, "~로 보면")

## "handles known interfaces well"
- 레지스터: conversational, professional
- 출처: transcript:pm-notes c3e7edae 조사 보고문에 인용된 블로그 문장
- 맥락: 익숙한 범위에서는 잘한다고 평가할 때(제품·사람 평가, 중립)
- 한국어: 아는 화면은 잘 다룬다
- 설명: `handle … well` 은 도구와 사람에 모두 씁니다. 칭찬이지만 `known` 이 범위를 좁힙니다. 원문도 처음 보는 맞춤 소프트웨어는 `the next step` 이라고 이어 가니, 모르는 화면은 아직이라는 말이 숨어 있습니다.
- 예문: The new assistant handles routine questions well, but it struggles with complaints.
- 유사어: is good with (구어), performs reliably on (보고서)
- 반의어: struggles with (~에 애를 먹다)

## "are reported from original source material"
- 레지스터: professional
- 출처: transcript:pm-notes c3e7edae 조사 보고문에 인용된 표 설명
- 맥락: 직접 잰 값이 아니라 원자료에서 옮긴 값임을 표시할 때(표 각주, 격식)
- 한국어: 원자료에 실린 값을 옮긴 것이다
- 설명: 원문은 `Baseline numbers are evaluated by H; starred numbers are reported from original source material.` 입니다. 세미콜론 양쪽이 같은 수동태라 "우리가 잰 것"과 "옮긴 것"이 바로 대비됩니다. `starred` 는 별표를 단 것이라는 말입니다.
- 예문: The figures in the last column are reported from original source material and were not checked by us.
- 유사어: taken from the original (쉬운 말), quoted from (문장이나 값을 그대로 옮길 때)
- 반의어: measured in-house (자체 측정한)

## "is kept only if …"
- 레지스터: technical, professional
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 걸러 내는 조건을 늘어놓을 때(선별 기준·규칙 설명, 중립)
- 한국어: ~일 때만 남긴다
- 설명: 원문은 `A task is kept only if its verifier fails on the untouched seed, passes the golden state, and rejects near misses, and an agent solved it through the real interface.` 입니다. 앞의 세 동사는 주어가 모두 `its verifier` 이고 마지막 `and` 뒤에서 주어가 `an agent` 로 바뀝니다. `only if` 는 이 조건이 없으면 탈락이라는 말이고 `if` 만 쓰면 다른 길로도 남을 수 있습니다.
- 예문: A photo is kept only if it is sharp and everyone's eyes are open.
- 유사어: we only keep the ones that … (회화), is retained provided that … (격식)
- 반의어: is discarded unless … (~가 아니면 버린다)

## "but that is a different base"
- 레지스터: professional, conversational
- 출처: transcript:pm-notes c3e7edae 조사 보고문
- 맥락: 숫자를 알려 주면서 기준이 달라 그대로 견주면 안 된다고 덧붙일 때(보고·회의, 중립)
- 한국어: 다만 그건 다른 기반 모델이다
- 설명: 원문은 `Below Qwen3.8-27B on most rows (see A), but that is a different base.` 입니다. 앞에서 불리한 사실을 말하고 `but` 뒤에서 해석에 제동을 겁니다. 여기 `base` 는 파인튜닝의 바탕이 된 모델입니다. `base` 자리에 `team`, `year`, `test` 를 넣으면 일상에서도 바로 쓸 수 있습니다.
- 예문: Sales look lower than in the March report, but that is a different region.
- 유사어: but that's not a fair comparison (구어, 판단까지 말함), which uses a different baseline (격식)
