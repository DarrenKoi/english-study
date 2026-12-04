# 2026-12-05 — 정독

오늘 배치의 영어는 말로 한 강의 자막뿐이라 um, like, right 같은 군더더기가 많아 그대로 인용할 단락이 없습니다. 대신 영상 내용을 글로 옮긴 **모범 단락 두 개**를 작성했습니다. 같은 내용이 말에서 글로 바뀔 때 무엇이 달라지는지 보는 게 오늘의 포인트입니다.

## 단락 1

When you boil it down, system design is about three things. The first is data: how it is created, moved, stored, and retrieved. The second is the flow of a request, which in its simplest form goes from the user to an application server and then to a database. Caches, search indexes, and message queues are added only when the basic flow can no longer keep up. The third, and the one interviewers press on most, is failure. At scale, disks crash, deploys introduce bugs, and operators flip the wrong switch, so a good design assumes that something is always broken somewhere. This is why the bulk of an interview is spent not on drawing the diagram but on asking what happens when one of its boxes goes down.

**문법·구조**: 첫 문장이 "세 가지"를 예고하고 `The first / The second / The third` 로 순서를 세워 단락 뼈대를 만듭니다. 말로 할 때의 "so the first thing ... right?"를 글에서는 이렇게 서수 주어로 바꿉니다. 첫째 항목은 콜론(`:`) 뒤에 수동 분사 넷(created, moved, stored, retrieved)을 나열해 짧게 끝냅니다. 둘째 항목의 `which in its simplest form goes ...` 는 앞 명사 flow 를 받는 비제한 관계절이라 쉼표가 붙고, 끼어든 `in its simplest form` 이 "가장 단순하게는"이라고 범위를 좁힙니다. `are added only when ... can no longer keep up` 은 수동태입니다. 누가 붙이는지보다 "언제 붙는지"가 중요해서 행위자를 뺐습니다. `The third, and the one interviewers press on most, is failure` 는 주어와 동사 사이에 삽입구를 넣어 강조하는 문어 구조입니다. 마지막 문장의 `not on A but on B` 는 대조를 한 문장에 압축합니다.

**핵심 표현**:
- `When you boil it down` — 단락을 여는 요약 신호. 글에서도 도입부에는 어울립니다.
- `keep up` — (늘어난 부하를) 감당하다, 따라가다. `can no longer keep up` 은 "더는 못 버틴다".
- `press on` — (질문으로) 파고들다, 집요하게 묻다.

**격식 짝**:
- refined: *Additional components are introduced only once the basic architecture can no longer sustain the load.* (작성)
- plain: *You only add more stuff when the simple setup can't keep up anymore.* (작성)

<sub>출처: 모범 단락(작성) — 영상 자막 0~1장 내용을 글로 재구성</sub>

---

## 단락 2

A single machine is simple to reason about, but it has a ceiling. You can tack on more RAM and a faster CPU for a while, yet sooner or later the hardware caps out. Scaling horizontally, by adding more servers behind a load balancer, removes that ceiling and also means that losing one server no longer takes the whole service down. The price is coordination. Once fifty servers share the work, someone has to decide which of them receives each request, notice when one has stopped responding, and keep a buggy release from reaching all of them at once. None of these problems exist on a single machine, which is exactly why it is worth knowing when the extra complexity pays off.

**문법·구조**: `simple to reason about` 은 "형용사 + to부정사 + 전치사"로 끝나는 구조입니다. reason about it 의 목적어 it 이 문장 주어(A single machine)로 올라가서 about 뒤가 비었습니다. 둘째 문장의 `for a while, yet sooner or later` 는 "한동안은 되지만 결국은"이라는 시간 대비이고, 접속사 yet 은 but 보다 글맛이 있습니다. `Scaling horizontally, by adding ...` 은 동명사 주어에 방법을 밝히는 `by -ing` 를 끼워 넣었고, 동사 두 개(removes, means)가 and 로 이어집니다. `The price is coordination.` 처럼 짧은 문장을 긴 문장 사이에 두면 리듬이 끊기면서 핵심이 박힙니다. 다섯째 문장은 `has to` 뒤에 동사원형 셋(decide, notice, keep)을 병렬로 나열합니다. 마지막의 `, which is exactly why ...` 는 앞 문장 전체를 받는 관계대명사 which 로 결론을 잇습니다.

**핵심 표현**:
- `has a ceiling` — 상한이 있다. 바로 뒤 `caps out` 과 짝을 이룹니다.
- `takes the whole service down` — 서비스 전체를 다운시키다. `take down` 의 목적어가 길면 뒤로 뺍니다.
- `pays off` — (들인 비용·수고가) 결국 값을 하다.

**격식 짝**:
- refined: *Vertical scaling is ultimately bounded by the limits of a single machine.* (작성)
- plain: *You can only beef up one box so much before it maxes out.* (작성)

<sub>출처: 모범 단락(작성) — 영상 자막의 수직·수평 확장 대목을 글로 재구성</sub>
