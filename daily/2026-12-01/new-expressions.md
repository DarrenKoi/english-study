# 2026-12-01 — 새 표현

오늘 배치는 skewnono_v3_nuxt 문서 14편과 대화 기록 두 건입니다. 문서는 데이터 테이블 스키마, provider 선택 규칙, VeritySEM·Provision 적재 준비 메모인데 본문이 모두 한국어라 영어는 거의 없었어요. 그래서 표현은 대부분 archify 스킬을 설치한 대화에서 나왔습니다. 어시스턴트의 설치 보고, 그리고 `find-skills` 스킬 설명서입니다. ponytail 규칙 원문도 배치에 다시 들어왔지만 예전에 다 뽑아 둔 문장이라 건너뛰었습니다.

## "can't take global installs"
- 레지스터: technical, conversational
- 출처: transcript:pm-notes (archify 설치 보고 — "the installer also tried to set it up for PromptScript, which can't take global installs")
- 맥락: 어떤 도구·시스템이 특정 방식의 입력이나 설정을 "받아 주지 않는다"고 가볍게 말할 때(구어·기술 채팅)
- 한국어: 전역 설치를 지원하지 않는다 / 전역 설치는 못 받는다
- 설명: 여기서 `take` 는 "받아들이다, 수용하다"입니다. `This port can't take 240V`, `The form won't take my card` 처럼 기계나 시스템이 무엇을 견디거나 받아 주는지 말할 때 원어민이 아주 자주 써요. `doesn't support` 보다 한결 구어적입니다.
- 예문: The old build server can't take more than two parallel jobs, so the nightly run queues up after midnight.
- 유사어: doesn't support (중립·문서용), won't accept (거부 뉘앙스가 조금 더 강함), isn't built for (설계상 안 맞음)
- 반의어: handles X fine, accepts X

## "Nothing else was affected."
- 레지스터: professional
- 출처: transcript:pm-notes (archify 설치 보고)
- 맥락: 오류나 사고를 보고한 직후 피해 범위가 거기서 끝났다고 못 박을 때(장애 보고·업무 메신저)
- 한국어: 다른 데는 영향이 없었습니다
- 설명: 오류를 먼저 말하고 바로 이 문장을 붙이면 듣는 사람이 "그래서 얼마나 큰 문제냐"를 묻기 전에 답이 됩니다. 수동태 `was affected` 가 자연스러운 이유는 무엇이 영향을 줬는지가 앞 문장에 이미 나왔고, 관심이 피해 대상 쪽에 있어서예요. 범위를 좁히고 싶으면 `Nothing else in the repo was affected.` 처럼 장소를 붙입니다.
- 예문: The migration failed on one table, but we rolled it back within minutes and nothing else was affected.
- 유사어: The impact was limited to X (격식, 장애 보고서), No other systems were impacted (격식), Everything else is fine (구어)
- 반의어: It had a knock-on effect on X, It cascaded to X

## "That could clash with your workflow."
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (archify 설치 보고 — "That could clash with your Artifact and Bento workflow.")
- 맥락: 새 도구·규칙이 상대가 이미 쓰는 방식과 부딪칠 수 있다고 미리 경고할 때(동료 대화·리뷰 코멘트)
- 한국어: 그게 지금 쓰시는 작업 방식과 충돌할 수 있어요
- 설명: `clash with` 는 원래 "맞부딪치다"이고 일정(`The meeting clashes with my dentist appointment`), 색(`That tie clashes with your shirt`), 의견에 두루 씁니다. `conflict with` 보다 구체적인 그림이 그려지는 말이라 회의에서 더 생생하게 들려요. `could` 로 가능성만 말해서 단정하지 않는 점도 같이 익혀 둘 만합니다.
- 예문: Turning on auto-format at save could clash with the linter rules your team already uses.
- 유사어: conflict with (중립·문서용), get in the way of (방해 쪽에 초점, 구어), be at odds with (격식, 방향이 어긋남)
- 반의어: fit in with, work well with

## "limit it to explicit requests"
- 레지스터: professional
- 출처: transcript:pm-notes (archify 설치 보고 — "To limit it to explicit requests, add the line ...")
- 맥락: 자동으로 일어나는 동작을 "요청할 때만" 일어나도록 범위를 좁히자고 제안할 때(설정 안내·설계 문서)
- 한국어: 명시적으로 요청할 때만 하도록 제한하다
- 설명: `limit A to B` 는 "A 를 B 범위로 한정하다"이고 `to` 뒤에 허용 범위가 옵니다. 문장 맨 앞에 `To + 동사원형` 목적 부정사를 두고 뒤에 명령문을 붙이면 "~하려면 이렇게 하세요"라는 안내문의 기본 틀이 됩니다. `explicit` 은 "누가 직접 말한"이라서 `implicit`(알아서 짐작한)과 짝을 이뤄요.
- 예문: We limited the export button to explicit requests from admins, so nobody triggers a full dump by accident.
- 유사어: restrict it to X (조금 더 딱딱함), only allow it when asked (구어), make it opt-in (제품 용어)
- 반의어: run it by default, make it opt-out

## "I haven't added it; tell me if you want it."
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (archify 설치 보고)
- 맥락: 제안만 하고 실행은 하지 않았음을 밝히며 결정권을 상대에게 넘길 때(업무 메신저·작업 보고)
- 한국어: 아직 넣지는 않았어요. 원하시면 말씀해 주세요
- 설명: 앞절은 현재완료 부정(`haven't added`)으로 "지금 시점까지 안 했다"는 상태를 분명히 합니다. 세미콜론 뒤 명령문은 짧지만 무례하지 않아요. 앞에서 이미 이유를 설명했기 때문입니다. 남의 설정을 함부로 바꾸지 않았다는 신호라 협업에서 신뢰를 쌓는 문장입니다.
- 예문: I drafted the reply to the vendor but haven't sent it; tell me if you want it to go out today.
- 유사어: Let me know if you'd like me to add it (더 공손), Your call (아주 짧은 구어), I've left that to you (결정권 강조)
- 반의어: I went ahead and added it

## "Watch out:"
- 레지스터: conversational
- 출처: transcript:pm-notes (archify 설치 보고의 글머리 "**Watch out:** its description says ...")
- 맥락: 보고나 안내 중간에 "이건 조심하세요"라고 주의 사항 하나를 튀어나오게 할 때(메신저·README 의 짧은 표지)
- 한국어: 주의할 점: / 조심하세요
- 설명: 원래는 "조심해!"라는 외침이지만 글에서는 굵게 쓴 꼬리표로 경고를 표시합니다. 같은 보고 안의 `One harmless error:`, `What it does:` 와 나란히 쓰여서 글머리 꼬리표가 읽는 사람의 눈을 이끄는 방식도 볼 수 있어요. 격식 문서에서는 `Note:` 나 `Caution:` 으로 바꿉니다.
- 예문: Watch out: the staging database is shared, so a cleanup script there wipes everyone's test data.
- 유사어: Heads-up: (구어, 미리 알려 둠), Caution: (격식·문서), Gotcha: (개발자 구어, 빠지기 쉬운 함정)

## "should be treated with skepticism"
- 레지스터: professional
- 출처: transcript:pm-notes (find-skills 스킬 — "A skill from a repo with <100 stars should be treated with skepticism.")
- 맥락: 출처나 수치를 그대로 믿지 말고 의심부터 하라고 권할 때(가이드라인·리뷰 문서, 격식)
- 한국어: 회의적으로 봐야 한다 / 곧이곧대로 믿으면 안 된다
- 설명: `treat X with Y` 는 "X 를 Y 의 태도로 대하다"입니다(`treat it with care`, `with caution`). 수동태 + `should` 를 써서 누가 의심할지는 빼고 규칙처럼 들리게 했어요. 미국식 철자는 `skepticism`, 영국식은 `scepticism` 입니다.
- 예문: Benchmark numbers published only by the vendor should be treated with skepticism until we reproduce them.
- 유사어: be taken with a grain of salt (구어 관용구), warrant caution (격식), be viewed critically (중립)
- 반의어: be taken at face value

## "based solely on"
- 레지스터: professional
- 출처: transcript:pm-notes (find-skills 스킬 — "Do not recommend a skill based solely on search results.")
- 맥락: 근거 하나만 보고 판단하지 말라고 할 때(지침·평가 기준, 격식)
- 한국어: ~만 보고, 오직 ~에만 근거해서
- 설명: `based on` 사이에 `solely` 를 끼워 "다른 근거 없이 그것만"을 강조합니다. 부정 명령(`Do not ... based solely on`)과 붙으면 "그것도 보되 그것만 보지는 마라"는 뜻이 됩니다. 구어에서는 `just because of` 로 풀어요.
- 예문: We don't rank candidates based solely on their test scores; the interview carries equal weight.
- 유사어: based only on (평이), purely on the basis of (격식), just because of (구어)
- 반의어: based on multiple factors, taking everything into account

## "Be cautious with anything under 100."
- 레지스터: conversational, professional
- 출처: transcript:pm-notes (find-skills 스킬 — 설치 수 기준)
- 맥락: 기준선을 숫자로 정해 그 아래는 조심하라고 짧게 말할 때(가이드·구두 조언)
- 한국어: 100 미만이면 뭐든 조심하세요
- 설명: `anything under 100` 은 "100 미만인 건 무엇이든"이라는 압축 표현입니다. `anything over/under/below + 수치` 로 기준선을 아주 짧게 그어요. `be cautious with` 는 대상을 다룰 때 조심하라는 뜻이고 `be cautious about` 은 행동·결정에 쓰는 경향이 있습니다(`be cautious about promising dates`).
- 예문: Prefer packages with recent releases, and be cautious with anything that hasn't been updated in two years.
- 유사어: Be careful with X (평이), Approach X with caution (격식), Think twice about X (구어)
- 반의어: X is a safe bet

## "a common enough task that a skill likely exists"
- 레지스터: conversational
- 출처: transcript:pm-notes (find-skills 스킬 — "Whether this is a common enough task that a skill likely exists")
- 맥락: "이 정도로 흔한 일이면 이미 누가 만들어 뒀겠다"고 추론할 때(동료 대화·기술 판단)
- 한국어: 이미 스킬이 있을 법할 만큼 흔한 작업
- 설명: `a + 형용사 + enough + 명사 + that 절` 구조입니다. `enough` 가 형용사 뒤에 오고 `that` 절이 "그 정도라서 ~하다"를 받아요. `likely` 를 동사 앞에 둬서 "아마 있을 것"이라는 추정을 담았습니다. 구어에선 `It's common enough that someone's probably built it.` 처럼 씁니다.
- 예문: Date parsing is a common enough problem that the standard library almost certainly handles it.
- 유사어: so common that (평이), widespread enough to (격식), the kind of thing someone's already solved (구어)
- 반의어: niche enough that nothing exists yet

## "expresses interest in"
- 레지스터: professional
- 출처: transcript:pm-notes (find-skills 스킬 — "Expresses interest in extending agent capabilities")
- 맥락: 상대가 무엇에 관심을 보였다고 객관적으로 서술할 때(지침·회의록·영업 보고, 격식)
- 한국어: ~에 관심을 보이다(표하다)
- 설명: `be interested in` 은 마음 상태, `express interest in` 은 그 관심을 말이나 행동으로 드러낸 사건입니다. 그래서 회의록이나 고객 기록처럼 관찰한 사실을 적는 글에 잘 맞아요. `in` 뒤에는 명사나 동명사(`extending`)가 옵니다.
- 예문: Two of the fab engineers expressed interest in joining the pilot once the dashboard is stable.
- 유사어: show interest in (중립), voice interest in (격식, 말로 밝힘), be keen on (영국식 구어)
- 반의어: show no interest in, decline

## "wish they had help with"
- 레지스터: conversational
- 출처: transcript:pm-notes (find-skills 스킬 — "Mentions they wish they had help with a specific domain")
- 맥락: 지금은 없지만 있었으면 하는 도움을 말할 때(일상 대화·사용자 니즈 서술)
- 한국어: ~에 도움이 있었으면 하다
- 설명: `wish + 과거형` 은 현재 사실과 반대되는 바람입니다. `they wish they had help` 는 "지금 도움이 없다"는 뜻을 깔고 있어요. 현재 시제 `have` 를 쓰면 틀립니다. 단수 `they` 로 성별을 특정하지 않은 사용자를 가리킨 점도 같이 보세요.
- 예문: A lot of new hires wish they had help with the internal tools during their first week.
- 유사어: could use some help with (구어), would benefit from support with (격식), are struggling with (어려움에 초점)

## "doesn't cover the user's need"
- 레지스터: professional
- 출처: transcript:pm-notes (find-skills 스킬 — "If the leaderboard doesn't cover the user's need, run the find command")
- 맥락: 기존 자료·기능이 요구를 다 채우지 못해 다음 단계로 넘어가야 할 때(기획·지원 문서)
- 한국어: 사용자의 요구를 채우지 못하다
- 설명: `cover` 는 "덮다"에서 "범위 안에 포함하다, 감당하다"로 넓어진 말입니다(`Does the insurance cover this?`). 조건절 `If ... doesn't cover ..., run ...` 은 fallback 절차를 쓰는 전형적인 틀이에요.
- 예문: If the built-in report doesn't cover your need, you can export the raw data and build your own view.
- 유사어: doesn't meet the need (격식), falls short of what they need (아쉬움 강조), isn't enough (구어)
- 반의어: covers it, meets the requirement

## "If this is something you do often"
- 레지스터: conversational
- 출처: transcript:pm-notes (find-skills 스킬 — "If this is something you do often, you could create your own skill")
- 맥락: 반복 작업이라면 자동화·도구화를 고려해 보라고 부드럽게 권할 때(구어·도움말 문구)
- 한국어: 자주 하시는 일이라면
- 설명: `something (that) you do often` 은 관계대명사가 빠진 관계절입니다. 뒤 문장에 `could` 를 써서 강요하지 않고 선택지로 제안해요. 업무 메신저에서 그대로 가져다 쓰기 좋은 완충 표현입니다.
- 예문: If this is something you do often, it might be worth writing a small script for it.
- 유사어: If you find yourself doing this a lot (구어, 더 자연스러움), If this is a recurring task (격식), If it comes up regularly (중립)
- 반의어: If it's a one-off

## "must be globally unique"
- 레지스터: technical
- 출처: repo:skewnono_v3_nuxt docs/back-end/vendor-onboarding.md (중복 slug 오류 메시지 원문 "Feature directory names must be globally unique — SKEWNONO_STORAGE_PROVIDER can only name one of them.")
- 맥락: 이름·ID 가 시스템 전체에서 겹치면 안 된다는 제약을 적을 때(설계 문서·코드 주석)
- 한국어: 전체에서 유일해야 한다
- 설명: `globally` 는 "전 세계"가 아니라 "시스템 전체 범위에서"입니다. 짝으로 `locally unique`(한 범위 안에서만 유일)가 있어요. 원문은 대시 뒤에 이유(`can only name one of them`)를 붙여 규칙과 근거를 한 줄에 담았습니다.
- 예문: Bucket names must be globally unique, so we prefix every one with the team code.
- 유사어: must not collide across X (기술 구어), must be unique across the system (풀어 쓴 형태), no two X may share a name (격식·규칙 문체)
- 반의어: may repeat across folders, only locally unique
