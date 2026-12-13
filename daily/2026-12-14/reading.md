# 2026-12-14 — 정독

문서 8개가 전부 한국어라 인용할 영어 단락은 대화에서 하나만 나왔습니다. 보조 에이전트에게 UpNote 공식 문서를 조사시킨 지시문이고, 번호 목록과 세부 질문은 건너뛰었습니다(건너뛴 자리는 `[...]`). 둘째는 오늘 물어본 화면 조작 모델 파인튜닝을 영어로 설명해 보는 모범 단락입니다.

## 단락 1

I need to know what official automation / integration options the UpNote note-taking app (getupnote.com) offers. Fetch these official pages and report only what they actually say: [...] Is there an official CLI? An official public API? An official MCP server or AI-agent "skill"? Answer yes/no for each, and quote or cite the page if yes. If the pages simply don't mention it, say "not mentioned on the pages fetched" rather than "does not exist". [...] Report which URLs loaded successfully and which failed. Keep it concise and factual; include the exact URL patterns verbatim.

**문법·구조**: 의뢰문이 "목적 → 자료 → 질문 → 답하는 방식 → 분량" 순서로 흐릅니다. 첫 문장만 `I need to know` 로 시작하는 평서문이고 나머지는 전부 명령문입니다. 첫 문장의 `what ... options the app offers` 는 간접의문문이라 `does the app offer` 가 아니라 평서문 어순을 씁니다. 가운데 질문 셋은 뒤로 갈수록 짧아집니다. `Is there an official CLI?` 다음부터 `Is there` 를 빼고 명사구만 남겼는데, 같은 틀이 반복될 때 영어는 이렇게 줄입니다. `Answer yes/no for each, and quote or cite the page if yes` 에서 `if yes` 는 `if the answer is yes` 의 축약입니다. 그다음 문장이 이 글의 중심입니다. `simply don't mention` 의 `simply` 는 "그냥 언급이 없을 뿐"이라는 뜻이고, 따옴표 속 두 답을 `rather than` 으로 맞세워 "못 찾음"과 "없음"을 가르게 합니다. `the pages fetched` 는 과거분사가 명사 뒤에 붙은 꼴입니다(`that were fetched` 생략). `Report which URLs loaded successfully and which failed` 는 `which` 를 두 번 써서 성공과 실패를 나눠 받겠다는 뜻이고, `load` 는 자동사라 수동태가 아닙니다. 마지막 문장은 세미콜론으로 주문 둘을 붙였습니다. 앞은 분량, 뒤는 정확성입니다.

**핵심 표현**:
- `report only what they actually say` — 문서에 적힌 것만 보고하라는 주문. `actually` 한 단어가 추측을 막습니다.
- `rather than "does not exist"` — 확인한 범위를 넘는 단정을 금지합니다. 조사 보고에서 가장 자주 무너지는 지점입니다.
- `verbatim` — 글자 그대로. 주소, 오류 메시지, 명령어처럼 한 글자가 중요한 것에 붙입니다.

**격식 짝**:
- refined: *Please confine your report to what the documentation explicitly states.* (작성)
- plain: *Just tell me what the pages actually say, nothing more.* (작성)
- refined: *Reproduce the URL patterns verbatim.* (작성)
- plain: *Copy the URLs exactly as they appear.* (작성)

<sub>출처: transcript:pm-notes-my-task [agent-prompt]</sub>

---

## 단락 2

Off-the-shelf GUI models handle standard buttons and dialogs well, but they struggle on dense professional screens. In particular, small icons without text labels are where accuracy drops, because the model has never seen what they mean. Before fine-tuning anything, check whether the equipment software exposes its UI elements; if it does, you can click the button without a model at all. If it does not, build an evaluation set of 200 to 400 in-house screenshots and measure a general-purpose VLM with prompts alone. Whatever it gets wrong becomes the fine-tuning target, rather than the whole screen. We found no public evaluation on real semiconductor tool screens, so the published numbers should be read as a rough guide, not a forecast. Even then, fine-tuning only improves where to click; deciding what to do next is a separate problem.

**문법·구조**: 첫 문장은 `but` 으로 잘 되는 것과 안 되는 것을 맞세워 글 전체의 틀을 잡습니다. 둘째 문장은 `In particular` 로 범위를 좁히고, `are where accuracy drops` 처럼 `where` 절을 보어로 써서 "정확도가 떨어지는 곳이 바로 여기"라고 짚습니다. `has never seen` 은 현재완료라 "지금까지 한 번도"가 됩니다. 셋째와 넷째 문장은 `if it does` / `If it does not` 로 갈림길을 나란히 놓았고, 여기서 `does` 는 앞의 `exposes its UI elements` 를 통째로 받습니다. `Before fine-tuning anything` 은 전치사 뒤 동명사입니다. 다섯째 문장의 주어 `Whatever it gets wrong` 은 "틀린 것은 무엇이든"이라는 명사절이고 단수 취급이라 동사가 `becomes` 입니다. 여섯째 문장은 `found no` 로 조사 결과를 말한 뒤 `so` 로 받아 `should be read as` 수동태로 읽는 법을 권합니다. 주어가 사람이 아니라 숫자여서 수동태가 자연스럽습니다. 마지막 문장은 `where to click` 과 `what to do next`, 두 `의문사 + to 부정사` 를 세미콜론 양쪽에 놓아 "위치"와 "계획"이 별개 문제임을 보여 줍니다.

**핵심 표현**:
- `off-the-shelf` — 손대지 않고 바로 쓰는 기성품. "기성 모델"을 말할 때 가장 흔한 형용사입니다.
- `with prompts alone` — 프롬프트만으로. 명사 뒤 `alone` 은 `only` 와 같은 뜻인데 위치가 뒤입니다.
- `a rough guide, not a forecast` — 대략의 참고치이지 예측은 아님. `A, not B` 로 기대 수준을 낮춥니다.

**격식 짝**:
- refined: *No public evaluation on production semiconductor tool interfaces was identified.* (작성)
- plain: *We couldn't find anyone who has tested this on real fab tool screens.* (작성)
- refined: *Fine-tuning improves grounding accuracy but leaves multi-step planning unaddressed.* (작성)
- plain: *Fine-tuning helps it click the right spot, but it still won't know what to do next.* (작성)

<sub>출처: 모범 단락(작성)</sub>
