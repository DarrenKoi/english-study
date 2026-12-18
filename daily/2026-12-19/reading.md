# 2026-12-19 — 정독

## 단락 1

The Flask proxy (`ftp_handler/ftp_flask_proxy.py`) mounts as a blueprint on the existing company API uWSGI app. That app's envelope (`api/wsgi.ini`): `processes=4`, `reload-on-rss=1500` (MB), `harakiri=60` (s), on an **8 GiB** host, and it already runs memory-heavy pandas/Arrow tasks (600–800 MB per request per the wsgi comments). The proxy borrows from that same per-worker budget — it does not get a fresh one.

Two structural facts of the proxy make large files expensive:

1. **Mode-A collection.** The proxy calls `downloader.download(specs)` with no `on_file`, so it holds an entire request batch's bytes in memory before responding. It cannot stream per-file the way the direct path does.
2. **base64 + jsonify.** The response is JSON with base64'd bytes — roughly a 3× transient over the batch's raw bytes (raw buffer + base64 string + serialized JSON copy, briefly co-resident).

**문법·구조**: 전부 현재 시제입니다. 지나간 사건이 아니라 지금 시스템이 어떻게 생겼는지를 적는 Context 절이라 그렇습니다. 둘째 문장은 `That app's envelope (…):` 뒤에 동사가 없습니다. 콜론 뒤에 설정값을 늘어놓는 메모식 문장인데 `and it already runs …` 에서 다시 온전한 절로 돌아옵니다. 셋째 문장의 대시는 긍정(`borrows from that same budget`)과 부정(`does not get a fresh one`)을 맞세웁니다. 같은 내용을 두 번 말해 "새 몫은 없다"를 못 박는 수법입니다. `a fresh one` 의 `one` 은 `budget` 을 받습니다. 목록 1번은 `with no on_file, so it holds …` 로 원인과 결과를 `so` 하나로 잇고 `before responding` 은 주어가 같아 `before it responds` 를 줄였습니다. 2번의 괄호 속 `briefly co-resident` 는 `which are briefly co-resident` 에서 관계사와 be 동사가 빠진 꼴입니다.

**핵심 표현**:
- `mounts as a blueprint on` — 독립 서버가 아니라 기존 앱에 얹힌다는 뜻입니다. 뒤에 나올 "예산을 나눠 쓴다"의 전제가 됩니다.
- `Two structural facts … make large files expensive` — 번호 목록에 앞서 개수와 성격을 예고합니다.
- `the way the direct path does` — 저쪽은 되는데 이쪽은 안 된다는 대비입니다. `does` 가 `streams per-file` 을 대신합니다.

**격식 짝** (작성):
- refined: The proxy shares the existing per-worker memory budget rather than being allocated its own.
- plain: The proxy doesn't get its own memory. It eats into what each worker already has.

- refined: Unlike the direct path, the proxy is unable to stream files individually.
- plain: The proxy can't send files one at a time like the direct path can.

<sub>출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md (Context)</sub>

---

## 단락 2

- Roughly 4× more HTTP round trips for the same fleet (60 batches vs 15 at 300 hosts). Acceptable — the proxy path is the firewalled fallback, not the hot path, and the trips run `client_workers=4` concurrent.
- If the file profile changes materially — many hosts each dumping several 10MB+ files — small batches stop being enough and the proxy should move to a **streaming transport** (chunked / multipart per file, dropping base64's 33% bloat). That is the rewrite this ADR deliberately defers.
- Do **not** "optimize" `request_batch` back up without re-checking the `reload-on-rss` / pandas-stacking math above; the small value is load-bearing.

**문법·구조**: 세 항목의 문장 형태가 다 다릅니다. 첫 항목은 동사 없는 명사구로 비용을 적고 이어서 `Acceptable` 한 단어로 판정을 내립니다. `It is acceptable because …` 를 한 단어와 대시로 줄였습니다. 대시 뒤가 이유이고 `the firewalled fallback, not the hot path` 의 `A, not B` 가 그 이유의 알맹이입니다. 둘째 항목은 `If + 현재, 현재 + should` 조건문입니다. 일어날 법한 미래라서 가정법 과거가 아니라 직설법을 썼습니다. 대시 한 쌍 사이의 `many hosts each dumping …` 은 `materially` 가 구체적으로 무엇인지 보여 주는 삽입구이고 `each` 가 주어 뒤에 놓여 "호스트마다"를 뜻합니다. `dropping base64's 33% bloat` 는 분사구문으로 스트리밍의 덤을 답니다. `That is the rewrite this ADR deliberately defers` 에서는 `rewrite` 뒤에 목적격 관계대명사 `that` 이 빠졌습니다. 셋째 항목만 명령문입니다. 세미콜론 뒤의 짧은 절이 명령의 이유를 댑니다.

**핵심 표현**:
- `Acceptable — …` — 비용을 적은 직후 감수하겠다는 판정과 이유를 한 줄에 답니다. ADR 의 Consequences 에서 자주 보입니다.
- `stop being enough` — 지금은 충분하다는 사실을 깔고 언제부터 모자라는지를 말합니다.
- `"optimize" … back up` — 따옴표는 "본인은 최적화라 믿겠지만"이라는 비꼼이고 `back up` 은 낮춘 값을 도로 올린다는 방향입니다.

**격식 짝** (작성):
- refined: Should the file profile change materially, small batches will no longer suffice, and the proxy should adopt a streaming transport.
- plain: If the files get a lot bigger, small batches won't cut it anymore and we'll have to switch to streaming.

- refined: This cost is acceptable, as the proxy path serves only as a fallback behind the firewall.
- plain: That's fine. The proxy is just the backup route, so nobody's waiting on it.

<sub>출처: repo:prototypes file_manager_ftp_servers/bulk_recipe_copy/docs/design/skewnono-ftp-adr-0001-proxy-batch-sizing.md (Consequences)</sub>
