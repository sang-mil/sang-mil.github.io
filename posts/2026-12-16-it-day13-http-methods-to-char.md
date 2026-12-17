---
title: IT 공부 Day 13: HTTP 메서드와 상태 코드 · SQL 날짜 함수(TO_CHAR)
category: IT 공부
date: 2026-12-17
summary: POST는 두 번 보내면 두 번 처리된다. 같은 요청을 다시 보내도 안전한지가 메서드를 가르는 기준이고, 상태 코드는 누가 고쳐야 하는지를 알려 준다. SQL은 TO_CHAR로 날짜를 글자로 바꿔 월별로 묶었다.
---
## 들어가며

12월 16일의 공부 정리다. 아침에는 IT 개념, 저녁에는 SQL 문제를 풀었다.

- **IT 범위**: Day 13 HTTP 메서드(GET·POST·PUT·PATCH·DELETE)와 상태 코드(2xx~5xx)
- **SQL 범위**: 날짜 함수와 형 변환, `TO_CHAR(날짜, '형식')`
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다.
- **결과**: SQL 두 문제는 부분 정답 1개, 오답 1개였다. IT 확인 문제(타임아웃 난 `POST /orders`를 다시 보내도 되는가)는 **아직 답하지 않았다**. 그래서 이 글의 IT 부분은 강의 정리다.
- 그림의 노랑은 요청(입력), 파랑은 처리, 초록 원통은 저장, 빨강은 실패다.

## IT 핵심: HTTP 메서드와 상태 코드

메서드는 서버의 자원에 **무엇을 하고 싶은지**를 말하는 동사이고, 상태 코드는 **결과가 어땠는지** 알려 주는 3자리 숫자다.

### 메서드는 "다시 보내도 안전한가"로 나뉜다

| 메서드 | 서버 상태를 바꾸나 | 멱등 | 용도 |
|---|---|---|---|
| GET | 아니오 | 예 | 조회 |
| POST | 예 | **아니오** | 생성, 처리 요청 |
| PUT | 예 | 예 | 통째로 교체 |
| PATCH | 예 | 보장 안 됨 | 일부 수정 |
| DELETE | 예 | 예 | 삭제 |

- 멱등은 **응답이 아니라 서버 상태**가 같다는 뜻이다. DELETE를 두 번 보내면 두 번째 응답은 404일 수 있지만, "그 자원이 없다"는 결과는 같다.
- 이게 중요한 이유는 네트워크에서 요청은 도착했는데 **응답만 사라지는** 일이 흔하기 때문이다. 클라이언트는 성공했는지 모르니 다시 보내야 하는데, 멱등한 메서드는 그래도 안전하고 POST는 아니다.
- GET은 서버 상태를 바꾸면 안 된다. 브라우저 미리 읽기, 검색 크롤러, 캐시가 GET을 마음대로 부르기 때문이다. `GET /delete?id=3` 같은 주소를 만들면 크롤러가 지나가기만 해도 데이터가 지워질 수 있다.

### 상태 코드는 "누가 고쳐야 하나"로 나뉜다

| 계열 | 뜻 | 자주 보는 것 |
|---|---|---|
| 2xx | 성공 | 200 OK, 201 Created, 204 No Content |
| 3xx | 다른 곳으로 | 301 영구 이동, 302 임시 이동, 304 캐시 그대로 써라 |
| 4xx | 클라이언트 쪽 문제 | 400 형식 오류, 401 인증 안 됨, 403 권한 없음, 404 없음, 409 충돌, 429 너무 많음 |
| 5xx | 서버 쪽 문제 | 500 내부 오류, 502 뒤 서버가 이상한 응답, 503 과부하·점검, 504 뒤 서버 시간 초과 |

4xx와 5xx를 나눈 이유는 **재시도의 의미가 달라서**다. 400이나 404는 같은 요청을 다시 보내도 똑같이 실패한다. 429, 503, 504는 잠시 뒤 다시 하면 될 수 있다.

### 실무: POST를 사실상 멱등하게 만들기

결제나 주문 API는 요청마다 고유한 `Idempotency-Key`를 헤더에 담게 한다. 서버는 같은 키가 다시 오면 새로 처리하지 않고 첫 결과를 그대로 돌려준다. 타임아웃 뒤 자동 재시도를 해도 이중 결제가 생기지 않는다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 318" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="앱이 POST /orders를 Idempotency-Key abc와 함께 보내고 서버가 주문 1건을 만들지만 응답이 사라진다. 앱이 같은 키로 다시 보내면 서버는 새로 만들지 않고 첫 결과를 돌려줘 주문은 1건으로 남는다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>앱이 POST /orders를 Idempotency-Key abc와 함께 보내고 서버가 주문 1건을 만들지만 응답이 사라진다. 앱이 같은 키로 다시 보내면 서버는 새로 만들지 않고 첫 결과를 돌려줘 주문은 1건으로 남는다</title><defs><marker id="fig-idem-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-idem-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><text x="68" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">주문 앱</text><text x="272" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">서버</text><rect x="16" y="36" width="110" height="40" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="71.0" y="49.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">POST /orders</text><text x="71.0" y="63.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">키: abc</text><path d="M126,56 L218,56" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-idem-a)"/><rect x="220" y="36" width="104" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="272.0" y="49.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">주문 1 생성</text><text x="272.0" y="63.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">키 abc 저장</text><path d="M218,100 L130,100" fill="none" stroke="#D64545" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#fig-idem-r)"/><text x="174" y="90" font-size="10" font-weight="400" fill="#D64545" text-anchor="middle" dominant-baseline="central">응답 사라짐</text><rect x="16" y="86" width="110" height="30" rx="8" fill="#D64545" stroke="#1F2937"/><text x="71.0" y="101.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">타임아웃</text><rect x="16" y="136" width="110" height="40" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="71.0" y="149.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">다시 POST</text><text x="71.0" y="163.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">같은 키: abc</text><path d="M126,156 L218,156" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-idem-a)"/><rect x="220" y="136" width="104" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="272.0" y="149.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">키 abc 있음</text><text x="272.0" y="163.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">새로 안 만듦</text><path d="M218,200 L128,200" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-idem-a)"/><text x="174" y="190" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">201 · 주문 1</text><rect x="16" y="186" width="110" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="71.0" y="201.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">성공 확인</text><path d="M110,238 A60.0,6 0 0 0 230,238 V268 A60.0,6 0 0 1 110,268 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="238" rx="60.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="256.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">주문 1건</text><text x="170" y="296" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">키가 없으면 같은 재시도로 2건이 생겼다</text></svg></div>

## SQL 핵심: TO_CHAR

`TO_CHAR(날짜, '형식')`은 날짜를 정한 모양의 **글자**로 바꾼다(Oracle).

| 형식 | 뜻 | `2026-03-02` → |
|---|---|---|
| `YYYY` | 연 4자리 | 2026 |
| `MM` | 월 2자리 | 03 |
| `DD` | 일 2자리 | 02 |
| `'YYYY.MM'` | 섞어 쓰기 | 2026.03 |
| `'YYYY-MM'` | 월별로 묶을 때 | 2026-03 |

반대 방향(글자 → 날짜)은 `TO_DATE('2026-03-02', 'YYYY-MM-DD')`, 지금 시각은 `SYSDATE`다.

**월별로 묶을 때는 GROUP BY에도 같은 식을 쓴다.** `GROUP BY join_date`는 날짜 그대로 묶으니 날짜마다 한 그룹이 된다. 월별로 묶으려면 `GROUP BY TO_CHAR(join_date, 'YYYY-MM')`처럼 SELECT와 같은 식으로 묶는다. Oracle은 GROUP BY에서 SELECT의 별명(`ym`)을 쓸 수 없다.

## 예제

모두 직접 실행해 출력을 확인했다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스)

### 1. 같은 요청을 두 번 보내 보기 (Python)

로컬에 작은 주문 서버를 띄우고 요청을 보냈다. 응답이 사라지는 상황 자체는 흉내 내지 않았고, "다시 보냈을 때" 서버 상태만 비교했다.

| 보낸 것 | 응답 코드 | 주문 수 |
|---|---|---|
| `GET /orders` | 200 | |
| `GET /nothing` | 404 | |
| `POST /orders` 두 번, 키 없음 | 201, 201 | **2건** |
| `POST /orders` 두 번, 같은 `Idempotency-Key` | 201, 201 | **1건** |
| `DELETE /orders/1` 두 번 | 204, 404 | 0건 |

키가 없는 POST는 재시도가 그대로 주문 1건을 더 만들었다. DELETE는 두 번째 응답이 404로 달라졌지만, 결과(주문이 없음)는 같았다.

### 2. 문제 2를 SQLite로 다시 풀어 보기

SQLite에는 `TO_CHAR`가 없어서 같은 일을 하는 `strftime('%Y-%m', join_date)`로 바꿔 실행했다(SQLite 3.53.1). 테이블은 문제와 같은 member 5행이다.

| member_id | name | join_date |
|---|---|---|
| 1 | 지아 | 2026-01-15 |
| 2 | 민준 | 2026-03-02 |
| 3 | 서연 | 2026-03-28 |
| 4 | 도윤 | 2026-01-30 |
| 5 | 하은 | 2026-03-30 |

```sql
-- 쉼표를 별명 앞에 두면
SELECT strftime('%Y-%m', join_date), AS ym, COUNT(*) AS cnt FROM member GROUP BY join_date;
-- 오류: near "AS": syntax error

-- 쉼표만 고치고 GROUP BY join_date 그대로 두면: 5그룹
-- (2026-01, 1) (2026-01, 1) (2026-03, 1) (2026-03, 1) (2026-03, 1)

-- 월 식으로 묶으면: 2그룹
SELECT strftime('%Y-%m', join_date) AS ym, COUNT(*) AS cnt
FROM member
GROUP BY strftime('%Y-%m', join_date)
ORDER BY ym;
-- (2026-01, 2) (2026-03, 3)
```

같은 2026-01이 두 줄로 나오는 게 `GROUP BY join_date`의 정체다. 묶는 기준이 15일, 30일처럼 서로 다른 날짜라서 하나로 합쳐지지 않는다.

## 내가 헷갈렸던 것

### SQL 문제 1: 부분 정답

이름과 가입일을 `2026.01` 모양으로, member_id 순으로 보이는 문제였다.

```sql
SELECT name, TO_CHAR(join_date,'YYYY.MM') AS join_ym
FROM member
```

`TO_CHAR`와 형식은 맞았다. 문제에 있던 "member_id 순" 조건(`ORDER BY member_id`)과 문장 끝 `;`을 빠뜨렸다.

### SQL 문제 2: 오답

가입한 달별 가입자 수를 달이 빠른 순으로 보이는 문제였다.

```sql
SELECT TO_CHAR(join_date,'YYYY-MM'), AS ym 
          COUNT(TO_CHAR(join_date,'MM')) AS cnt
FROM member
GROUP BY join_date
```

| 고칠 곳 | 내가 쓴 것 | 바른 것 |
|---|---|---|
| 쉼표 위치 | `TO_CHAR(...), AS ym` | `TO_CHAR(...) AS ym,` (별명 뒤에 쉼표) |
| 묶는 기준 | `GROUP BY join_date` | `GROUP BY TO_CHAR(join_date, 'YYYY-MM')` |
| 개수 세기 | `COUNT(TO_CHAR(join_date,'MM'))` | `COUNT(*)` (결과는 같지만 불필요) |
| 정렬 | 없음 | `ORDER BY ym` |

`TO_CHAR` 형식과 별명은 맞았다. 가장 큰 실수는 **묶는 기준**이었다. 월로 바꾼 건 SELECT에서만이고, GROUP BY는 여전히 날짜 그대로였다.

### 두 문제에 공통으로 빠진 것

정렬 조건과 문장 끝 `;`이 두 문제 모두에서 빠졌다. 12월 15일 문제에서도 `ORDER BY DESC`처럼 정렬 쪽에서 감점이 있었다. 문제의 "~순"이라는 말을 보면 바로 `ORDER BY`를 적는 습관이 필요하다.

### IT 확인 문제: 아직 안 풀었다

타임아웃 난 `POST /orders`를 앱이 자동으로 다시 보내려 할 때 알맞은 설명을 고르는 문제다. 풀면 이 글에 답과 채점을 덧붙인다.

## 정리 3줄

1. GET·PUT·DELETE는 다시 보내도 서버 상태가 같고(멱등), POST는 아니다. 그래서 주문·결제 POST는 `Idempotency-Key`로 중복을 막는다.
2. 4xx는 클라이언트가 고칠 문제라 재시도해도 소용없고, 429·503·504는 잠시 뒤 재시도할 만하다.
3. `TO_CHAR(날짜, 'YYYY-MM')`로 월별로 묶을 때는 GROUP BY에도 같은 식을 쓰고, "~순"이 보이면 ORDER BY를 잊지 않는다.

## 출처

- MDN, HTTP request methods: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods)
- MDN, HTTP response status codes: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- RFC 9110 HTTP Semantics, 9.2.2 Idempotent Methods: [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc9110#section-9.2.2)
- Oracle Database SQL Language Reference, TO_CHAR (datetime): [docs.oracle.com](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/TO_CHAR-datetime.html)
- SQLite, Date And Time Functions: [sqlite.org](https://www.sqlite.org/lang_datefunc.html)
- 강의 없이 튜터와 문답으로 공부했다. 예제 결과는 직접 실행한 것이다.
