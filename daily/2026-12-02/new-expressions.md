# 2026-12-02 — 새 표현

오늘 배치는 대화 기록 세 건입니다. ARC TF 장표 순서를 Codex와 검토한 대화, 어제 학습 배치를 처리한 대화, GitLab 문서 조사를 맡긴 서브에이전트 지시문이에요. 대화 본문은 한국어라 영어는 세 군데서 나왔습니다. 서브에이전트에게 준 조사 지시문, Herdr 스킬 설명서, 도구 안내문(computer-use·Desktop Commander)입니다. Herdr와 computer-use 문장은 예전에 많이 뽑아 둬서 겹치지 않는 것만 골랐습니다.

## "mark anything you couldn't confirm as unconfirmed"
- 레지스터: professional
- 출처: transcript:pm-notes (GitLab 조사 서브에이전트 지시문 — "Report only what the pages say; mark anything you couldn't confirm as unconfirmed.")
- 맥락: 조사·검토를 맡기면서 확인 못 한 내용은 숨기지 말고 표시하라고 요구할 때(업무 지시·글)
- 한국어: 확인하지 못한 것은 '미확인'으로 표시해 주세요
- 설명: `mark A as B` 는 "A에 B라는 딱지를 붙이다"입니다. `anything you couldn't confirm` 은 관계대명사 `that` 이 빠진 꼴이고, `anything` 을 써서 "하나라도 있으면 전부"라는 범위를 줍니다. 동사 `confirm` 과 딱지 `unconfirmed` 가 짝을 이뤄 한 번 들으면 기억에 남아요.
- 예문: Please review the vendor list and mark anything you couldn't confirm as unconfirmed so we know what still needs a phone call.
- 유사어: flag anything you couldn't verify (flag 는 눈에 띄게 알리라는 느낌), note which items remain unverified (격식 보고서), put a question mark next to anything you're not sure about (구어)
- 반의어: state it as fact, sign off on it

## "Report only what the pages say"
- 레지스터: professional
- 출처: transcript:pm-notes (GitLab 조사 서브에이전트 지시문)
- 맥락: 추측이나 배경지식을 섞지 말고 자료에 적힌 것만 전하라고 선을 그을 때(조사 위임·업무 지시)
- 한국어: 페이지에 적힌 내용만 보고하세요
- 설명: `only` 가 `what the pages say` 바로 앞에 놓여 범위를 좁힙니다. 영어는 문서·표지판·화면이 `say` 한다고 말해요(`The sign says no parking`). `what + 주어 + 동사` 명사절이 목적어 자리에 통째로 들어간 구조입니다.
- 예문: Report only what the logs say, and leave your theory about the root cause for the meeting.
- 유사어: stick to what the source says (구어·회의), limit your summary to the documented facts (격식), don't read anything into it (추측 금지를 강조하는 구어)
- 반의어: fill in the gaps yourself, read between the lines

## "with the URL each fact came from"
- 레지스터: professional, technical
- 출처: transcript:pm-notes (GitLab 조사 서브에이전트 지시문 — "answer concisely (bullet list, with the URL each fact came from)")
- 맥락: 답마다 출처를 붙여 달라고 형식을 지정할 때(조사 요청·리뷰 요청)
- 한국어: 사실마다 그 출처 URL을 붙여서
- 설명: `the URL (that) each fact came from` 입니다. 전치사 `from` 이 문장 끝에 남는 꼴이 구어·업무 영어에서는 기본이에요. `from which each fact came` 은 논문 투입니다. `each` 는 하나하나 따로 붙이라는 뜻을 담습니다.
- 예문: Send me the three numbers with the dashboard each one came from, so I can double-check them later.
- 유사어: with a source link for each fact (가장 평이), citing the source of each claim (격식·학술), and tell me where you got each one (구어)

## "as stated on docs.gitlab.com"
- 레지스터: professional
- 출처: transcript:pm-notes (GitLab 조사 서브에이전트 지시문 — "give the required tier on Self-Managed as stated on docs.gitlab.com")
- 맥락: 내 해석이 아니라 공식 문서에 적힌 그대로라고 근거를 밝힐 때(글·보고·지시문)
- 한국어: docs.gitlab.com 에 명시된 대로
- 설명: `as (it is) stated` 에서 `it is` 가 빠진 굳은 꼴입니다. 웹사이트·페이지 위는 `on`, 문서·계약서 안은 `in` 을 써요(`as stated in the contract`). `as mentioned` 보다 "공식적으로 적혀 있다"는 무게가 실립니다.
- 예문: The free plan allows five users, as stated on the pricing page.
- 유사어: according to the docs (가장 흔함·중립), per the documentation (업무 메일 투), like it says on the site (구어)

## "Is there any non-admin way for a regular user to see …?"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes (GitLab 조사 서브에이전트 지시문 — "Is there any non-admin way (API or UI) for a regular user on self-managed to see the instance's license tier")
- 맥락: 권한이 없는 상태에서 뭔가 확인하거나 할 방법이 있는지 물을 때(동료·지원팀·포럼)
- 한국어: 일반 사용자가 관리자 권한 없이 …을 볼 방법이 있나요?
- 설명: `a way for A to B` 는 "A가 B할 방법"입니다. `for + 사람` 이 to부정사의 의미상 주어예요. `any` 를 넣으면 "하나라도"라는 뉘앙스가 붙어 방법이 없을지도 모른다는 짐작이 드러납니다. `non-admin` 처럼 `non-` 을 붙여 형용사를 즉석에서 만드는 것도 기술 영어의 흔한 버릇입니다.
- 예문: Is there any way for a contractor to see the build logs without getting full repo access?
- 유사어: Can a regular user see … without admin rights? (더 직설적), How would a non-admin check …? (방법을 바로 묻기), Is it possible for … to … (격식)

## "Focus on ones available on Self-Managed."
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (GitLab 조사 서브에이전트 지시문)
- 맥락: 긴 목록 가운데 내 상황에 해당하는 것만 봐 달라고 범위를 좁힐 때(업무 지시·채팅)
- 한국어: Self-Managed 에서 쓸 수 있는 것 위주로 봐 주세요
- 설명: `ones` 가 앞 문장의 `features` 를 받습니다. 격식을 차리면 `the ones` 지만 지시문·메모에서는 관사를 자주 떨어뜨려요. `available on + 플랜/플랫폼` 은 그대로 외워 두면 좋습니다(`available on the free tier`, `available on Windows`).
- 예문: There are forty settings in that panel, so focus on the ones that affect performance.
- 유사어: concentrate on (조금 더 격식), stick to (범위를 벗어나지 말라는 느낌), prioritize (우선순위만 높이고 나머지도 봄)
- 반의어: cover everything, don't leave anything out

## "may differ from what you expect"
- 레지스터: professional
- 출처: transcript:pm-notes (computer-use 안내문 — "the user's setup or app version may differ from what you expect")
- 맥락: 상대의 가정이 실제와 다를 가능성을 부드럽게 경고할 때(문서·안내문)
- 한국어: 예상과 다를 수 있다
- 설명: `differ from` 은 `be different from` 의 문어체 동사형입니다. `may` 로 가능성만 말해 단정하지 않아요. `what you expect` 는 명사절로 "당신이 예상하는 것"입니다. 릴리스 노트나 주의 문구에서 자주 보입니다.
- 예문: Results on production data may differ from what you saw in the demo.
- 유사어: might not be what you expect (구어), may not match your assumptions (가정이 틀릴 수 있음을 직접 지적), your mileage may vary (속어에 가까운 관용구)
- 반의어: is exactly what you'd expect, matches the docs

## "Absolute paths are generally the most reliable"
- 레지스터: technical
- 출처: transcript:pm-notes (Desktop Commander 안내문 — "Absolute paths are generally the most reliable because relative paths depend on the active working directory.")
- 맥락: 강제 규칙이 아니라 권장 사항을 이유와 함께 적을 때(기술 문서)
- 한국어: 대체로 절대 경로가 가장 안전하다
- 설명: `generally` 한 단어가 "예외는 있지만 보통은"을 담습니다. 명령문(`Use absolute paths`) 대신 사실 서술로 권장하는 문서 화법이에요. 뒤에 `because` 절로 이유를 바로 붙여 설득력을 채웁니다. `depend on` 은 "~에 따라 달라진다"입니다.
- 예문: Explicit column names are generally the most reliable because column order can change between exports.
- 유사어: are usually your safest bet (구어), tend to be more robust (기술 문서), are preferred (규칙에 가까운 격식)
- 반의어: are fragile, are error-prone

## "define the operational boundaries"
- 레지스터: professional, technical
- 출처: transcript:pm-notes (Desktop Commander 안내문 — "allowedDirectories and each tool's schema, annotations, and documented constraints define the operational boundaries.")
- 맥락: 어디까지 해도 되는지 정하는 주체가 무엇인지 밝힐 때(정책·설계 문서, 격식)
- 한국어: 운영 범위(해도 되는 한계)를 규정한다
- 설명: `boundaries` 는 넘으면 안 되는 선입니다. `operational` 이 붙어 "실제로 동작할 수 있는 범위"가 돼요. 주어 자리에 설정값·제약 같은 사물이 오는 무생물 주어 문장이라 한국어로는 "~에 따라 범위가 정해진다"로 풀어야 자연스럽습니다.
- 예문: The service agreement and the data policy together define the operational boundaries for the pilot.
- 유사어: set the limits (평이), draw the line (구어·관용), delimit the scope (학술·법률 투)
- 반의어: leave it open-ended

## "ends it early"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes (Desktop Commander 안내문 — "stop_search ends it early.")
- 맥락: 다 끝나기 전에 중간에서 끊는다고 말할 때(일상·기술 모두)
- 한국어: 일찍(도중에) 끝낸다
- 설명: `early` 는 "예정보다 먼저"입니다. 회의·통화·작업 어디에나 붙어요(`leave early`, `wrap up early`). 기술 영어에서 `terminate prematurely` 라고 쓸 자리를 세 단어로 줄인 평이한 표현입니다.
- 예문: If the first ten rows already look wrong, press Ctrl+C and end the run early.
- 유사어: cut it short (구어, 아쉬움이 섞임), abort (기술·급한 중단), terminate prematurely (격식·로그 문구)
- 반의어: let it run to completion, see it through

## "Use the read source that matches the task"
- 레지스터: technical, professional
- 출처: transcript:pm-notes (Herdr 스킬 설명서)
- 맥락: 선택지가 여럿일 때 용도에 맞는 것을 고르라고 안내할 때(기술 문서·가이드)
- 한국어: 작업에 맞는 읽기 소스를 고르세요
- 설명: `match` 는 "~와 어울리다, 들어맞다"이고 전치사 없이 목적어를 바로 받습니다(`match with` 라고 쓰지 않아요). `the + 명사 + that matches the task` 는 도구·모델·형식 어디에나 갈아 끼울 수 있는 틀입니다.
- 예문: Pick the chart type that matches the question you're trying to answer.
- 유사어: the one that fits the job (구어), the appropriate X for the task (격식), whichever suits the task best (선택지가 열려 있음을 강조)

## "when colors and terminal styling are evidence"
- 레지스터: technical
- 출처: transcript:pm-notes (Herdr 스킬 설명서 — "Use `--format ansi` when colors and terminal styling are evidence. Otherwise use text.")
- 맥락: 겉모습 자체가 판단 근거가 되는 경우를 조건으로 걸 때(기술 문서)
- 한국어: 색과 터미널 스타일이 판단 근거가 될 때는
- 설명: `evidence` 는 셀 수 없는 명사라 주어가 복수여도 `are evidences` 가 아니라 `are evidence` 입니다. "X가 곧 증거다"를 `X is evidence` 로 간단히 말해요. 바로 뒤 `Otherwise use text.` 가 나머지 경우를 한 문장으로 닫습니다.
- 예문: Keep the original timestamps when the order of events is evidence.
- 유사어: when X matters (가장 평이), when X carries meaning (정보가 담겼다는 뉘앙스), when X is part of the proof (구어)
- 반의어: when X is just decoration

## "See the full URL before following any link."
- 레지스터: professional
- 출처: transcript:pm-notes (computer-use 안내문 — Link safety)
- 맥락: 보안 수칙을 짧은 명령문으로 적을 때(안내문·교육 자료)
- 한국어: 링크를 따라가기 전에 전체 URL을 확인하라
- 설명: 링크는 `click` 만 하는 게 아니라 `follow` 합니다(따라가다). `before + -ing` 로 순서를 못 박았고, `any link` 의 `any` 는 "어떤 링크든 예외 없이"예요. 수칙 문장은 이렇게 동사 원형으로 시작해 한 줄로 끝내는 게 정석입니다.
- 예문: Check the sender's address before opening any attachment.
- 유사어: Check where a link goes before you click it (구어), Verify the destination prior to opening any link (격식), Hover before you click (표어형)

## "awaiting user decision"
- 레지스터: professional
- 출처: transcript:pm-notes (세션 메모 — "force-push scrub awaiting user decision")
- 맥락: 내 손을 떠나 상대의 결정을 기다리는 상태라고 상태란·메모에 적을 때(이슈 트래커·보고)
- 한국어: 사용자 결정 대기 중
- 설명: `await` 는 `wait for` 의 격식형이고 전치사 없이 목적어를 받습니다(`await for` 는 틀림). 메모·상태 표시에서는 `is` 를 떼고 `awaiting + 명사` 만 씁니다. 같은 배치에 `await admin confirmation` 도 나왔어요.
- 예문: The migration script is ready and tested, awaiting a go-ahead from the database team.
- 유사어: pending user decision (상태 라벨로 가장 흔함), waiting on the user (구어), on hold until the user decides (풀어 쓴 꼴)
- 반의어: decided, signed off

## "unless the user asked to switch context"
- 레지스터: conversational, technical
- 출처: transcript:pm-notes (Herdr 스킬 설명서 — "Use `--no-focus` for background work unless the user asked to switch context.")
- 맥락: 하던 일에서 다른 일로 주의를 옮기는 것을 말할 때(개발자 대화·문서)
- 한국어: 사용자가 맥락 전환을 요청한 경우가 아니라면
- 설명: `switch context` 는 운영체제 용어에서 왔지만 사람에게도 씁니다(`Context switching kills my focus`). `unless` 는 "~가 아니라면"이라 기본 동작을 먼저 말하고 예외를 뒤에 다는 문서 구조와 잘 맞아요.
- 예문: I try not to switch context in the morning, so I answer messages after lunch.
- 유사어: change focus (평이), jump to something else (구어), shift gears (관용구, 분위기·속도 전환까지 포함)
- 반의어: stay on task, stay in the flow
