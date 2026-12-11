# 2026-12-12 — 코칭

## 한글→영어

### 카드 1 — 파인튜닝은 효과가 없다고 이해했다   (내가 쓴 한글)
- 내가 쓴 한글: "도메인 지식을 파인 튜닝에 넣는 것은 효과가 없다는 것이고 대신에 RAG를 고도화 하는게 맞는 걸로 인지했어."   (출처: transcript:[user] pm-notes)
- 자연스러운 영어: *My takeaway is that baking domain knowledge into the model through fine-tuning doesn't work, and that we should invest in better RAG instead.*
- 왜 이렇게: "인지했어"를 `I recognized` 로 옮기면 어색합니다. 문서를 읽고 얻은 결론은 `My takeaway is that ...` 이나 `The way I read it, ...` 이 맞습니다. "지식을 파인튜닝에 넣다"는 `bake X into the model` 이 업계에서 흔히 쓰는 그림이고 중립적으로는 `inject domain knowledge via fine-tuning` 입니다. "고도화"는 `advance` 보다 `improve`, `invest in better RAG`, `build out the RAG pipeline` 처럼 풀어야 자연스럽고, "대신에"는 문장 끝 `instead` 로 보냅니다. `that` 절 두 개를 `and that` 으로 이으면 둘 다 내 이해라는 점이 분명해집니다.

### 카드 2 — 내가 이해한 게 맞아?   (내가 쓴 한글)
- 내가 쓴 한글: "내가 이해하는게 맞아?"   (출처: transcript:[user] pm-notes)
- 자연스러운 영어: *Am I reading that right?* / *Is my understanding correct?*
- 왜 이렇게: 문서를 읽고 확인받는 자리면 `Am I reading that right?` 가 가장 입말답습니다. `Is my understanding correct?` 는 메일이나 회의에 맞는 한 단계 위 격식입니다. 앞에 요약을 먼저 말한 뒤라면 `Did I get that right?` 도 됩니다. `Is it right what I understand?` 같은 직역 어순은 피합니다.

### 카드 3 — 조사를 더 해줘   (내가 쓴 한글)
- 내가 쓴 한글: "SEM 이미지 시각 지시 학습에 대해서 조사를 더 해줘 (OASIS POSTECH, 삼성전자) 내용을 더 알고 싶고"   (출처: transcript:[user] pm-notes)
- 자연스러운 영어: *Can you dig deeper into visual instruction tuning for SEM images? I'd like to know more about OASIS, the POSTECH and Samsung Electronics work.*
- 왜 이렇게: "조사를 더 해줘"는 `research more about` 보다 `dig deeper into` 나 `look further into` 가 자연스럽습니다. 이미 한 번 다룬 주제를 더 파 달라는 뜻이 `deeper`, `further` 에 들어 있습니다. "시각 지시 학습"은 정해진 용어 `visual instruction tuning` 을 쓰고 대상은 `for SEM images` 로 뒤에 붙입니다. 괄호 속 메모는 영어에서 동격으로 풀어 `OASIS, the POSTECH and Samsung Electronics work` 라고 하면 "그 두 곳이 한 연구"로 읽힙니다. "알고 싶고"는 `I want to know` 보다 `I'd like to know more about` 이 부탁하는 말투에 맞습니다.

### 카드 4 — 비슷한 사례가 있는지도   (내가 쓴 한글)
- 내가 쓴 한글: "비슷한 사례가 있는 지도 조사해줘"   (출처: transcript:[user] pm-notes)
- 자연스러운 영어: *Also check whether there are any similar cases.* / *And see if anyone else has done something similar.*
- 왜 이렇게: "~는지도"의 "도"는 문두 `Also` 가 받습니다. "있는지"는 간접의문문이라 `whether there are` (글) 나 `if there are` (말) 를 쓰고 `any` 를 넣어 "하나라도"의 느낌을 살립니다. 연구 사례를 찾는 맥락에서는 `similar cases` 보다 `similar work`, `comparable studies` 가 더 정확할 때가 많습니다. 둘째 문장은 사람을 주어로 세운 회화체입니다.

### 카드 5 — 결론보다 조금 강하게 잡았다   (고급 한글 · 번역)
- 한글 원문: "큰 방향은 맞습니다. 다만 \"효과가 없다\"와 \"RAG만 고도화\"는 문서의 결론보다 조금 강하게 잡으신 것입니다."   (출처: transcript:[assistant] pm-notes)
- 자연스러운 영어: *You have the general direction right. But "doesn't work" and "just improve RAG" go a bit further than what the document actually concludes.*
- 번역 포인트: "큰 방향은 맞다"는 `You have the general direction right` 로 `have + 목적어 + right` 틀을 씁니다. `Broadly, yes.` 로 줄여도 됩니다. "강하게 잡았다"를 `grasped strongly` 로 옮기면 뜻이 안 통하고, 주장이 근거보다 멀리 나갔다는 `go further than` 이나 `overstate` 가 맞습니다. 상대의 이해를 고쳐 주는 자리라 `a bit` 과 `actually` 로 수위를 낮췄습니다.

### 카드 6 — 지식은 색인에, 행동은 가중치에   (고급 한글 · 번역)
- 한글 원문: "문서의 한 줄 결론은 \"지식은 색인에, 행동은 가중치에\"입니다. 지식은 RAG로 넣고, 파인튜닝은 그 지식을 다루는 행동(검색, 인용, 거절, 형식, 도구 호출)을 가르치는 데 씁니다."   (출처: transcript:[assistant] pm-notes)
- 자연스러운 영어: *The document's one-line conclusion is "knowledge in the index, behavior in the weights." Knowledge goes in through RAG; fine-tuning is for teaching the model how to handle that knowledge: retrieving, citing, refusing, formatting and calling tools.*
- 번역 포인트: 한국어 대구 "~은 ~에, ~은 ~에"는 동사 없는 `A in X, B in Y` 로 옮겨야 구호의 리듬이 남습니다. "넣고"는 `put` 대신 `goes in through RAG` 로 지식을 주어에 세웠고, 세미콜론으로 두 절을 맞세웠습니다. "~하는 데 씁니다"는 `is for + 동명사` 가 가장 짧습니다. 괄호 속 명사 나열은 영어에서 동명사로 바꿔야 "행동"이라는 말과 맞습니다.

### 카드 7 — 오른 것은 주로 특이도   (고급 한글 · 번역)
- 한글 원문: "오른 것은 주로 특이도입니다. 결함을 더 잘 찾게 된 것보다 정상을 결함이라고 부르지 않게 된 효과가 큽니다."   (출처: transcript:[assistant] pm-notes)
- 자연스러운 영어: *Most of the gain is in specificity. The model didn't get much better at finding defects; it mostly stopped calling normal images defective.*
- 번역 포인트: "오른 것은"을 `What rose is` 로 직역하지 않고 `Most of the gain is in X` 로 향상분이 어디 있는지를 말합니다. 둘째 문장의 "~보다 ~효과가 큽니다" 비교는 `rather than` 한 문장으로도 되지만, 세미콜론으로 "이건 아니고; 이거다" 두 절로 쪼개면 대비가 더 또렷합니다. "정상을 결함이라고 부르다"는 `call A B` 5형식 그대로 `calling normal images defective` 입니다.

### 카드 8 — 겉모양만 흉내 낸다   (고급 한글 · 번역)
- 한글 원문: "합성은 겉모양만 흉내 내고 장비별 잡음, 대전(charging), 스캔 왜곡은 담지 못했습니다."   (출처: transcript:[assistant] pm-notes)
- 자연스러운 영어: *The synthetic defects only mimic the surface appearance; they don't capture tool-specific noise, charging or scan distortion.*
- 번역 포인트: "흉내 내다"는 `mimic` 이 중립이고 `imitate` 보다 기술 글에 잘 맞습니다. "담지 못했다"는 `capture` 가 정석입니다. 데이터나 모델이 현상을 담아낸다는 뜻으로 늘 쓰는 동사입니다. "장비별"은 `tool-specific` 으로, 반도체 현장에서 장비를 `tool` 이라 부르는 관행을 따랐습니다. 주어 "합성은"은 추상명사 `synthesis` 보다 결과물 `the synthetic defects` 로 세워야 `mimic` 과 어울립니다.

## 영어 다듬기

### 카드 9 — work with codex via herdr
- 내가 쓴 영어: "(work with codex via herdr)"   (출처: transcript:[user] pm-notes)
- 더 나은 표현: *Work with Codex through Herdr on this.* / *Loop in Codex via Herdr.*
- 왜: 문법 오류는 없습니다. 명령형으로 뜻이 다 통하고, 고유명사 `Codex`, `Herdr` 는 글에서는 대문자로 적습니다. `via` 는 경로·수단을 나타내는 조금 딱딱한 전치사라 입말에서는 `through` 가 편합니다. 끝에 `on this` 를 붙이면 "이 조사 건을 같이"로 범위가 잡힙니다. `loop in` 은 "그 사람도 이 일에 끼워라"는 업무 구어이고, 역할을 정해 주려면 `Have Codex cross-check the findings via Herdr.` 처럼 시킬 일을 동사로 밝힙니다.
