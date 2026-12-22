---
title: IT 공부 Day 14~18 묶음: HTTPS부터 로드 밸런서까지 · SQL CASE
category: IT 공부
date: 2026-12-21
toc: true
summary: 12월 17일부터 21일까지 푼 IT 확인 문제 5개(HTTPS, 쿠키·세션·토큰, 캐시, CDN, 로드 밸런서)와 12월 17일 SQL CASE 문제를 한 편에 묶었다. 요청 하나가 브라우저에서 DB까지 가는 길 위에 다섯 개념이 차례로 놓인다.
---
## 들어가며

12월 17일부터 21일까지 아침마다 받은 IT 개념 5개와, 그중 SQL까지 푼 12월 17일의 CASE 문제를 한 편으로 묶었다. 길어서 위 목차에서 바로 이동할 수 있게 했다. 화면 오른쪽 아래의 "↑ 목차" 버튼을 누르면 언제든 목차로 돌아온다.

- **범위**: Day 14 HTTPS와 TLS, Day 15 쿠키·세션·토큰, Day 16 캐시, Day 17 CDN, Day 18 로드 밸런서, SQL CASE 표현식
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 날마다 확인 문제 1개를 풀었다.
- **결과**: IT 확인 문제 5개는 모두 ②를 골라 맞혔다. 다만 맞힌 답에도 빠진 부분이 있어 날마다 보충을 받았다. Day 16·17은 문제가 나간 날보다 늦게(12월 21일) 답했다. SQL CASE는 2문제 중 정답 1개, 부분 정답 1개였다.
- **아직 안 푼 것**: 12월 18~21일의 SQL 문제(EXISTS, UNION, 셀프 조인, 윈도우 함수)는 풀지 않아 이 글에 없다.
- 예제는 모두 직접 실행한 결과다. 측정 조건: 내 노트북이 아니라 클라우드 리눅스. 그림의 노랑은 사용자, 파랑은 처리, 초록 원통은 저장, 빨강은 문제가 생기는 곳이다.

## 한 장으로 보기: 요청 하나가 지나가는 길

다섯 개념은 따로 배웠지만, 실제로는 요청 하나가 지나가는 길 위에 차례로 놓여 있다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 452" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="사용자의 요청은 HTTPS로 암호화되어 가장 가까운 CDN 엣지로 간다. 정적 파일이 엣지에 있으면 바로 응답하고, 없거나 API 요청이면 로드 밸런서가 서버 A, B, C 중 하나로 보낸다. 서버들은 세션을 Redis 같은 공유 저장소에서 찾고, 데이터는 캐시를 먼저 본 뒤 없을 때만 DB로 간다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>사용자의 요청은 HTTPS로 암호화되어 가장 가까운 CDN 엣지로 간다. 정적 파일이 엣지에 있으면 바로 응답하고, 없거나 API 요청이면 로드 밸런서가 서버 A, B, C 중 하나로 보낸다. 서버들은 세션을 Redis 같은 공유 저장소에서 찾고, 데이터는 캐시를 먼저 본 뒤 없을 때만 DB로 간다</title><defs><marker id="fig-trip-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-trip-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker><marker id="fig-trip-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA5B1"/></marker></defs><rect x="90" y="12" width="160" height="40" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="170.0" y="25.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">사용자 브라우저</text><text x="170.0" y="39.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">쿠키·토큰 (Day 15)</text><path d="M170,52 L170,82" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><text x="178" y="68" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">HTTPS 암호화·인증서 확인 (Day 14)</text><rect x="90" y="84" width="160" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="97.5" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CDN 엣지 (Day 17)</text><text x="170.0" y="110.5" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">정적 파일 히트 → 바로 응답</text><path d="M170,124 L170,154" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><text x="178" y="140" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">미스·API 요청</text><rect x="90" y="156" width="160" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="169.5" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">로드 밸런서 (Day 18)</text><text x="170.0" y="182.5" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">헬스 체크·분배</text><rect x="24" y="238" width="84" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="66.0" y="255.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">서버 A</text><path d="M170,196 L66,236" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><rect x="128" y="238" width="84" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="255.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">서버 B</text><path d="M170,196 L170,236" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><rect x="232" y="238" width="84" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="274.0" y="255.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">서버 C</text><path d="M170,196 L274,236" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><path d="M20,316 A70.0,6 0 0 0 160,316 V356 A70.0,6 0 0 1 20,356 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="90.0" cy="316" rx="70.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="90.0" y="332.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">공유 세션</text><text x="90.0" y="346.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">Redis (Day 18)</text><path d="M180,316 A70.0,6 0 0 0 320,316 V356 A70.0,6 0 0 1 180,356 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="250.0" cy="316" rx="70.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="250.0" y="332.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">캐시 (Day 16)</text><text x="250.0" y="346.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">TTL·무효화</text><path d="M66,272 L80,308" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><path d="M274,272 L256,308" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-trip-a)"/><path d="M180,400 A70.0,6 0 0 0 320,400 V434 A70.0,6 0 0 1 180,434 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="250.0" cy="400" rx="70.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="250.0" y="420.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">DB</text><path d="M250,362 L250,392" fill="none" stroke="#D64545" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#fig-trip-r)"/><text x="256" y="380" font-size="10" font-weight="400" fill="#D64545" text-anchor="start" dominant-baseline="central">미스일 때만</text><text x="90" y="410" font-size="10" font-weight="400" fill="#D64545" text-anchor="middle" dominant-baseline="central">서버 메모리 세션이면</text><text x="90" y="425" font-size="10" font-weight="400" fill="#D64545" text-anchor="middle" dominant-baseline="central">다른 서버로 가는 순간</text><text x="90" y="440" font-size="10" font-weight="700" fill="#D64545" text-anchor="middle" dominant-baseline="central">로그인이 풀린다</text></svg></div>

## Day 14 HTTPS와 TLS (12/17)

### 핵심

HTTPS는 HTTP를 **TLS**로 감싼 것이다. TLS는 세 가지를 한다.

| 하는 일 | 뜻 | 없으면 |
|---|---|---|
| 암호화 | 내용을 아무도 못 읽게 | 도청 |
| 무결성 | 중간에 바뀌지 않았음을 확인 | 변조 |
| 인증 | 상대가 진짜 그 서버인지 확인 | 중간자 공격 |

- 처음 만나는 상대와는 정해 둔 비밀 키가 없다. 그래서 키 교환(ECDHE)으로 양쪽이 같은 **세션 키**를 각자 계산한다. 키 자체는 네트워크로 보내지 않는다.
- 공개키 방식은 느려서 키를 합의할 때만 쓰고, 본문은 빠른 대칭키로 암호화한다.
- **인증서**는 "이 도메인의 공개키는 이것"이라고 CA가 서명으로 보증한 것이다. 브라우저는 서명, 도메인 일치, 유효 기간을 검사한다.
- 비용: TCP 핸드셰이크(왕복 1번) 위에 TLS 1.3 핸드셰이크(왕복 1번)가 더 붙는다. [Day 12](/blog/it-day12-tcp-connection-round-trunc/)의 연결 재사용이 HTTPS에서 더 중요한 이유다.

### 예제: 검증을 끄면 무엇이 남고 무엇이 사라지나

로컬에 자체 서명 인증서로 TLS 서버를 띄우고 Python으로 접속했다.

```text
검증 켬: 실패 - self-signed certificate
검증 끔: 성공, TLSv1.3, 암호 TLS_AES_256_GCM_SHA384, 2.2ms
검증 끔: 성공, TLSv1.3, 암호 TLS_AES_256_GCM_SHA384, 2.3ms
검증 끔: 성공, TLSv1.3, 암호 TLS_AES_256_GCM_SHA384, 2.0ms
```

검증을 꺼도 TLS 1.3과 AES-256 암호화는 그대로였다. 사라진 건 "상대가 누구인가"를 확인하는 단계 하나다. 이 상태에서는 가짜 서버가 자기 인증서를 내밀어도 똑같이 "성공"한다.

### 내 답과 보충

확인 문제: 사내 API에서 인증서 오류가 나자 `verify=False`로 꺼서 성공시킨 선택에 대한 설명. ②를 골랐다.

> 2 : 인증서는 내가 소통하고 있는 주체를 인증하는 것이기 때문에 인증서가 없으면 상대를 보장할 수 없다.

인증서의 역할(상대 인증)은 정확히 짚었다. 보충으로 받은 건, 검증을 꺼도 **인증서가 없어지는 게 아니라** 서버는 여전히 인증서를 보내고 **내가 검사하지 않을 뿐**이라는 점이다. 위 예제처럼 암호화는 유지되지만 상대가 가짜여도 알 수 없다. 운영에서는 사내 CA를 신뢰 목록에 추가해서 해결한다.

## Day 15 쿠키·세션·토큰 (12/18)

### 핵심

HTTP는 요청마다 상대를 기억하지 못한다(무상태). 로그인 상태를 이어 가려면 어딘가에 기억해야 한다.

| | 세션 | 토큰(JWT) |
|---|---|---|
| 상태를 들고 있는 곳 | 서버 저장소 (`세션 ID → 사용자`) | 클라이언트 (서명된 문자열) |
| 서버가 하는 일 | 요청마다 저장소 조회 | 서명만 계산해 비교 |
| 즉시 폐기 | 쉽다 (저장소에서 지움) | 어렵다 (만료 전까지 유효) |
| 서버 늘리기 | 공유 저장소가 필요 | 쉽다 |

- JWT 안의 내용은 **암호화가 아니라 서명**이다. 누구나 읽을 수 있으니 비밀번호 같은 값을 넣으면 안 된다.
- 쿠키 보안 속성: `HttpOnly`(자바스크립트가 못 읽음 → XSS 완화), `Secure`(HTTPS에서만 전송), `SameSite`(다른 사이트가 유발한 요청에는 안 붙임 → CSRF 완화).
- 보완책: 접근 토큰은 짧게(예: 15분), 재발급용 리프레시 토큰은 서버에 저장해 폐기할 수 있게 둔다.

### 예제: 토큰은 읽히지만 바꿀 수는 없다

Python 표준 라이브러리로 HS256 토큰을 직접 만들었다.

```text
토큰 가운데 조각을 키 없이 풀면: {"sub": "A", "role": "user", "exp": 1766400000}
원래 토큰 검증: True
role을 admin으로 바꾼 토큰 검증: False
차단 목록 방식: 서버가 요청마다 목록을 조회 → 거절
```

키가 없어도 내용은 그대로 읽혔다. 하지만 `role`을 `admin`으로 바꾸자 서명이 맞지 않아 거절됐다. 마지막 줄의 차단 목록은 즉시 차단이 되지만, 서버가 요청마다 목록을 조회해야 한다.

### 내 답과 보충

확인 문제: 서명만 검증하는 24시간 JWT에서 계정 탈취 신고가 왔을 때 즉시 막는 방법. ②를 골랐다.

> 2번 : 토큰은 입장권이니 누가 가져가도 진짜 나인지를 구별할 수는 없다. 그렇기에 그 입장권의 번호를 빠르게 차단하거나. 유효기간을 줄이거나 , 폐기하고 재발급해주는 구조로 가야한다

토큰을 가진 사람을 곧 본인으로 취급한다는 점(bearer)을 정확히 짚었다. 보충으로 받은 건, "번호를 차단"하려면 서버가 **토큰 ID 차단 목록을 요청마다 조회**해야 해서 조회가 없다는 JWT의 장점이 줄고 세션과 비슷해진다는 점이다. 오답도 함께 정리했다. 비밀번호를 바꿔도 이미 발급된 토큰은 무효가 되지 않고(③), 내 브라우저의 쿠키를 지워도 공격자가 가진 토큰은 그대로다(④).

## Day 16 캐시 (12/19)

### 핵심

캐시는 자주 쓰는 결과를 더 빠른 곳에 복사해 두는 것이다. 대가는 **원본과 복사본이 어긋날 수 있다**는 점이다.

- **적중률이 전부다.** 평균 시간 = 히트율 × 캐시 시간 + (1 − 히트율) × 원본 시간. 캐시 1ms, DB 50ms로 가정하면 히트율 90%일 때 5.9ms, 50%일 때 25.5ms다.
- **캐시 어사이드**: 캐시에서 찾고, 없으면 DB에서 읽어 TTL과 함께 캐시에 넣는다.
- **무효화가 어렵다.** 캐시는 원본이 바뀐 걸 모른다. TTL만 믿으면 TTL 동안 옛 값이 나가고, 변경할 때 키를 지우면 신선하지만 삭제를 빠뜨리면 옛 값이 남는다.
- **스탬피드**: 인기 키의 TTL이 끝나는 순간 요청이 한꺼번에 DB로 몰린다. TTL에 무작위 편차를 주거나, 한 요청만 다시 계산하게 락을 건다.
- 재고·잔액·결제 금액처럼 정확해야 하는 값은 최종 판단을 DB에서 한다([Day 5 경쟁 상태](/blog/db-race-condition-atomic-update/)와 같은 계열).

### 예제: 가격을 바꿨는데 10분 동안 옛 가격

TTL 10분 캐시 어사이드를 시계를 직접 움직여 돌려 봤다.

```text
0분 읽기: (10000, '미스')
1분 가격을 8000으로 변경 후 읽기: (10000, '히트')   ← 옛 값
9분 읽기: (10000, '히트')
10분 읽기: (8000, '미스')   ← TTL 끝나서 새 값
11분 7000으로 변경 + 캐시 키 삭제 후 읽기: (7000, '미스')   ← 바로 새 값
```

가격을 바꾸고도 9분 동안 옛 값이 "히트"로 나갔다. 바꿀 때 캐시 키를 지우자 다음 읽기에서 바로 새 값이 나왔다.

### 내 답과 보충

확인 문제: TTL 10분 캐시 어사이드에서 가격을 바꿔도 최대 10분간 옛 가격이 보이는 이유와 해결. ②를 골랐다(문제는 12/19에 나갔고 답은 12/21에 했다).

> 2번 : 이전에 캐시된 값이 아직 수명이 남아있어 발생하는 현상이므로 수명을 줄여 격차를 줄이거나 결제는 DB 를 확인하는 방식으로 캐시와 맞지 않으면 결제를 거절하고 다시 보여주는 방식이면 문제는 없을 것 같다.

원인과 "정확해야 하는 결제는 최종 판단을 DB에서"라는 설계를 짚었다. 빠진 두 가지를 보충받았다.

1. 가격을 바꿀 때 그 캐시 키를 **지우면(무효화)** TTL을 기다리지 않고 바로 반영된다. 위 예제의 11분이 그 경우다.
2. TTL을 줄이면 미스가 늘어 **DB 부하가 커진다.** 인기 키는 만료 순간 스탬피드 위험도 있다.

결제할 때 캐시와 DB가 다르면 거절하고 다시 보여 주는 방식은 실무에서도 쓰는 방어선이다. 다만 사용자가 거절을 겪으니 무효화를 함께 두는 게 좋다.

## Day 17 CDN (12/20)

### 핵심

CDN은 전 세계 엣지 서버에 원본의 파일을 캐시해 두고, 가장 가까운 엣지가 대신 응답하는 구조다. 어제 배운 캐시를 지리적으로 흩어 놓은 것이다.

- **가까우면 빠른 이유는 물리 한계다.** 서울↔미국 동부는 왕복만 대략 150~200ms다(일반적 대략치). 연결을 맺는 데 왕복을 여러 번 쓰니, 엣지가 가까우면 연결 비용 자체가 줄어든다.
- 흐름: DNS가 가장 가까운 엣지로 안내 → 엣지에 있으면 히트(원본은 모름) → 없으면 원본에서 받아 `Cache-Control`만큼 저장.
- **원본 보호**: 히트율 95%면 원본에는 요청의 5%만 간다.
- **무효화 두 가지**: purge(엣지에 삭제 요청, 전 세계 전파에 시간이 걸리고 횟수 제한이 있을 수 있음)와 **파일명 버저닝**(`app.3f9a.js`처럼 내용 해시를 이름에 넣어 새 URL로 배포).
- 개인화 응답은 캐시하면 안 된다. 로그인 사용자의 응답에는 `Cache-Control: private` 또는 `no-store`를 준다([Day 15](#sec-7)와 연결).

### 예제: 내용이 바뀌면 이름이 바뀐다

파일 내용의 SHA-256 앞 4자리를 이름에 넣어 봤다.

```text
banner.50f4.jpg  ← old banner
banner.a96d.jpg  ← new banner
```

내용이 바뀌면 이름이 바뀌니, 엣지에 남은 옛 `banner.50f4.jpg`와 충돌할 일이 없다. 새 페이지는 처음부터 `banner.a96d.jpg`를 요청한다.

### 내 답과 보충

확인 문제: `banner.jpg`를 같은 이름으로 교체했는데 `max-age=1일` 때문에 일부 지역에서 옛 이미지가 보이는 이유와 해결. ②를 골랐다(문제는 12/20에 나갔고 답은 12/21에 했다).

> 2 : 변경에 대한 전파는 TTL이 만료되기 전까지는 완벽하게 될 수 없기에 엣지의 일부는 아직 이전 파일을 들고 있을 수 있다.

원인(엣지마다 TTL이 남은 옛 사본을 들고 있어 **일부 지역만** 옛 이미지가 보임)은 정확히 짚었다. 보충으로 받은 건, "TTL 전에는 전파가 불가능"은 기본 동작일 뿐이고 해결 수단이 둘 있다는 점이다. purge로 엣지 사본을 지우게 하거나, 위 예제처럼 파일명에 버전·해시를 넣어 새 URL로 배포한다. TTL을 늘리면 옛 파일이 더 오래 남고(④), CDN은 원본이 바뀌어도 자동으로 즉시 갱신하지 않는다(③).

## Day 18 로드 밸런서 (12/21)

### 핵심

로드 밸런서(LB)는 요청을 받아 여러 서버 중 지금 일할 수 있는 한 대를 골라 넘겨준다. 사용자는 주소 하나만 알면 된다.

| 분배 방식 | 고르는 기준 | 잘 맞는 경우 |
|---|---|---|
| 라운드 로빈 | A → B → C 순서대로 | 요청 무게가 비슷할 때 |
| 최소 연결 | 지금 처리 중인 요청이 가장 적은 서버 | 요청마다 걸리는 시간이 들쭉날쭉할 때 |
| IP 해시 | 사용자 IP의 해시값 | 같은 사용자를 같은 서버로 보낼 때 ([Day 10](/blog/it-day10-hash-table/)과 같은 발상) |

- **헬스 체크**: 서버의 `/health`를 주기적으로 불러, 몇 번 연속 실패하면 분배에서 뺀다. 너무 깐깐하게 DB까지 보면 DB가 잠깐 느려질 때 모든 서버가 동시에 빠져 전체 장애가 난다.
- **L4와 L7**: L4는 IP·포트로 나눠 빠르고, L7은 URL·헤더·쿠키를 보고 나눈다(`/api`는 API 서버로). HTTPS 복호화를 LB가 맡는 경우도 많다([Day 14](#sec-3)).
- LB도 한 대면 단일 장애점이라 이중화하거나 관리형 LB를 쓴다.

### 예제: 서버 메모리 세션 + 라운드 로빈

서버 3대가 각자 메모리에 세션을 두고, 라운드 로빈으로 사용자 100명이 로그인 후 요청 5개씩 보내게 했다.

| 세션 저장 위치 | 요청 수 | 로그인이 풀린 요청 |
|---|---|---|
| 각 서버 메모리 | 500 | 400 (80%) |
| 공유 저장소 | 500 | 0 (0%) |

이 실험은 요청이 A→B→C 순서대로 정확히 돌아서 5개 중 4개가 다른 서버로 갔다. 실제로는 여러 사용자의 요청이 섞이니 "가끔" 풀리는 것처럼 보이지만, 서버가 3대면 다음 요청이 다른 서버로 갈 확률은 대략 3분의 2다.

### 내 답과 보충

확인 문제: 서버 3대 + 라운드 로빈 LB에서 세션이 서버 메모리에 있어 로그인 직후 가끔 로그아웃되는 원인과 해결. ②를 골랐다.

> 2 : 세션을 발행한 주체가 A 서버라면 B 서버에 요청시 당연히 안되어야 하는게 맞다. 따라서 이 인증의 관리를 Redis 같은 공유저장소에 옮겨서 관리하거나 하나의 서버에서 작업이 진행될 수 있도록 스티키 세션 적용해야 한다.

원인과 두 해결책(공유 저장소, 스티키 세션)을 모두 짚었다. 덧붙여 받은 건, 스티키 세션은 그 서버가 죽으면 세션이 사라지고 부하도 고르게 안 나뉜다는 점이다. 서버를 자유롭게 늘리고 빼려면 상태를 서버 밖(Redis, 토큰)에 두는 쪽이 기본 방향이다. 최소 연결로 바꿔도 요청이 다른 서버로 가는 건 그대로이고(③), 헬스 체크 주기는 세션과 상관없다(④).

## SQL CASE 표현식 (12/17)

### 핵심

`CASE`는 조건에 따라 보여 줄 값을 고른다. 위에서부터 차례로 검사해 **처음 참인 WHEN**의 값을 쓰고, 아무것도 참이 아니면 `ELSE` 값을 쓴다.

| 문법 | 뜻 |
|---|---|
| `CASE WHEN 조건1 THEN 값1 WHEN 조건2 THEN 값2 ELSE 값3 END` | 처음 참인 조건의 값 |
| `CASE WHEN 열 IS NULL THEN '없음' ELSE '있음' END` | NULL 여부로 나누기 |
| `... END AS 별명` | 결과 열 이름 붙이기 |

### 예제: WHEN 순서와 NULL 판단 (SQLite 3.53.1)

문제 1의 student_score(지아 95, 민준 82, 서연 67, 도윤 90)와 문제 2의 member(민준·도윤은 phone이 NULL)로 돌렸다.

```sql
-- WHEN 순서 그대로 (90 먼저)
CASE WHEN score >= 90 THEN 'A' WHEN score >= 80 THEN 'B' ELSE 'C' END
-- (지아 A) (민준 B) (서연 C) (도윤 A)

-- WHEN 순서를 뒤집으면 (80 먼저)
CASE WHEN score >= 80 THEN 'B' WHEN score >= 90 THEN 'A' ELSE 'C' END
-- (지아 B) (민준 B) (서연 C) (도윤 B)    ← 95점도 80 이상이라 먼저 걸림

-- NULL 판단
CASE WHEN phone IS NULL THEN '없음' ELSE '있음' END   -- 민준·도윤 '없음' ✔
CASE WHEN phone ISNULL  THEN '없음' ELSE '있음' END   -- SQLite에서는 같은 결과
CASE WHEN phone = NULL  THEN '없음' ELSE '있음' END   -- 넷 다 '있음' ✘
```

- WHEN 순서를 뒤집으면 95점도 `>= 80`에 먼저 걸려 B가 됐다. 큰 조건부터 써야 한다.
- 내가 쓴 `phone ISNULL`은 **SQLite에서는 돌아갔다.** SQLite가 `ISNULL`을 `IS NULL`과 같은 뜻으로 받아 주기 때문이다. Oracle(SQLD 기준)에서는 `IS NULL`로 띄어 써야 하고, SQL Server의 `ISNULL(열, 값)`은 NULL을 다른 값으로 바꾸는 전혀 다른 함수다. 이 부분은 Oracle에서 실행해 보지 않고 문서로 확인했다.
- `= NULL`은 어떤 행에도 참이 되지 않아 넷 다 '있음'이 됐다.

### 내 답과 보충

문제 1(90점 이상 A, 80점 이상 B, 나머지 C)은 **정답**이었다.

```sql
SELECT name,
          CASE WHEN score >= 90 THEN 'A' 
                  WHEN score >= 80 THEN 'B'
                  ELSE 'C' END AS grade
FROM student_score 
ORDER BY student_id
```

CASE 구조, WHEN 순서, 별명, 정렬까지 맞았다. 문장 끝 `;`만 빠졌다. [12/16 SQL](/blog/it-day13-http-methods-to-char/) 두 문제에서 모두 빠졌던 `ORDER BY`를 이번에는 챙겼다.

문제 2(전화번호가 없으면 '없음', 있으면 '있음')는 **부분 정답**이었다.

```sql
SELECT name,
          CASE WHEN phone ISNULL THEN '없음'
                  ELSE '있음' END AS has_phone
FROM member
ORDER BY member_id
```

| 고칠 곳 | 내가 쓴 것 | 바른 것 |
|---|---|---|
| NULL 판단 | `phone ISNULL` | `phone IS NULL` (띄어 쓰기) |
| 문장 끝 | 없음 | `;` |

CASE 구조와 결과 논리는 맞았다. 위 예제처럼 SQLite에서는 결과까지 같았지만, 시험 기준(Oracle)에서는 띄어 써야 한다.

## 정리 3줄

1. HTTPS는 암호화·무결성·인증을 하고, 인증서 검증을 끄면 암호화는 남아도 상대가 누구인지 모르게 된다. 토큰은 서명이라 읽히지만 바꿀 수 없고, 서버가 기억하지 않아 즉시 폐기가 어렵다.
2. 캐시와 CDN은 모두 "복사본이 원본과 어긋난다"는 같은 문제를 갖고, 해결은 변경 시 무효화(키 삭제, purge)나 이름 바꾸기(파일명 해시)다.
3. 로드 밸런서 뒤에 서버를 여러 대 두려면 세션 같은 상태를 서버 밖에 둔다. SQL CASE는 위에서부터 처음 참인 WHEN을 쓰니 큰 조건부터, NULL은 `IS NULL`로 판단한다.

## 출처

- RFC 8446 The Transport Layer Security (TLS) Protocol Version 1.3: [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc8446)
- Python, `ssl` — TLS/SSL wrapper: [docs.python.org](https://docs.python.org/3/library/ssl.html)
- RFC 7519 JSON Web Token (JWT): [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc7519)
- MDN, Using HTTP cookies: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies)
- MDN, Cache-Control: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Cache-Control)
- RFC 9111 HTTP Caching: [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc9111)
- SQLite, SQL Language Expressions (CASE, ISNULL): [sqlite.org](https://www.sqlite.org/lang_expr.html)
- Oracle Database SQL Language Reference, CASE Expressions: [docs.oracle.com](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/CASE-Expressions.html)
- 강의 없이 튜터와 문답으로 공부했다. 예제 결과는 직접 실행한 것이다.
