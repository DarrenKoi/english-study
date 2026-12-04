# 2026-12-05 — 새 표현

출처는 모두 pm_notes 대화(transcript)에 내가 붙여 넣은 시스템 디자인 강의 영상 자막입니다. 말로 한 강의라 군더더기(um, like, right)가 많지만 그만큼 원어민이 실제로 쓰는 구어 표현이 살아 있습니다.

## "when you boil it down"
- 레지스터: conversational
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 복잡해 보이는 걸 핵심만 남겨 정리할 때(발표·설명·구어)
- 한국어: 핵심만 추리면, 결국 따지고 보면
- 설명: 원문은 "initially it looks really really scary when you boil it down. It's just asking you okay what is a cache?" 국을 졸여 진액만 남긴다는 그림입니다. `boil A down to B`(A를 B로 압축하다)로도 씁니다.
- 예문: When you boil it down, most system design interviews are just users, a server, and a database.
- 유사어: in a nutshell (한마디로, 더 가벼움), at the end of the day (결국, 구어), essentially (문어 쪽)
- 반의어: spell it all out (하나하나 다 풀어 말하다)

## "underneath the hood" (= under the hood)
- 레지스터: conversational, technical
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 겉으로 보이는 기능 말고 내부 동작 원리를 말할 때(기술 설명·구어)
- 한국어: 내부적으로, 속을 들여다보면
- 설명: 원문은 "chapter 3 of the book, it's all about how actual databases work underneath the hood." 자동차 보닛(hood) 아래 엔진에서 온 말입니다. 표준형은 `under the hood` 이고 underneath 는 말할 때 늘어진 형태입니다.
- 예문: Under the hood, Cassandra writes everything to a memtable before flushing it to disk.
- 유사어: internally (문어·중립), behind the scenes (일반 상황에도 씀), at a low level (기술 문서)
- 반의어: on the surface (겉으로 보기엔)

## "scale to the moon"
- 레지스터: casual
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: "끝없이 커진다"를 과장해 말하는 유튜브·잡담 말투(문서·면접에서는 피함)
- 한국어: 한없이 확장되다
- 설명: 원문은 "the benefit of horizontal scaling is that we just can scale to the moon." 주식 커뮤니티의 "to the moon"(가격이 달까지 간다) 밈을 빌린 농담조입니다. 같은 영상의 "getting those tendies and making the moola"(돈 번다는 속어)도 같은 결입니다.
- 예문: DynamoDB will scale to the moon, but you pay for every read.
- 유사어: scale indefinitely (문어), scale without limit (중립), scale like crazy (구어, 영상에도 나옴)
- 반의어: hit a ceiling (한계에 부딪히다)

## "tack on (more RAM)"
- 레지스터: casual, conversational
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 원래 것에 대충 덧붙일 때, 별 고민 없이 얹는 느낌(구어)
- 한국어: (임시로) 덧붙이다, 얹다
- 설명: 원문은 "Eventually, we cannot just tack on more RAM." tack 은 압정입니다. 압정으로 꽂듯 쉽게 붙인다는 뜻이라 "근본 해결이 아니다"라는 뉘앙스가 따라옵니다.
- 예문: We can't keep tacking on more RAM; at some point we need a second server.
- 유사어: add on (중립), bolt on (나중에 억지로 붙인 느낌), throw in (구어, 덤으로 넣다)
- 반의어: strip out (걷어 내다)

## "it caps out"
- 레지스터: conversational, technical
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 성능·용량이 어느 지점에서 더 안 올라갈 때(기술 대화·구어)
- 한국어: 상한에 걸리다, 더 이상 안 늘어나다
- 설명: 원문은 "We can't just buy more CPU ... because it eventually caps out. We actually have a limit." cap 을 동사로 써서 "뚜껑이 닫힌다"는 그림입니다. `caps out at 64 GB` 처럼 at 으로 상한값을 붙입니다.
- 예문: A single Postgres instance caps out at around ten thousand writes per second on this hardware.
- 유사어: max out (최대치를 찍다, 거의 같은 뜻), plateau (성장이 정체되다, 문어 쪽), hit the limit (중립)
- 반의어: keep climbing (계속 오르다)

## "worst case, you just come across as really smart"
- 레지스터: conversational
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: "손해 볼 건 없다"고 권할 때. 최악을 가정해도 득이라는 화법(구어)
- 한국어: 최악이어도 똑똑해 보이는 정도다
- 설명: 원문은 "worst case you just come across as really smart if you're bringing up this kind of stuff." `come across as ~` 는 "(남에게) ~로 비치다"입니다. 앞의 `worst case` 는 `in the worst case` 를 줄인 구어 부사구입니다.
- 예문: Mention the write-ahead log anyway; worst case, you come across as someone who reads the docs.
- 유사어: there's no downside (손해 없다, 중립), it can't hurt (해서 나쁠 거 없다, 구어), you have nothing to lose (잃을 게 없다)
- 반의어: it could backfire (역효과가 날 수 있다)

## "by all means"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 상대가 하려는 일을 흔쾌히 권하거나 허락할 때(회의·메일·구어 모두)
- 한국어: 얼마든지, 꼭 그렇게 하세요
- 설명: 원문은 "Hey yall, if you want to learn a little bit more, by all means, watch another video." 허락을 구하는 말에 대답할 때("Can I join?" "By all means.")도 자주 씁니다. 정중하면서 열린 느낌입니다.
- 예문: If you have time before the review, by all means take a look at chapter three.
- 유사어: feel free to (편하게 ~하세요, 메일체), go ahead (그래요 하세요, 구어), please do (정중)
- 반의어: by no means (결코 ~아니다)

## "get you up to speed"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 새로 합류한 사람이나 뒤처진 사람을 현재 수준까지 끌어올릴 때(업무·구어)
- 한국어: (필요한 수준까지) 따라잡게 해 주다
- 설명: 원문은 "we fix your coding abilities, right? To get you actually up to speed." 본인이 주어면 `get up to speed on X`(X를 따라잡다)입니다. 온보딩에서 매우 흔한 표현입니다.
- 예문: Let me spend ten minutes getting you up to speed on how the review loop works.
- 유사어: bring someone up to date (최신 정보를 알려 주다, 정보 중심), onboard (조직에 적응시키다, 업무 용어), fill someone in (빠진 이야기를 채워 주다, 구어)
- 반의어: fall behind (뒤처지다)

## "it's worth knowing"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 필수는 아니지만 알아 두면 득이 되는 정보를 짚을 때(설명·문서)
- 한국어: 알아 둘 만하다
- 설명: 원문은 "you could conceivably get asked to explain these things ... So it's worth knowing." `worth + -ing` 는 "~할 가치가 있다"입니다. 영상의 "worth it to keep in mind" 는 비표준이고 `worth keeping in mind` 가 맞습니다.
- 예문: It's worth knowing that B-trees update pages in place while LSM trees only append.
- 유사어: good to know (가볍게, 구어), worth keeping in mind (기억해 둘 만하다), it pays to know (알면 이득이다, 약간 문어)
- 반의어: not worth bothering with (신경 쓸 가치 없다)

## "when it comes to (actually doing it)"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 이야기 범위를 특정 상황으로 좁힐 때(말·글 모두)
- 한국어: ~에 관해서라면, 막상 ~하는 단계가 되면
- 설명: 원문은 "they're really intimidated when it comes to actually doing it inside of an interview." to 가 전치사라 뒤에 동명사(doing)가 옵니다. `when it comes to do` 는 흔한 오류입니다.
- 예문: When it comes to picking a database, start from how the data will be read.
- 유사어: as for (~로 말하자면, 문어), in terms of (~면에서, 문서체), regarding (~에 관해, 격식)

## "the bulk of what you're going to get asked"
- 레지스터: conversational, professional
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 전체 중 대부분을 차지하는 몫을 말할 때(설명·보고)
- 한국어: ~의 대부분
- 설명: 원문은 "the bulk of what you're actually going to get asked in interviews ... is you draw out that diagram." bulk 는 "덩어리, 대부분"입니다. 뒤에 what 명사절을 붙이면 "~하게 될 것의 대부분"이 됩니다. `get asked` 는 be asked 의 구어 수동태입니다.
- 예문: The bulk of the work was rewriting chapter three after the review.
- 유사어: most of (중립), the lion's share of (가장 큰 몫, 관용), the majority of (문어, 셀 수 있는 것에 주로)
- 반의어: a fraction of (일부분)

## "at scale"
- 레지스터: technical, professional
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 사용자·데이터가 매우 많아진 상황을 전제할 때(기술 문서·설계 회의)
- 한국어: 대규모 환경에서
- 설명: 원문은 "at scale, when you've got thousands of things running ... things go wrong." 관사 없이 `at scale` 로 굳은 표현입니다. 작은 규모에서는 안 보이던 문제가 드러난다는 함의가 붙습니다.
- 예문: At scale, a one-in-a-million bug happens several times a day.
- 유사어: in production at volume (실서비스 대량 트래픽에서), at large scale (풀어 쓴 형태), under heavy load (부하 관점)
- 반의어: at small scale / on a single machine (소규모·한 대에서)

## "aren't stepping on (each other)"
- 레지스터: conversational, technical
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 동시에 움직이는 것들이 서로 간섭하지 않는다고 말할 때(구어 설명)
- 한국어: 서로 침범하지 않다, 간섭하지 않다
- 설명: 원문은 "the transactions that are happening aren't stepping on the other transaction and causing problems." ACID 의 격리성(Isolation)을 구어로 푼 말입니다. 사람 사이 영역 침범은 `step on someone's toes` 입니다.
- 예문: Each worker gets its own branch so the agents aren't stepping on each other's files.
- 유사어: interfere with (문어·중립), clash with (부딪치다), step on someone's toes (사람의 영역을 침범하다, 관용)
- 반의어: stay out of each other's way (서로 방해하지 않다)

## "if you happen to be interviewing at"
- 레지스터: conversational
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: "혹시 그런 경우라면"처럼 우연한 조건을 부드럽게 걸 때(구어·메일)
- 한국어: 혹시 ~하게 된다면, 마침 ~라면
- 설명: 원문은 "they can come up if you happen to be interviewing at some observability company." `happen to + 동사` 는 "우연히/마침 ~하다"이고 조건문 안에서 쓰면 가정을 한결 부드럽게 만듭니다.
- 예문: If you happen to be in the office tomorrow, could you check the build machine?
- 유사어: if by any chance (혹시라도, 정중), should you (도치 가정, 격식), in case (~할 경우에 대비해)

## "a little bit of a flair"
- 레지스터: conversational
- 출처: transcript:pm_notes (시스템 디자인 영상 자막)
- 맥락: 기본 내용에 자기만의 색깔·감각을 살짝 더한다고 말할 때(구어)
- 한국어: 약간의 내 스타일, 개성 한 스푼
- 설명: 원문은 "I'm going to be adding in like a little bit of a flair on ... what I think would be important." 자막엔 flare(섬광)로 잘못 적혀 있고 맞는 철자는 flair 입니다. `a flair for X` 는 "X에 대한 재능"이라는 다른 뜻도 있습니다.
- 예문: I kept the book's structure but added a little bit of a flair from my own interviews.
- 유사어: a personal touch (개인적 손길, 중립), a twist (변형·반전), my own spin on it (내 식대로 해석, 구어)
