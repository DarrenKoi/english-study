# 2026-12-29 — 정독

단락 1은 모델 성능표를 읽고 "더 나빠진 곳이 있는가"에 답한 보고문이고 단락 2는 파일 관리자의 복사 전 점검을 영어로 직접 써 본 글입니다.

## 단락 1

**Holo4-27B vs base:** No row shows it worse or equal. The margins are small on OSWorld (85.2 vs 84.3), ALE-CLI score (44.1 vs 43.5) and ALE-CLI success (19.4 vs 19.0). The page does not report variance, and runs are only 2–4. **Holo4-35B-A3B:** Better than its base on AutomationBench held-out (31.7 vs 13.1). Its own base is not given for the other benchmarks. Below Qwen3.8-27B on most rows (see A), but that is a different base. […] No base-model comparison is readable, so "worse or equal" cannot be determined for Holo3.

**문법·구조**: 세 모델을 놓고 확신이 한 단계씩 내려갑니다. 첫째는 나빠진 줄이 없다, 둘째는 한 줄만 확인된다, 셋째는 판단할 수 없다.
첫 문장은 부정어가 주어에 붙었습니다. `It is not worse in any row` 보다 `No row shows it worse or equal` 이 "표를 다 훑었다"는 느낌을 줍니다. `show it worse` 는 `show + 목적어 + 형용사` 꼴이고요.
둘째와 셋째 문장은 좋은 소식에 스스로 단서를 답니다. 차이가 작고, 편차는 안 나와 있고, 실행 횟수도 적다. 같은 보고문의 앞부분에는 ALE-CLI 가 한 번만 돌린 값이라고 적혀 있으니 `only 2–4` 는 모든 줄에 맞는 말은 아닙니다. 요약하다가 예외가 빠지는 흔한 실수입니다.
`Better than its base …` 와 `Below Qwen3.8-27B …` 는 `It is` 를 뺀 메모체입니다. 앞에 굵은 이름표가 있어 주어를 알 수 있을 때만 통하니 이메일에서는 `It is` 를 살리세요.
시제는 전부 현재형입니다. 페이지에 적힌 내용은 지금 열어 봐도 그대로라서입니다. `is not given`, `cannot be determined` 는 수동태로, 조사한 사람보다 자료의 한계를 앞에 세웁니다.

**핵심 표현**:
- `The page does not report variance` — 편차를 밝히지 않았다. 차이가 작을 때 꼭 따라와야 하는 단서입니다.
- `but that is a different base` — 숫자를 말한 뒤 기준이 다르다고 제동을 겁니다.
- `cannot be determined` — 이 자료로는 판단할 수 없다. 앞에 이유를 붙여 씁니다.

**격식 짝**:
- refined: No conclusion can be drawn for Holo3, as the comparison table could not be read. (작성)
- plain: I can't tell for Holo3 because I couldn't read the table. (작성)
- refined: The observed improvement is marginal, and no measure of variance is reported. (작성)
- plain: It's only a little better, and they don't say how much the scores jump around. (작성)

<sub>출처: transcript:pm-notes c3e7edae 조사 보고문, C. Worse, equal, or admitted weaknesses</sub>

---

## 단락 2

Before anything is copied, the app reads the source and every target tool again. It does not reuse the versions from the previous step, because someone may have edited a recipe in the meantime. It then asks only about what still has to be decided, and the Start button stays off until every question is answered. Choosing not to overwrite a recipe affects that recipe on that tool alone; everything else still goes. Matching version numbers are not taken as proof that two files are identical. If a target has changed between the check and the first write, the app leaves it untouched and reports that it changed after it was confirmed.

**문법·구조**: 순서를 따라가는 설명문입니다. `Before`, `then`, `until`, `between … and …`, `after` 가 시간의 뼈대를 세웁니다.
프로그램이 늘 하는 동작이라 현재형이 기본입니다. `Before anything is copied` 도 앞으로 일어날 일이지만 시간절이라 `will` 을 쓰지 않습니다.
`may have edited` 는 이미 지난 일을 짐작하는 꼴입니다. `may edit` 이라고 쓰면 앞으로 고칠지도 모른다는 말이 됩니다.
`what still has to be decided` 는 통째로 `about` 의 목적어입니다. "아직 정하지 않은 것만"을 명사 하나 없이 풀었습니다.
넷째 문장의 주어는 `Choosing not to overwrite a recipe` 입니다. 동명사구는 단수로 받아 `affects` 가 되고, 부정은 `to` 앞에 `not` 을 둡니다.
마지막의 `leaves it untouched` 는 `leave + 목적어 + 과거분사` 로 "건드리지 않은 채로 둔다"입니다.

**핵심 표현**:
- `in the meantime` — 그사이에. 앞 단계와 지금 사이에 벌어진 일을 말할 때 씁니다.
- `are not taken as proof that …` — ~라는 증거로 치지 않는다. 겉으로 맞아 보이는 단서를 믿지 않을 때.
- `on that tool alone` — 그 장비에서만. 명사 뒤의 `alone` 은 `only` 보다 또렷하게 범위를 끊습니다.

**격식 짝**:
- refined: Identical version numbers do not guarantee identical content. (작성)
- plain: Just because the version numbers match doesn't mean the files are the same. (작성)
- refined: The operation remains disabled until all outstanding questions have been resolved. (작성)
- plain: You can't hit Start until you've answered everything. (작성)

<sub>출처: 모범 단락(작성) — 내용은 repo:prototypes hht_file_manager/docs/spec/tickets/06-preflight-confirm.md 의 한국어 설계에서 빌림</sub>
