---
title: IT 기초 레벨 테스트 8/10과 Day 1 API
category: IT 공부
date: 2026-12-06
summary: 객관식 10문항 레벨 테스트에서 틀린 두 문제(스레드 메모리, 이진 탐색)와, 공부 첫날 주제였던 API를 정리했다. 이진 탐색은 100만 개에서 20번이면 끝난다.
---
## 들어가며

IT 개념을 매일 하나씩 공부하기 시작하면서, 어디서부터 할지 정하려고 12월 5일에 객관식 10문항 레벨 테스트를 봤다. 이 글은 그 결과와, 그보다 하루 앞선 Day 1(12월 4일) 주제 API를 묶은 것이다.

- **레벨 테스트**: 8/10, 판정은 초중급이다. 문항이 10개뿐이라 대략적인 추정이다.
- **공부 순서**: 틀린 것부터 시작해서 운영체제·알고리즘 → 자료구조 → 네트워크·웹 → DB → 클라우드·운영 → 보안 → 분산 시스템·AI 순으로 간다.
- **Day 1 API**: 그날 무엇을 묻고 답했는지 기록이 남아 있지 않다. 그래서 API 부분은 학습 기록이 아니라 개념 정리이고, "내가 헷갈렸던 것"에도 넣지 않았다.
- 그림의 노랑은 입력, 파랑은 처리, 초록 원통은 저장이다.

## 레벨 테스트 결과

| 맞힌 주제 | 틀린 주제 |
|---|---|
| DNS, RAM, HTTP 404, 스택, DB 인덱스, TCP, 비밀번호 해시, 멱등성 | 6번 스레드의 메모리 공유, 9번 이진 탐색의 시간 복잡도 |

6번은 Day 2에서 따로 공부했다. → [운영체제: 프로세스와 스레드, 그리고 경쟁 상태](/blog/os-process-thread/)

## 9번: 이진 탐색은 O(log n)

이진 탐색은 **정렬된** 목록에서 가운데 값을 보고, 찾는 값이 더 작으면 왼쪽 절반, 크면 오른쪽 절반만 남긴다. 한 번 볼 때마다 후보가 절반으로 줄어든다.

- n개가 1개가 될 때까지 반으로 나누는 횟수가 log₂n이다. 그래서 시간 복잡도는 **O(log n)**, 곧 로그 시간이다.
- 하나씩 차례로 보는 선형 탐색은 최악에 n번을 봐야 해서 O(n)이다.
- 조건은 "정렬되어 있을 것"이다. 정렬이 안 된 목록에는 쓸 수 없다.

### 직접 세어 본 횟수

정렬된 0, 1, 2, … n−1에서 맨 끝 값(선형 탐색에 가장 불리한 값)을 찾았다. Python 3.13에서 실행했다.

```py
def binary(arr, x):
    lo, hi, steps = 0, len(arr) - 1, 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if arr[mid] == x: return steps
        if arr[mid] < x: lo = mid + 1
        else: hi = mid - 1
    return steps
```

| n | 선형 탐색 | 이진 탐색 | log₂n |
|---|---|---|---|
| 1,000 | 1,000번 | 10번 | 10.0 |
| 1,000,000 | 1,000,000번 | 20번 | 19.9 |
| 1,000,000,000 | 10억 번(계산값) | 30번 | 29.9 |

10억 개의 선형 탐색은 실제로 돌리지 않고 n번으로 적었다. 데이터가 1000배 늘 때마다 이진 탐색은 10번씩만 늘어난다. 레벨 테스트에서 맞힌 **DB 인덱스**도 같은 생각이다. 정렬된 구조(B+트리)를 만들어 두고 전부 훑지 않게 한다.

## Day 1: API

API(Application Programming Interface)는 프로그램끼리 주고받는 **약속된 창구**다. 어떤 주소로, 어떤 형식으로 요청하면, 어떤 형식으로 답을 준다는 약속이다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 270" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="날씨 앱은 서버의 API에 정해진 형식으로 요청을 보내고, 서버는 DB를 조회해 JSON으로 응답한다. 앱은 서버 내부를 몰라도 API 약속만 알면 된다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>날씨 앱은 서버의 API에 정해진 형식으로 요청을 보내고, 서버는 DB를 조회해 JSON으로 응답한다. 앱은 서버 내부를 몰라도 API 약속만 알면 된다</title><defs><marker id="fig-api-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-api-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="10" y="8" width="320" height="82" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">클라이언트 (내 휴대폰)</text><rect x="30" y="34" width="140" height="40" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="100.0" y="54.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">날씨 앱</text><rect x="10" y="132" width="320" height="130" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="147" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">서버</text><rect x="20" y="160" width="160" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="100.0" y="175.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">API (정해진 창구)</text><text x="100.0" y="189.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">주소·형식이 약속됨</text><path d="M232,162 A43.0,6 0 0 0 318,162 V200 A43.0,6 0 0 1 232,200 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="275.0" cy="162" rx="43.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="275.0" y="184.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">DB</text><path d="M90,74 L90,158" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-api-a)"/><text x="84" y="104" font-size="11" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">요청</text><text x="84" y="119" font-size="10" font-weight="400" fill="currentColor" text-anchor="end" dominant-baseline="central">GET /weather</text><path d="M150,160 L150,76" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-api-a)"/><text x="156" y="104" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">응답</text><text x="156" y="119" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">JSON</text><path d="M180,181 L230,181" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-api-a)"/><text x="205" y="172" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">조회</text><text x="170" y="236" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">앱은 서버 안을 몰라도 약속만 알면 된다</text></svg></div>

- 날씨 앱은 서버 안에 DB가 어떻게 생겼는지 몰라도 된다. `GET /weather?city=Seoul`처럼 약속된 요청만 보내면 정해진 모양(JSON)으로 답이 온다.
- 반대로 서버는 안쪽을 바꿔도 약속만 지키면 앱을 고칠 필요가 없다.
- 웹 API는 보통 HTTP 위에서 동작한다. 레벨 테스트에서 맞힌 **404**는 "그 주소에 해당하는 자원이 없다"는 HTTP 응답 코드다.

### API와 멱등성

레벨 테스트에서 맞힌 **멱등성**은 API를 설계할 때 바로 쓰인다. 같은 요청을 여러 번 보내도 결과가 한 번 보낸 것과 같으면 멱등하다.

| HTTP 메서드 | 하는 일 | 멱등? |
|---|---|---|
| GET | 읽기 | 예 |
| PUT | 이 값으로 통째로 바꾸기 | 예 |
| DELETE | 지우기 | 예 |
| POST | 새로 만들기 | 아니오 (두 번 보내면 두 개 생길 수 있다) |

네트워크가 끊겨 응답을 못 받았을 때 그냥 다시 보내도 안전한지가 여기서 갈린다. (Day 2에서 이 멱등성을 경쟁 상태와 헷갈렸는데, 그 이야기는 [프로세스와 스레드 글](/blog/os-process-thread/)에 적었다.)

## 내가 헷갈렸던 것

- **스레드가 공유하는 메모리**: 레벨 테스트 6번. 정답은 힙이다. Day 2에서 확인 문제를 모두 맞혔다.
- **이진 탐색의 시간 복잡도**: 레벨 테스트 9번. 정답은 O(log n)이다. 위 표처럼 n이 1000배가 돼도 10번만 늘어난다는 걸 숫자로 보니 기억하기 쉬웠다.

## 정리 3줄

1. 레벨 테스트는 8/10이었고, 틀린 두 문제(스레드 메모리 공유, 이진 탐색)부터 공부를 시작했다.
2. 이진 탐색은 정렬된 목록을 매번 반으로 줄여서 O(log n)이고, 100만 개에서 20번이면 찾는다.
3. API는 프로그램끼리의 약속된 창구이고, 요청이 멱등한지(GET·PUT·DELETE는 예, POST는 아니오)가 다시 보내도 안전한지를 정한다.

## 출처

- MDN, Idempotent(멱등성) 용어 설명: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent)
- MDN, HTTP 404 Not Found: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/404)
- 강의 없이 튜터와 문답으로 공부했다. 탐색 횟수는 직접 돌린 결과다.
