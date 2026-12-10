# 2026-12-11 — 정독

오늘 문서와 대화는 거의 한국어입니다. 영어 단락은 대화에 실려 온 글에서 두 개를 골랐습니다. 하나는 Google Drive 연결 지침의 주의 사항이고, 다른 하나는 도움말 페이지를 읽어 오라고 하위 에이전트에 보낸 요청문입니다.

## 단락 1

If the person trashes a file to keep someone out, tell them others can still open it until Drive deletes it forever after 30 days. To stop that now, they can delete it forever in Drive's trash, or restore it and unshare it. Don't bring this up for other deletions. read_file_content gives you only the first 80 pages of a PDF, and what you get can look complete. If it stops at page 80, there's probably more. Before you say something isn't in a PDF that's more than a few pages long, get the whole file with download_file_content. If you can't, say you may have seen only its first 80 pages.

**문법·구조**: 일곱 문장 가운데 넷이 `If` 나 `Before` 로 시작합니다. 조건을 먼저 깔고 행동을 뒤에 두는 순서라, 읽는 쪽은 자기 상황이 맞는지부터 가립니다. 시제는 전부 현재형이고 `until Drive deletes it` 처럼 시간 부사절에서도 미래를 현재형으로 씁니다. `to keep someone out` 과 `To stop that now` 는 둘 다 목적을 나타내는 to 부정사인데, 앞의 것은 문장 끝에서 이유를 덧붙이고 뒤의 것은 문두에서 화제를 넘깁니다. 셋째 문장 `Don't bring this up for other deletions.` 은 일곱 단어로 앞 두 문장의 적용 범위를 닫습니다. 긴 문장 뒤에 짧은 금지문을 두니 경계가 선명합니다. 마지막 문장의 `may have seen only` 는 `may + have p.p.` 로 과거 일의 불확실함을 말합니다. 모른다고 하지 않고 어디까지 봤는지를 말하게 합니다.

**핵심 표현**:
- `to keep someone out` — 누군가의 접근을 막으려고. 파일 권한 얘기인데 출입문 말투를 그대로 씁니다.
- `what you get can look complete` — 받은 것이 다 온 것처럼 보일 수 있다. 주어가 관계절 `what you get` 입니다.
- `If it stops at page 80, there's probably more.` — 상한과 같은 숫자에서 끝났으면 잘린 것으로 봐라.

**격식 짝**:
- refined (작성): *Should a PDF exceed 80 pages, the returned content may be incomplete without any visible indication.*
- plain: *If it stops at page 80, there's probably more.*
- refined (작성): *Please refrain from raising this point in connection with other deletions.*
- plain: *Don't bring this up for other deletions.*

<sub>출처: transcript:skewnono-v3-nuxt 89f6c5c0 (MCP 안내문 Google Drive)</sub>

---

## 단락 2

Fetch https://help.getupnote.com/safety-and-control/automatic-notes-backup and report exactly what it says about turning on automatic backup in the UpNote desktop app (macOS). I need: the exact menu path and setting names to enable automatic backup; how to choose the backup folder and what the default location is; whether there is an option to also back up notes as Markdown (exact option name, and where it is); backup frequency / how many backups are kept; whether this is a Premium-only feature; whether it is available on desktop only or also mobile; any mention of a "back up now" button. Quote setting names verbatim. If the page doesn't state something, say "not stated" rather than guessing. If the page fails to load, try https://help.getupnote.com/llms.txt to find the right backup article URL and fetch that.

**문법·구조**: 일을 맡기는 글의 뼈대가 그대로 보입니다. 첫 문장에서 할 일(`Fetch ... and report`)을, 둘째 문장에서 필요한 항목을, 나머지 세 문장에서 답하는 방식과 실패할 때의 대안을 정합니다. 둘째 문장은 `I need:` 뒤에 세미콜론으로 일곱 항목을 늘어놓습니다. 항목 안에 쉼표가 있어 쉼표 대신 세미콜론으로 끊었습니다. 항목의 모양은 세 가지입니다. 명사구(`the exact menu path`), 의문사절(`how to choose`, `what the default location is`), `whether` 절입니다. 간접의문문이라 `what is the default location` 이 아니라 `what the default location is` 로 주어가 동사 앞에 옵니다. `how many backups are kept` 는 누가 보관하는지가 중요하지 않아 수동태입니다. 끝의 두 `If` 문장은 빈칸과 실패를 미리 막습니다. 받는 쪽이 추측으로 메우거나 그냥 멈추지 못합니다.

**핵심 표현**:
- `report exactly what it says about X` — X 를 두고 문서에 뭐라고 적혀 있는지 그대로 보고하라. 해석 말고 원문을 달라는 요구입니다.
- `say "not stated" rather than guessing` — 짐작하지 말고 "명시 없음"이라고 적어라.
- `whether this is a Premium-only feature` — 유료 요금제에서만 되는 기능인지.

**격식 짝**:
- refined (작성): *Where the page is silent on a point, please indicate "not stated" instead of inferring an answer.*
- plain: *If the page doesn't state something, say "not stated" rather than guessing.*
- refined (작성): *Please reproduce the setting names exactly as they appear.*
- plain: *Quote setting names verbatim.*

<sub>출처: transcript:pm-notes-my-task 2fb60678 (하위 에이전트 프롬프트)</sub>
