# 2026-12-24 — 정독

문서 7개는 한국어라 인용할 영어 단락이 없습니다. 단락 1은 논문 조사 보고에서 한계를 정리한 대목을 원문대로 옮겼습니다. 같은 논문에서 낱개로 인용된 문장들은 이어진 글이 아니라서 단락 2에 모범 단락으로 엮었습니다.

## 단락 1

- Scale-up: "When scaled to full-size pellicles, however, additional factors such as stress distribution across the membrane, interfacial mismatch with supporting border, and fabrication-induced defects may influence emissivity."
- Model: "uncertainties may arise from factors such as grain boundary scattering, effective mass assumptions, and the coexistence of multiple phases"
- The heat-load test is not a true EUV exposure. The article uses an 808 nm laser "To replicate this condition" in place of the 13.5 nm source.
- No explicit error bar values for emissivity or temperature are given in the text.

**문법·구조**: 따옴표 안은 논문 저자의 말, 밖은 보고한 쪽의 말입니다. 두 목소리의 세기가 다릅니다. 저자는 `may influence`, `may arise` 로 가능성만 열어 두는데 보고한 쪽은 `is not a true EUV exposure` 라고 단정합니다. 앞은 아직 해 보지 않은 일이고 뒤는 논문에 적힌 사실이라 그렇습니다.
첫 문장의 `however` 는 문장 맨 앞이 아니라 `When` 절 바로 뒤에 끼어 있습니다. 작은 시편에서는 괜찮았지만 크기를 키우면 다르다는 대조가 그 자리에 걸립니다. 주어는 `additional factors` 이고 `such as` 뒤에 예가 셋이나 늘어서서 동사 `may influence` 가 한참 뒤에 나옵니다. 긴 주어를 만나면 동사부터 찾으세요.
`fabrication-induced defects` 는 `defects that are induced by fabrication` 을 줄인 말입니다. `명사 + 하이픈 + 과거분사` 는 `user-reported bugs`, `rule-based checks` 처럼 얼마든지 새로 만듭니다.
마지막 문장은 `No ... values are given` 으로 부정을 주어에 실었습니다. 누가 안 줬는지는 말하지 않는 수동태라 저자를 탓하는 느낌이 없습니다. 끝의 `in the text` 가 범위를 본문으로 좁혀서 그림이나 부록에는 있을지 모른다는 여지를 남깁니다.

**핵심 표현**:
- `additional factors ... may influence` — 다른 요인도 영향을 줄 수 있다. 결론을 넓게 적용하지 말라고 할 때 쓰는 정형 문장입니다.
- `in place of` — ~ 대신 그 자리에. 대체품을 썼다고 밝힐 때 `instead of` 보다 보고서에 잘 맞습니다.
- `No explicit ... are given` — 분명하게 적힌 ~은 없다. `explicit` 이 있어서 짐작할 단서는 있을 수도 있다는 말이 됩니다.

**격식 짝**:
- refined: When scaled to full-size parts, additional factors may influence the result. (작성)
- plain: Once you make it full size, other things could throw the number off. (작성)
- refined: No explicit error bar values are given in the text. (원문에서 줄임)
- plain: They never actually say how big the error bars are. (작성)

<sub>출처: transcript:pm-notes 892ca8a9 조사 보고(Nanomaterials 2025, 15(19), 1488 의 Uncertainty and limitations 항목)</sub>

---

## 단락 2

A pellicle is only tens of nanometers thick, so very little heat can escape sideways through the film. The scanner is also kept under high vacuum, which considerably suppresses convective cooling. That leaves radiation as the dominant way for the membrane to lose heat, and this is why emissivity matters so much. In the heat-load test, the film with the highest emissivity stayed the coolest, while the one with the lowest ran more than a hundred degrees hotter. The numbers should be read with some care, however. Due to fabrication constraints, the membranes were only 10 mm on a side, and an 808 nm laser was used in place of a real EUV source. Whether the same ranking holds at full size has yet to be shown.

**문법·구조**: 원인에서 결과로 한 칸씩 내려가는 단락입니다. 첫 문장은 `so`, 둘째 문장은 `also`, 셋째 문장은 `That leaves` 로 이어집니다. `That` 은 앞의 두 문장을 통째로 받습니다. 길 두 개가 막혔으니 남은 하나가 중요하다는 논리가 접속사 몇 개로 서 있습니다.
시제가 두 번 갈립니다. 펠리클과 장비의 일반적인 성질은 현재형(`is`, `can escape`, `suppresses`), 이 실험에서 일어난 일은 과거형(`stayed`, `ran`, `were`, `was used`)입니다. 마지막 문장은 다시 현재로 돌아와 아직 모르는 것을 말합니다.
`stayed the coolest` 와 `ran hotter` 는 be 동사 자리에 다른 동사를 넣은 꼴입니다. `stay` 는 그 상태를 유지했다, `run` 은 작동하는 동안 그런 상태였다는 느낌을 더합니다. 기계나 부품 얘기에서 `run hot` 은 아주 흔합니다.
마지막 문장의 주어는 `Whether the same ranking holds at full size` 전체입니다. `If` 는 주어 자리에 오지 못하니 이때는 꼭 `Whether` 를 씁니다. `hold` 는 여기서 "여전히 성립하다"라는 자동사입니다.

**핵심 표현**:
- `should be read with some care` — 조심해서 받아들여야 한다. 숫자가 틀렸다고 하지 않고 과하게 믿지 말라고만 하는 부드러운 단서입니다. 회화로는 `take it with a grain of salt`.
- `10 mm on a side` — 한 변이 10 mm. 정사각형 크기를 말하는 평이한 방식이고 표에서는 `10 mm × 10 mm` 로 씁니다.
- `has yet to be shown` — 아직 입증되지 않았다. `has not been shown yet` 보다 격식체이고 앞으로 밝혀질 일이라는 느낌이 있습니다.

**격식 짝** (모두 작성):
- refined: The high-vacuum environment considerably suppresses convective cooling.
- plain: It's in a vacuum, so there's hardly any air to carry the heat away.
- refined: Whether the same ranking holds at full size has yet to be shown.
- plain: Nobody knows yet if it works the same way at full size.

<sub>출처: 모범 단락(작성). 내용은 transcript:pm-notes 892ca8a9 조사 보고에 인용된 논문 문장과 수치에서 가져옴</sub>

---
