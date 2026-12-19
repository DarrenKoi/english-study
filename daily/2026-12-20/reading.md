# 2026-12-20 — 정독

## 단락 1

Cleaned up: `git worktree list` now shows the main tree alone, and no `work/*` branches remain.

- **Registered worktrees:** there were none to remove.
- **Leftover folder:** I deleted `../skewnono-recipe-usage-v2`. It was not a git checkout any more, only 268K of Nuxt caches (`.nuxt`, `.data`, an empty `node_modules`) with no source files.
- **Recipe-usage work:** it is on `main` (`b124df35`, `2b9495c5`), so nothing was lost with that folder.

I left `origin/claude/confident-hopper-f66ngm` and the untracked `.scratch/` folders alone, since neither is a worktree.

**문법·구조**: 시제가 문장마다 하는 일이 다릅니다. 첫 줄은 현재(`now shows`, `remain`)로 지금 상태를 말합니다. 한 일은 과거(`I deleted`, `I left`), 지울 때의 사정도 과거(`was not … any more`)입니다. 그런데 "작업이 main 에 있다"는 지금도 참이라 현재 `it is on main` 으로 돌아오고, 거기서 `so nothing was lost` 라는 과거 결론이 나옵니다. 맨 앞 `Cleaned up:` 은 주어 없는 과거분사 한 단어로 판정을 먼저 내리고, 콜론 뒤에 그 증거를 댑니다. 불릿은 굵은 라벨과 콜론으로 "무엇 이야기인지"를 세운 뒤 한두 문장으로 닫습니다. 마지막 문장은 한 일이 아니라 *안 한 일*과 그 이유(`since neither is …`)입니다. 정리 보고에서 이 줄이 빠지면 읽는 사람이 "저건 왜 남았지" 하고 되묻게 됩니다.

**핵심 표현**:
- `shows the main tree alone` — 명사 뒤의 `alone` 은 "그것만"입니다. `only the main tree` 와 같은 뜻인데 뒤에 놓여 "혼자 남았다"는 그림이 더 살아납니다.
- `no work/* branches remain` — `There are no … left` 를 `no + 명사 + remain` 으로 줄인 문어형입니다.
- `nothing was lost with that folder` — 삭제를 알린 뒤 꼭 따라와야 하는 안심 문장. `with` 는 "함께 딸려서"입니다.

**격식 짝**:
- refined: No registered worktrees remained, so none required removal. (작성)
- plain: There weren't any worktrees left, so I had nothing to remove. (작성)
- refined: The two remaining items were left untouched, as neither is a worktree. (작성)
- plain: I didn't touch the other two. They aren't worktrees. (작성)

<sub>출처: transcript:skewnono-v3-nuxt f60442bc [assistant] worktree 정리 보고</sub>

---

## 단락 2

**1. How the model acts**
- Closed loop, not one-shot. Each step it reads the latest frames and recent mouse state, then predicts the next cursor action. Each prediction is one forward pass.
- Rate: a new prediction "about every 133 ms, or as fast as the network and the GPU allow." Frames are about 200 ms apart on a 4090-class GPU. The server turns each prediction into 4 mouse states, 33 ms apart. The blog says actual execution speed depends on inference and network latency.
- Action space (gesture types per the model card): move, hold, click, double click, right click, scroll up, scroll down. The blog lists left/right click, double click, drag-and-drop and scroll.
- Drag is done as hold at the start, move while held, then release at the destination. Dedicated mouse down/up, keyboard typing and hotkeys: not stated.

**문법·구조**: 모델이 늘 하는 동작을 적는 글이라 전부 현재 시제입니다. 첫 불릿은 조각 문장(`Closed loop, not one-shot.`)으로 판정부터 내립니다. 뒤의 `Each step it reads …, then predicts …` 에서 `Each step` 은 전치사 없이 부사로 쓰였고(`every time` 과 같은 자리), `then` 이 두 동작의 순서를 잇습니다. 눈여겨볼 것은 출처 표시입니다. `The blog says`, `The blog lists`, `per the model card` 가 문장마다 붙어서 블로그와 모델 카드의 말이 조금 다른 것(동작 목록)을 섞지 않고 나란히 보여 줍니다. 직접 인용은 숫자가 걸린 구절에만 따옴표로 씁니다. 수동태는 `Drag is done as …` 한 번인데, 누가 하는지가 아니라 드래그가 어떤 순서로 이뤄지는지가 요점이라 그렇습니다. 마지막 `…: not stated.` 는 "페이지에 없으면 없다고 하라"는 지시를 그대로 따른 꼴로, 모르는 것을 추측으로 메우지 않습니다.

**핵심 표현**:
- `as fast as the network and the GPU allow` — 상한을 조건에 맡기는 말. `allow` 뒤에 목적어가 없는 것이 이 틀의 특징입니다(`as far as time allows`).
- `33 ms apart` — 명사 뒤에 붙어 간격을 말합니다. `at 33 ms intervals` 보다 짧습니다.
- `hold at the start, move while held, then release` — `while held` 는 `while it is held` 를 줄인 것. 접속사 뒤에서 주어와 be 동사가 같이 빠집니다.

**격식 짝**:
- refined: The model operates in a closed loop rather than emitting a single set of coordinates. (작성)
- plain: It keeps watching the screen and correcting itself. It doesn't just guess the spot once. (작성)
- refined: Support for keyboard input is not stated in any of the three sources. (작성)
- plain: None of the three pages say whether it can type. (작성)

<sub>출처: transcript:pm-notes c3e7edae subagent ac84e9ae [assistant] Dexter 조사 보고</sub>
