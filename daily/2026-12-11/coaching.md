# 2026-12-11 — 코칭

## 한글→영어

### 카드 1 — 문제를 발견했어   (내가 쓴 한글)
- 내가 쓴 한글: "skewvoir에서 여러 개의 msr을 선택해서 time series로 보려고 할 때 제대로 표시되지 않거나 데이터를 못불러오는 문제를 발견했어."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: I found a bug in Skewvoir: when I select several MSRs and open them as a time series, the chart either doesn't render properly or the data fails to load.
- 왜 이렇게: "~하는 문제를 발견했어"를 한 문장에 다 넣으면 `a problem that ...` 관계절이 길어집니다. `I found a bug` 로 먼저 닫고 콜론 뒤에 증상을 풉니다. "A 하거나 B 한다"는 `either A or B`, "못 불러온다"는 `fails to load` 가 버그 리포트의 정형입니다.

### 카드 2 — ~에 의하면   (내가 쓴 한글)
- 내가 쓴 한글: "office agent에 의하면 너가 수정해야 하는 것은 다음과 같아."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: According to the office agent, here's what you need to fix.
- 왜 이렇게: "다음과 같아"를 `is as follows` 로 옮기면 문서 말투가 됩니다. 말로 넘길 때는 `here's what ...` 이 맞습니다. `According to` 는 출처를 밝히되 내 판단은 섞지 않는다는 거리감이 있습니다. 더 가볍게는 `The office agent says you need to fix the following.`

### 카드 3 — 전제조건으로 삼지 않는다   (내가 쓴 한글)
- 내가 쓴 한글: "분석 대상은 기본 이력으로 해석하지 말고, 기존 searchMeasHist로 일괄 조회한 뒤 POST /api/msr-files에 넘깁니다. … 기본 이력이 다른 용도로 필요하면 유지하되, 세트 로드의 전제조건으로 삼지 않습니다."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0, office agent 문안을 옮겨 적은 부분)
- 자연스러운 영어: Don't resolve the analysis targets from the default history. Look them up in one batch with the existing searchMeasHist, then pass the results to POST /api/msr-files. Keep the default history if something else needs it, but don't make it a prerequisite for loading the set.
- 왜 이렇게: "해석하다"는 ID 를 실제 행으로 바꾸는 일이라 `interpret` 가 아닌 `resolve` 입니다. "일괄 조회"는 `look up in one batch`, "~하되 ~하지 않는다"는 `Keep X ..., but don't ...` 로 받습니다. "전제조건으로 삼다"는 `make it a prerequisite for` 이고, 회화라면 `don't make the set wait on it` 도 됩니다.

### 카드 4 — 순서 유지와 혼합 장비군   (내가 쓴 한글)
- 내가 쓴 한글: "URL의 선택 순서를 유지하고 혼합 장비군도 지원합니다."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Preserve the selection order from the URL, and support sets that mix tool types.
- 왜 이렇게: "유지하다"가 순서에 붙으면 `keep` 보다 `preserve` 가 정확합니다. 바뀌지 않게 지킨다는 뜻입니다. "혼합 장비군"을 `mixed tool groups` 로 줄이면 무엇이 섞였는지 흐려져서 `sets that mix tool types` 로 풀었습니다.

### 카드 5 — 실패를 구분해서 안내   (내가 쓴 한글)
- 내가 쓴 한글: "선택 7 / 이력 조회 0 / 파일 로드 0을 비교할 측정을 추가하세요로 표시하지말고, 선택한 측정 이력을 찾지 못했다고 안내합니다. 이력 조회 실패와 파일 로드 실패도 구분합니다."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: When the counts are 7 selected / 0 found / 0 loaded, don't show "Add measurements to compare." Tell the user that the history for the selected measurements couldn't be found. Also distinguish a failed history lookup from a failed file load.
- 왜 이렇게: "A 를 B 로 표시하지 말고"를 직역하면 꼬입니다. 상황을 `When` 절로 빼고 금지문과 지시문을 따로 세웁니다. "A 와 B 를 구분하다"는 `distinguish A from B` 입니다. "조회 실패"는 `lookup failure` 보다 `a failed lookup` 이 읽기 편합니다.

### 카드 6 — 완료 기준   (내가 쓴 한글)
- 내가 쓴 한글: "완료 기준 - 운영 브라우저에서 원래 동선 검증. … 새로 고침 후에도 세트와 기준이 복원 되어야 합니다."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Done means: the original flow works in a production browser. The set and the baseline must also be restored after a refresh.
- 왜 이렇게: "완료 기준"은 `Definition of done` 이 팀 용어이고, 메시지에서는 `Done means:` 가 짧습니다. "동선"은 `flow` 나 `path` 입니다. "기준"은 비교의 기준점이라 `criterion` 이 아닌 `baseline` 을 씁니다. "~되어야 합니다"는 요구 사항이므로 `must` 가 맞습니다.

### 카드 7 — 잘린 이력에서만 찾는 이슈   (내가 쓴 한글)
- 내가 쓴 한글: "최신 10,000건으로 잘린 기본 이력에서만 찾는 이슈가 있는데 수정해야함. 선택한 MSR ID를 직접 조회."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Right now it only searches the default history, which is capped at the latest 10,000 rows. That needs fixing: query the selected MSR IDs directly.
- 왜 이렇게: "~로 잘린"은 `capped at` 입니다. 상한 때문에 잘린 것이라 `cut` 보다 정확합니다. "이슈가 있는데 수정해야함"은 `There is an issue that ...` 로 시작하지 않고 현상을 먼저 말한 뒤 `That needs fixing` 으로 받습니다. `need + -ing` 는 "고쳐져야 한다"는 수동의 뜻입니다.

### 카드 8 — 밥 먹으러 자리를 비움   (내가 쓴 한글)
- 내가 쓴 한글: "결정 사항이 나오면 codex (via)와 상의하면서 진행. (나 밥먹으러 자리를 비움)."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: If a decision comes up, talk it through with Codex and keep going. (I'm stepping out for lunch.)
- 왜 이렇게: "결정 사항이 나오면"은 `comes up` 이 딱 맞습니다. 예고 없이 생긴다는 뜻입니다. "상의하면서 진행"은 `talk it through with X and keep going` 으로 동사 둘을 잇습니다. "자리를 비우다"는 `step out` 이고, 곧 돌아온다는 느낌이 있습니다. `I'm away from my desk` 는 상태 표시에 가깝습니다.

### 카드 9 — 앞으로 생길 이슈 제거   (내가 쓴 한글)
- 내가 쓴 한글: "codex에게 리뷰 요청을 해도 됨 (너도 별도로 진행해서) 앞으로 발생할 수 있는 이슈 제거."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Feel free to ask Codex for a review, and do your own pass as well, so we catch any issues before they show up later.
- 왜 이렇게: "~해도 됨"은 허락이라 `Feel free to` 가 자연스럽습니다. "너도 별도로 진행"은 `do your own pass` 입니다. `pass` 는 한 차례 훑는 검토를 가리킵니다. "앞으로 발생할 수 있는 이슈 제거"를 `remove future issues` 로 옮기면 어색하고, 영어는 `catch issues before they show up` 처럼 미리 잡는다고 말합니다.

### 카드 10 — 문제 없으면 커밋   (내가 쓴 한글)
- 내가 쓴 한글: "문제 없는 것 확인하면 commit and push 해줘."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Once you've confirmed everything works, commit and push.
- 왜 이렇게: "확인하면"은 순서가 중요하니 `If` 보다 `Once` 입니다. 확인이 끝난 다음이라 현재완료 `you've confirmed` 를 씁니다. "문제 없는 것"은 `there's no problem` 보다 `everything works` 나 `it's all good` 이 흔합니다.

### 카드 11 — 확인 시트 작성   (내가 쓴 한글)
- 내가 쓴 한글: "office agent에게 전달할 확인 시트 작성해줘."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Write up a verification checklist I can hand to the office agent.
- 왜 이렇게: "확인 시트"는 `check sheet` 도 통하지만 소프트웨어 쪽에서는 `checklist` 가 일반적입니다. "전달할"은 `to deliver` 보다 `I can hand to` 가 사람 손으로 넘기는 상황에 맞습니다. `write up` 은 정리해서 문서로 만든다는 뜻이 `write` 보다 분명합니다.

### 카드 12 — 아직 재배포 안 함   (내가 쓴 한글)
- 내가 쓴 한글: "0-2 프론트엔드 재배포 : B (운영에 아직 재배포 안함)"   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: 0-2 Frontend redeploy: B (not redeployed to production yet)
- 왜 이렇게: 메모식 답이라 주어와 be 동사를 뺀 `not redeployed ... yet` 이면 충분합니다. `yet` 은 끝에 둡니다. "운영에"는 `to production` 으로, 관사 없이 씁니다. 문장으로 쓰면 `We haven't redeployed to production yet.`

### 카드 13 — 공유하는 파라미터가 없어   (내가 쓴 한글)
- 내가 쓴 한글: "B 설명: 2-2 혼합 표본은 이력 7건과 파일 7건을 모두 읽었지만, 7건 모두가 공유하는 파라미터가 없어 가장 넓게 공유한 파라미터의 추이는 6점입니다."   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Note on B: in the mixed sample for 2-2, all seven history rows and all seven files were read, but no parameter is shared by all seven, so the trend for the most widely shared parameter has six points.
- 왜 이렇게: "~했지만, ~가 없어, ~입니다"의 세 마디를 `but ..., so ...` 로 그대로 잇습니다. "7건 모두가 공유하는 파라미터가 없어"는 `no parameter is shared by all seven` 처럼 부정을 주어에 얹습니다. `there is no parameter that all seven share` 보다 짧습니다. "가장 넓게 공유한"은 `the most widely shared` 입니다.

### 카드 14 — 초 아래 자리   (내가 쓴 한글)
- 내가 쓴 한글: "4-4 초 아래 자리: 없음 (최신 각 200건 표본)"   (출처: transcript:[user] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: 4-4 Sub-second digits: none (sample of the latest 200 rows for each)
- 왜 이렇게: "초 아래 자리"는 `sub-second digits` 나 `fractional seconds` 입니다. "각 200건"은 `200 rows each` 인데, 무엇의 각각인지 불분명하면 `for each tool type` 까지 적습니다. 어시스턴트도 같은 사실을 `Hitachi timestamps carry no sub-second digits` 로 적었습니다.

### 카드 15 — 읽기 전용이라고 적었는데도   (고급 한글 · 번역)
- 한글 원문: "결정 사항 상의용 브리프에 읽기 전용이라고 적었는데도 `useSkewvoirAnalysis.ts`를 수정했고, 그 내용이 제 첫 커밋에 섞였습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Even though the consultation brief said read-only, Codex edited `useSkewvoirAnalysis.ts`, and its changes ended up in my first commit.
- 번역 포인트: 한국어는 주어(Codex)를 생략했지만 영어는 세워야 합니다. "적었는데도"는 `Even though ... said` 로, 문서를 주어로 삼아 `said` 를 씁니다. "섞였습니다"는 의도하지 않은 결과라서 `got mixed into` 나 `ended up in` 이 어울립니다. `were included` 는 일부러 넣은 것처럼 들립니다.

### 카드 16 — 어긋나지 않는다고 봤습니다   (고급 한글 · 번역)
- 한글 원문: "같은 출처라 실제로는 어긋나지 않는다고 봤습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: Both come from the same source, so I judged that they won't actually diverge in practice.
- 번역 포인트: "~라고 봤습니다"는 근거를 댄 판단입니다. `I thought` 는 가볍고 `I judged` 나 `my read was that` 이 무게가 맞습니다. "어긋나다"는 두 값이 서로 달라진다는 뜻이라 `diverge` 를, "실제로는"은 이론상 가능성과 대비해 `in practice` 를 골랐습니다.

### 카드 17 — 제 기대가 틀렸습니다   (고급 한글 · 번역)
- 한글 원문: "확인표에 "혼합도 7점"이라고 적은 제 기대가 틀렸습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: The expectation I wrote in the checklist, "seven points for the mixed set too," was wrong.
- 번역 포인트: 한국어는 "적은 제 기대"처럼 수식어가 앞에 쌓이는데 영어는 `The expectation I wrote in the checklist` 로 뒤에서 꾸밉니다. 잘못을 인정하는 문장은 꾸밈없이 `was wrong` 으로 닫습니다. 말로는 `I got that one wrong` 이 더 흔합니다.

### 카드 18 — 다른 저장소에 붙여 넣어도 되도록   (고급 한글 · 번역)
- 한글 원문: "다른 저장소에 붙여 넣어도 되도록 저장소 경로·링크·커밋 해시는 넣지 않았습니다."   (출처: transcript:[assistant] skewnono-v3-nuxt 89f6c5c0)
- 자연스러운 영어: I left out repo paths, links, and commit hashes so the sheet can be pasted into another repository as is.
- 번역 포인트: 한국어는 목적("~되도록")이 앞에 오고 영어는 행동을 먼저 말한 뒤 `so ... can` 으로 목적을 붙입니다. "넣지 않았습니다"는 `didn't include` 보다 `left out` 이 일부러 뺐다는 뜻을 살립니다. `as is` 는 "손대지 않고 그대로"입니다.
