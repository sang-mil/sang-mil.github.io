---
title: IT 공부 Day 12: TCP 연결 재사용 · SQL 숫자 함수(ROUND, TRUNC)
category: IT 공부
date: 2026-12-15
summary: 호출마다 새 TCP 연결을 열면 왕복 한 번(핸드셰이크)이 매번 더 든다. 요청 500개를 직접 보내 보니 새 연결은 연결도 500개였다. 재사용하다가 Nagle 때문에 요청당 44ms가 걸리는 일도 만났다. SQL은 ROUND와 TRUNC, 그리고 HAVING을 다시 틀렸다.
---
## 들어가며

12월 15일의 공부 정리다. 아침에는 IT 개념, 저녁에는 SQL 문제를 풀었다.

- **IT 범위**: Day 12 TCP 연결(3-way 핸드셰이크), 연결 재사용, 혼잡 제어
- **SQL 범위**: 숫자 함수 `ROUND`, `TRUNC`
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. IT 강의 원문은 남아 있지 않아 개념은 다시 정리했다.
- **결과**: IT 확인 문제(왕복 200ms 환경에서 회선을 늘려도 소용없을 때 할 일)는 ② 연결 재사용을 골라 맞혔다. SQL 두 문제는 부분 정답 1개, 오답 1개였다.
- 그림의 파랑은 실제 일을 하는 구간, 빨강은 매번 추가로 드는 구간이다.

## IT 핵심: TCP 연결과 재사용

### 3-way 핸드셰이크

TCP는 데이터를 보내기 전에 연결을 맺는다. 클라이언트가 SYN을 보내고, 서버가 SYN-ACK로 답하고, 클라이언트가 ACK를 보낸다. 클라이언트는 ACK와 함께 바로 요청을 보낼 수 있으니, **연결을 맺는 데 왕복 1번**이 든다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 236" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="왕복 200ms 환경에서 새 연결은 핸드셰이크 200ms 뒤에 요청을 보내 400ms에 응답을 받고, 재사용 연결은 바로 요청을 보내 200ms에 응답을 받는다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>왕복 200ms 환경에서 새 연결은 핸드셰이크 200ms 뒤에 요청을 보내 400ms에 응답을 받고, 재사용 연결은 바로 요청을 보내 200ms에 응답을 받는다</title><defs><marker id="fig-tcp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-tcp-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker><marker id="fig-tcp-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA5B1"/></marker></defs><line x1="92.0" y1="40" x2="92.0" y2="170" stroke="currentColor" stroke-opacity="0.15"/><text x="92.0" y="30" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">0ms</text><line x1="147.0" y1="40" x2="147.0" y2="170" stroke="currentColor" stroke-opacity="0.15"/><text x="147.0" y="30" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">100ms</text><line x1="202.0" y1="40" x2="202.0" y2="170" stroke="currentColor" stroke-opacity="0.15"/><text x="202.0" y="30" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">200ms</text><line x1="257.0" y1="40" x2="257.0" y2="170" stroke="currentColor" stroke-opacity="0.15"/><text x="257.0" y="30" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">300ms</text><line x1="312.0" y1="40" x2="312.0" y2="170" stroke="currentColor" stroke-opacity="0.15"/><text x="312.0" y="30" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">400ms</text><text x="10" y="72" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">새 연결</text><rect x="92" y="58" width="110.00000000000001" height="28" rx="8" fill="#D64545" stroke="#1F2937"/><text x="147.0" y="72.0" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">핸드셰이크</text><rect x="202.0" y="58" width="110.00000000000001" height="28" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="257.0" y="72.0" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">요청·응답</text><text x="10" y="132" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">재사용</text><rect x="92" y="118" width="110.00000000000001" height="28" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="147.0" y="132.0" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">요청·응답</text><text x="170" y="196" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">호출마다 새 연결이면 매번 200ms가 더 든다</text><text x="170" y="216" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">(계산값: 왕복 200ms 가정)</text></svg></div>

- 왕복이 200ms면 새 연결은 200ms 뒤에 요청을 보내고 400ms에 응답을 받는다. 재사용하는 연결은 바로 보내서 200ms에 받는다.
- 응답이 10KB처럼 작으면 회선 대역폭(초당 얼마나 많이)은 거의 상관이 없다. 시간을 정하는 건 **왕복 횟수**다. 그래서 회선을 늘려도 효과가 없었다.
- (보충) 새 연결은 혼잡 제어 때문에 처음에는 한 번에 보내는 양(혼잡 창)을 작게 시작해 점점 늘린다(slow start). 연결을 재사용하면 이미 늘어난 창을 이어 쓴다.

그래서 실무에서는 **커넥션 풀**이나 HTTP keep-alive로 연결을 재사용한다.

## SQL 핵심: ROUND와 TRUNC

| 기능 | 문법 | 예 → 결과 |
|---|---|---|
| 반올림 | `ROUND(값, 자릿수)` | `ROUND(88.456, 1)` → 88.5 |
| 자릿수 생략 | `ROUND(값)` = 정수로 | `ROUND(88.456)` → 88 |
| 버림 | `TRUNC(값, 자릿수)` (Oracle) | `TRUNC(1366.67)` → 1366 |
| 음수 자릿수 | 소수점 왼쪽 자리 | `ROUND(1234, -2)` → 1200 |

## 예제

모두 직접 실행해 출력을 확인했다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스, 같은 기계 안에서 주고받아 왕복이 수십 μs 수준)

### 1. 요청 500개를 새 연결로, 재사용으로 (Python)

로컬에 10KB를 돌려주는 HTTP 서버를 띄우고, 서버가 받아들인 연결 수를 셌다.

| 방식 | 받아들인 연결 | 걸린 시간 | 요청당 |
|---|---|---|---|
| 매번 새 연결 | 500개 | 0.23~0.25초 | 462~494μs |
| 연결 1개 재사용 | 1개 | 0.10초 | 193~197μs |

같은 기계 안이라 왕복이 아주 짧은데도 재사용이 약 2.4배 빨랐다. 왕복이 200ms인 실제 환경이면 차이는 요청마다 200ms가 된다(위 그림, 계산값).

### 2. 재사용했더니 오히려 느렸던 일

처음에는 재사용 쪽이 요청당 **약 44ms**로, 새 연결(약 0.5ms)보다 90배 가까이 느렸다. 두 번 재도 같았다(21.97초 / 500개). 서버가 응답 머리와 본문을 따로 보내는데, TCP의 **Nagle 알고리즘**은 작은 조각을 앞 조각의 ACK가 올 때까지 붙잡아 두고, 받는 쪽은 ACK를 잠깐 미뤄서(지연 ACK) 둘이 서로 기다린 것이다. 서버 소켓에 `TCP_NODELAY`를 켜자(파이썬에서는 `disable_nagle_algorithm = True`) 위 1번 표처럼 193μs로 돌아왔다. 새 연결 쪽은 이 대기에 걸리지 않았는데, 리눅스가 연결 초반에는 ACK를 미루지 않는 것(quick ACK)과 관련 있어 보인다. 이 부분은 확인하지 않았다. 작은 조각을 아끼려는 TCP의 장치가 오히려 지연을 만들 수 있다는 걸 직접 봤다.

### 3. SQL 문제를 SQLite로 다시 풀어 보기 (SQLite 3.53.1)

```sql
SELECT name, ROUND(avg_score) AS r_score FROM student_score ORDER BY r_score DESC;
-- (서연, 91.0) (지아, 88.0) (민준, 77.0)      ← 자릿수를 빼면 정수가 된다

SELECT name, ROUND(avg_score, 1) AS r_score FROM student_score ORDER BY r_score DESC;
-- (서연, 91.2) (지아, 88.5) (민준, 76.8)

SELECT customer_id, AVG(amount), ROUND(AVG(amount)), TRUNC(AVG(amount)) AS avg_amt
FROM orders GROUP BY customer_id HAVING COUNT(*) >= 2;
-- (1, 1900.0, 1900.0, 1900.0) (3, 1366.67, 1367.0, 1366.0)   ← ROUND는 1367, TRUNC는 1366

SELECT customer_id FROM orders WHERE COUNT(customer_id) >= 2;
-- 오류: misuse of aggregate function COUNT()
```

## 내가 헷갈렸던 것

### IT: 400ms는 언제인가

확인 문제는 맞혔다. 내 설명은 "호출마다 새 연결이면 3-way 핸드셰이크가 반드시 발생하므로 커넥션 풀로 재사용해야 한다"였고, 이어서 "400ms 후에 첫 신호를 보낼 수 있다"고 했다.

보충: 핸드셰이크는 왕복 **1번**(200ms)이고, 그 뒤 바로 요청을 보낸다. 400ms는 요청을 보내는 시점이 아니라 **응답을 받는** 시점이다. 재사용하면 200ms다.

### SQL 문제 1: 부분 정답

이름과 평균 점수를 소수 첫째 자리까지 반올림해 높은 순으로 보이는 문제였다.

```sql
SELECT name,
          ROUND(avg_score) AS r_score
FROM score
ORDER BY DESC;
```

| 고칠 곳 | 내가 쓴 것 | 바른 것 |
|---|---|---|
| 자릿수 | `ROUND(avg_score)` (정수가 됨) | `ROUND(avg_score, 1)` |
| 테이블 이름 | `score` (예시 테이블) | `student_score` |
| 정렬 기준 | `ORDER BY DESC` | `ORDER BY r_score DESC` |

### SQL 문제 2: 오답

주문이 2건 이상인 고객만, 고객별 평균 주문 금액을 소수점 버림으로 보이는 문제였다.

```sql
SELECT customer_id,
          ROUND(SELECT amount FROM orders GROUP BY customer_id;) AS avg_amt
FROM orders
WHERE COUNT(customer_id) >= 2;
```

| 고칠 곳 | 내가 쓴 것 | 바른 것 |
|---|---|---|
| 평균 | 서브쿼리 `SELECT amount ...` | `AVG(amount)` |
| 버림 | `ROUND` | `TRUNC` (1366.67 → 1366) |
| 그룹 조건 | `WHERE COUNT(...) >= 2` | `HAVING COUNT(*) >= 2` |
| 묶기 | 안쪽에 `GROUP BY` | 바깥 `FROM` 뒤에 `GROUP BY customer_id` |
| 문장 끝 | 안쪽에 `;` | 맨 끝에 한 번만 |

가장 큰 실수는 **집계 조건을 WHERE에 쓴 것**이다. WHERE는 묶기 전에 행을 거르므로 그 시점에는 COUNT가 없다. 위 예제 3번처럼 SQLite도 바로 오류를 냈다. 그리고 다음 날(12/16) 문제에서도 `ORDER BY`가 빠졌다. 정렬 조건을 빠뜨리는 습관이 이틀 이어졌다.

## 정리 3줄

1. 새 TCP 연결은 핸드셰이크로 왕복 1번이 더 든다. 작은 응답이 잦으면 회선보다 왕복 횟수가 시간을 정하니, 연결을 재사용한다.
2. 연결을 재사용할 때 작은 조각을 여러 번 쓰면 Nagle과 지연 ACK가 맞물려 40ms대 지연이 생길 수 있고, `TCP_NODELAY`로 끈다.
3. `ROUND(값, 1)`은 반올림, `TRUNC`는 버림이고, 집계 조건은 WHERE가 아니라 HAVING에 쓴다.

## 출처

- RFC 9293 Transmission Control Protocol, 3.5 Establishing a Connection: [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc9293#section-3.5)
- RFC 5681 TCP Congestion Control: [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc5681)
- RFC 896 Congestion Control in IP/TCP Internetworks (Nagle): [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc896)
- Python, `socketserver.StreamRequestHandler.disable_nagle_algorithm`: [docs.python.org](https://docs.python.org/3/library/socketserver.html)
- Oracle Database SQL Language Reference, ROUND (number), TRUNC (number): [docs.oracle.com](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/ROUND-number.html)
- 강의 없이 튜터와 문답으로 공부했다. 측정값과 SQL 결과는 직접 실행한 것이다.
