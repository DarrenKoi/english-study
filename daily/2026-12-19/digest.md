# 2026-12-19 — 오늘의 표현

1. **~300 hosts, of which only 20–30 carry large files** — 전체 수를 말하고 `of which` 로 "그중"을 잇습니다. `only` 가 적다는 판단을 싣습니다.
2. **small batches stop being enough** — 지금은 충분하지만 어느 조건부터 모자란다는 말. 격식으로는 `no longer suffice`.
3. **The direct Airflow path is unaffected** — 변경 범위 밖을 한 줄로 긋습니다. 콜론 뒤에 이유를 붙이면 됩니다.
4. **the per-host backstop fires first** — 타이머·안전장치가 '발동하다'는 `fire`. 어느 쪽이 먼저 걸리는지가 요점입니다.
5. **lets one stalled host consume the entire request budget** — 설정이 사고를 '막지 못한다'를 `lets` 로 말합니다.
6. **It cannot stream per-file the way the direct path does** — `the way S does` 로 저쪽은 되고 이쪽은 안 되는 것을 견줍니다.
7. **round trips** — 요청과 응답 한 번의 왕복. 배치를 줄인 비용을 `4× more round trips` 로 셉니다.

### 오늘의 정독
- 단락 2: ADR 의 Consequences 세 항목. 명사구로 비용을 적고 `Acceptable — …` 한 단어로 판정하는 첫 항목, 직설법 조건문인 둘째, 명령문인 셋째가 왜 서로 다른 꼴인지 봅니다. `reading.md` 참고.

### 오늘의 코칭
- 한글→영어: "커밋과 push는 하지 않았습니다(finalize 몫)" → *I didn't commit or push; that's left to finalize.* (부정문에서는 `or`)
- 한글→영어: "기존 정렬이 한 줄기가 아니어서" → *isn't sorted as one continuous run* (정렬 구간은 `run`)
- 내가 쓴 한글·영어가 배치에 없어 번역 카드 4장만 있습니다. `coaching.md` 참고.

> 처리 항목 26개 / 미뤄진 항목 255개
