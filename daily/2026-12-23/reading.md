# 2026-12-23 — 정독

문서 10개는 한국어라 인용할 영어 단락이 없습니다. 대화 기록에서 조사 보고 한 대목과 문서 검색 안내문 한 대목을 원문대로 옮겼고, IEEE Spectrum 기사에서 낱개로 인용된 문장들은 이어진 글이 아니라서 모범 단락으로 엮었습니다.

## 단락 1

**Substrate thickness after thinning:** The paper gives 5 µm only for the frontside case: "This configuration necessitates an ultra-thin silicon substrate (5 µm thick) within the logic die". For BSPDN it says "The logic die's thinner silicon substrate is removed due to the backside contact implementation". The thickness of the replacement BSPDN layer is not stated in the text I read. It may be in Figure 2, which I could not read.

**Peak temperature increase with BSPDN:** The paper gives no single 3D ΔT figure for its own results. It states "BSPDN consistently shows higher peak temperatures than FSPDN under realistic conditions" and gives no number. The only number is cited from other work in the introduction: "hotspot temperatures up to 14 °C higher than comparable FSPDN designs in the 2D HPC SoC scenarios", citing Vermeersch et al., IEDM 2024. Figures 3 and 4 may carry numbers that the text extraction did not capture.

**문법·구조**: 논문을 읽고 옮기는 글이라 시제가 현재입니다. `The paper gives`, `it says`, `It states` 처럼 문헌이 말하는 내용은 발표된 지 오래여도 현재형으로 씁니다. 읽는 사람이 겪은 일만 과거입니다(`the text I read`, `I could not read`, `did not capture`).
확신의 정도가 문장마다 다릅니다. 확인한 것은 단정하고(`gives 5 µm`), 찾아봤는데 없는 것은 `is not stated in the text I read` 로 범위를 달고, 못 본 곳은 `may be in Figure 2`, `may carry numbers` 로 물러섭니다. `in the text I read` 를 빼면 논문 어디에도 없다는 센 주장이 되어 버립니다.
`only` 의 자리도 볼 만합니다. `gives 5 µm only for the frontside case` 는 `only` 가 `for the frontside case` 바로 앞에 붙어 "전면 구조에 한해서만"이 됩니다. `gives no single 3D ΔT figure` 의 `no + 명사` 는 `does not give any` 보다 짧고 단호해서 보고서에 잘 맞습니다. 끝의 `citing Vermeersch et al.` 은 주절에 붙은 분사구문이고 출처를 덧붙일 때 자주 쓰는 꼴입니다.

**핵심 표현**:
- `gives no number` — 수치를 제시하지 않는다. 논문이나 보고서가 주어일 때 `give` 가 `provide` 보다 담백합니다.
- `is cited from other work` — 다른 연구에서 인용한 것이다. 셀 수 없는 `work` 는 연구 전반을 가리켜 관사도 복수형도 없습니다.
- `comparable FSPDN designs` — 조건이 비슷해 견줄 만한 설계. `similar` 는 닮았다는 말이고 `comparable` 은 비교가 성립한다는 말입니다.

**격식 짝**:
- refined: The thickness of the replacement layer is not stated in the sections reviewed. (작성)
- plain: I couldn't find how thick the new layer is, at least not in the parts I read. (작성)
- refined: The sole quantitative value is cited from prior work. (작성)
- plain: The only number they give is from somebody else's paper. (작성)

<sub>출처: transcript:pm-notes 892ca8a9 조사 보고(arXiv 2508.02284 항목)</sub>

---

## 단락 2

Use before answering or recommending anything, never from memory, when the user mentions Claude or Anthropic, asks about LLM pricing, models or limits, or wants to build an agent or app that uses an LLM with no provider named. Skip only if the user has chosen other providers and none of them is Anthropic. If you have the claude-api skill, load it first whenever its description applies. It doesn't replace these docs: it is a summary, and it can be out of date or leave a feature out. Either way, search here before you settle on an approach. Start with search_docs, then get_doc. Use get_navigation to see what exists.

**문법·구조**: 명령문으로 이어지는 사용 안내입니다. 첫 문장은 `when the user` 하나에 동사 셋을 걸었습니다(`mentions`, `asks about`, `wants to build`). 가운데 `pricing, models or limits` 에도 `or` 가 들어 있어 목록 안에 목록이 있는 셈이니 동사를 기준으로 끊어 읽으세요. 문장 끝의 `with no provider named` 는 `with + 명사 + 과거분사` 로 "업체를 밝히지 않은 채"라는 상태를 덧붙입니다.
둘째 문장의 `Skip only if` 는 예외를 하나로 좁히는 말이고 조건 둘을 `and` 로 묶어 둘 다 맞아야 건너뜁니다. `none of them is` 는 문어에서 단수로 받은 꼴이며 말로는 `none of them are` 도 흔합니다.
넷째 문장이 이 단락의 뼈대입니다. `It doesn't replace these docs` 라고 먼저 선을 긋고 콜론 뒤에 이유를 댔습니다. 그 뒤의 `Either way` 는 스킬이 있든 없든 할 일은 같다며 앞의 갈림길을 닫습니다.

**핵심 표현**:
- `leave a feature out` — 기능 하나를 빠뜨리다. 목적어가 짧으면 사이에 넣고 대명사는 꼭 사이에 둡니다(`leave it out`). `omit` 의 회화체입니다.
- `Either way` — 어느 쪽이든. 두 경우를 다 말한 뒤 결론이 같을 때 문장 앞에 둡니다.
- `never from memory` — 기억에 기대지 말고. `answer from memory`, `quote from memory` 로 씁니다.

**격식 짝**:
- refined: The summary is not a substitute for the documentation; it may be outdated or omit certain features. (작성)
- plain: It doesn't replace the docs. It might be old, or it might leave something out. (작성)
- refined: In either case, consult the documentation prior to selecting an approach. (작성)
- plain: Either way, check the docs before you settle on something. (작성)

<sub>출처: transcript:pm-notes 892ca8a9 MCP 서버 안내문(claude-platform docs)</sub>

---

## 단락 3

Backside power delivery frees up routing space on the front of the chip, but it **may introduce new thermal problems even as it solves old ones**. Reaching the transistors from the back **requires thinning the substrate** to about 1 µm, whereas the substrate in a frontside design **can be as thick as** 750 µm. With so little silicon left to spread the heat, hot spots get hotter: one Imec simulation found that they can rise **by as much as 14 °C**. That number comes from a simulation, not a measurement, so we should quote it together with its source. Packing more metal onto the backside **can improve the situation**, although **it is still unclear how** much it will help in a real product. Before we **settle on an approach**, I'd like to see measured conductivity values for the bonding layer, which the paper I read does not state.

**문법·구조**: 협력 회의 전에 돌리는 검토 메모로 썼습니다. 문장마다 대비가 하나씩 들어 있고 접속사가 모두 다릅니다. `but` 은 장점과 단점을, `even as` 는 동시에 벌어지는 엇갈림을, `whereas` 는 두 구조의 수치를, `although` 는 기대와 유보를 맞세웁니다. `whereas` 는 문어 쪽이라 말로 할 때는 `while` 이나 `but` 이 편합니다.
셋째 문장의 `With so little silicon left` 는 `with + 명사 + 과거분사` 로, 단락 2의 `with no provider named` 와 같은 틀입니다. 여기서는 이유를 나타내 "실리콘이 거의 남지 않아서"로 읽힙니다. 이어지는 콜론은 뜨거워진다는 말의 근거 수치를 불러옵니다.
`it is still unclear how much it will help` 의 `how much` 절은 평서문 어순입니다(`how much will it help` 는 틀림). 마지막 `, which` 는 바로 앞의 `the bonding layer` 가 아니라 `measured conductivity values` 를 받습니다. 둘 다 후보가 되는 자리라서 오해가 걱정되면 `The paper I read does not state them.` 으로 문장을 끊는 편이 낫습니다.

**핵심 표현**:
- `frees up routing space` — 배선 공간을 틔워 주다. `free up` 은 시간, 메모리, 예산에도 씁니다(`free up some time`).
- `spread the heat` — 열을 퍼뜨리다. 냉각판은 `a heat spreader`, 밖으로 내보내는 것은 `dissipate`.
- `quote it together with its source` — 출처를 붙여 인용하다. 숫자를 인용할 때도 동사는 `quote` 입니다.

**격식 짝**:
- refined: It remains unclear to what extent this measure will be effective in a commercial product. (작성)
- plain: We still don't know how much it'll actually help in a real product. (작성)
- refined: The reported value is simulated rather than measured and should be cited accordingly. (작성)
- plain: That number's from a simulation, so say so when you use it. (작성)

<sub>출처: 모범 단락(작성) — 굵은 표현과 수치(1 µm, 750 µm, 14 °C)는 배치에 인용된 IEEE Spectrum "Future Chips Will Be Hotter Than Ever"(James Myers) 문장과 claude-platform docs 안내문에서 가져옴</sub>
