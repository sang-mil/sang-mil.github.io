---
title: 동시성: 포인트 1000에 +500과 −300이 동시에 오면
category: IT 공부
date: 2026-12-08
summary: 읽기→계산→저장을 락 없이 하면 최종 포인트는 1200, 1500, 700 중 하나가 된다. 가능한 순서 6가지를 SQLite로 전부 돌려 보고, UPDATE 한 문장으로 고쳤다.
---
## 들어가며

IT 개념 Day 5(12월 8일) 정리다. [프로세스와 스레드 글](/blog/os-process-thread/)에서는 한 프로그램 안의 스레드들이 `count += 1`을 동시에 하다 값을 잃는 걸 봤다. 이번에는 같은 일이 **DB의 값**에서 일어나는 경우다. 서버가 여러 대여도 DB는 하나라서, 실제 서비스에서는 이쪽이 더 흔하다.

- **범위**: 동시성, 경쟁 상태, 잃어버린 갱신, 원자적 UPDATE, 조건부 UPDATE
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 12월 5일 [SQL 기초](/blog/sql-basics-select-group-by/)에서 배운 UPDATE와 WHERE를 바로 썼다.
- **확인 문제**: 가능한 최종값을 묻는 문제와 조건부 차감 UPDATE를 쓰는 문제, 둘 다 맞혔다.
- 그림의 파랑은 요청, 초록 원통은 DB에 저장된 값, 빨강은 문제가 생긴 곳이다.

## 핵심

### 문제

포인트가 1000인 사용자에게 두 요청이 동시에 온다. 요청 A는 500을 더하고, 요청 B는 300을 뺀다. 두 요청 모두 락 없이 이렇게 처리한다.

1. 읽기: `SELECT point …` → 1000
2. 계산: 프로그램 안에서 1000 + 500 (또는 1000 − 300)
3. 저장: `UPDATE users SET point = 1500 …` (계산한 값을 그대로 쓴다)

정답은 1000 + 500 − 300 = 1200이다. 그런데 최종값은 세 가지가 나올 수 있다.

### 최종값은 1200, 1500, 700

- **1200**: 한 요청이 저장까지 끝낸 뒤에 다른 요청이 읽은 경우. 순서대로 처리된 것과 같다.
- **1500 또는 700**: 둘 다 1000을 읽은 경우. 두 요청 모두 1000을 기준으로 계산하므로, **마지막에 저장한 쪽**만 남는다. A가 마지막이면 1500, B가 마지막이면 700이다. 먼저 저장한 쪽의 변경은 덮여서 사라진다. 이걸 **잃어버린 갱신**(lost update)이라고 부른다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 332" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="포인트 1000에서 A는 500을 더하고 B는 300을 빼려고 한다. 둘 다 1000을 읽은 뒤 B가 700을 저장하고 A가 1500을 저장해서, B의 차감이 사라지고 1500이 남는다. 정답은 1200이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>포인트 1000에서 A는 500을 더하고 B는 300을 빼려고 한다. 둘 다 1000을 읽은 뒤 B가 700을 저장하고 A가 1500을 저장해서, B의 차감이 사라지고 1500이 남는다. 정답은 1200이다</title><defs><marker id="fig-pts-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-pts-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><text x="68" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">요청 A (+500)</text><text x="170" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">DB point</text><text x="272" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">요청 B (−300)</text><rect x="16" y="40" width="104" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="68.0" y="55.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">읽기 → 1000</text><path d="M140,44 A30.0,6 0 0 0 200,44 V66 A30.0,6 0 0 1 140,66 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="44" rx="30.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="58.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1000</text><path d="M140,55 L122,55" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-pts-a)"/><rect x="220" y="92" width="104" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="272.0" y="107.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">읽기 → 1000</text><path d="M140,96 A30.0,6 0 0 0 200,96 V118 A30.0,6 0 0 1 140,118 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="96" rx="30.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="110.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1000</text><path d="M200,107 L218,107" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-pts-a)"/><rect x="220" y="144" width="104" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="272.0" y="159.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">700 저장</text><path d="M140,148 A30.0,6 0 0 0 200,148 V170 A30.0,6 0 0 1 140,170 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="148" rx="30.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="162.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">700</text><path d="M220,159 L202,159" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-pts-a)"/><rect x="16" y="196" width="104" height="30" rx="8" fill="#D64545" stroke="#1F2937"/><text x="68.0" y="211.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1500 저장</text><path d="M140,200 A30.0,6 0 0 0 200,200 V222 A30.0,6 0 0 1 140,222 Z" fill="#D64545" stroke="#1F2937"/><ellipse cx="170.0" cy="200" rx="30.0" ry="6" fill="#D64545" stroke="#1F2937"/><text x="170.0" y="214.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1500</text><path d="M120,211 L138,211" fill="none" stroke="#D64545" stroke-width="1.5" marker-end="url(#fig-pts-r)"/><text x="170" y="250" font-size="11" font-weight="700" fill="#D64545" text-anchor="middle" dominant-baseline="central">B의 −300이 사라졌다 (정답 1200)</text><rect x="30" y="270" width="280" height="46" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="286.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">UPDATE … point = point + 500</text><text x="170.0" y="300.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">읽기·계산·저장을 DB가 한 번에 → 1200</text></svg></div>

### 고치는 방법 1: 계산을 DB에 맡긴다

```sql
UPDATE users SET point = point + 500 WHERE id = 1;
UPDATE users SET point = point - 300 WHERE id = 1;
```

`point = point + 500`은 "지금 DB에 있는 값에서" 더하라는 뜻이다. 프로그램이 미리 읽어 둔 낡은 값이 끼어들 틈이 없다. DB는 한 행을 고치는 UPDATE 하나를 한 번에 끝까지 처리하고, 같은 행을 고치려는 다른 UPDATE는 기다리게 한다. 그래서 순서가 어떻든 1200이 된다.

### 고치는 방법 2: 조건도 같은 문장에 넣는다

"300 이상일 때만 300을 뺀다"를 읽기 → 확인 → 저장으로 나눠 하면, 확인과 저장 사이에 다른 요청이 포인트를 써 버릴 수 있다. 조건을 WHERE에 넣으면 확인과 차감이 한 문장 안에서 같이 일어난다.

```sql
UPDATE users SET point = point - 300 WHERE id = 1 AND point >= 300;
```

조건이 맞지 않으면 바뀐 행이 0개다. 프로그램은 바뀐 행 수를 보고 "포인트 부족"을 알려 주면 된다.

(보충) 읽은 값으로 복잡한 계산을 해야 해서 한 문장으로 못 쓸 때는, 읽을 때부터 행을 잠그는 방법(`SELECT … FOR UPDATE`, MySQL·PostgreSQL 등)이나 버전 번호를 같이 비교해서 그 사이에 바뀌었으면 다시 시도하는 방법(낙관적 락)을 쓴다. 이건 아직 공부하지 않았다.

## 예제

Python 3.13과 SQLite 3.53.1로 직접 실행해 출력을 확인했다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스)

### 1. 가능한 순서를 전부 돌려 보기

요청마다 연결(connection)을 따로 열고, 두 요청의 "읽기"와 "저장" 4단계를 가능한 모든 순서(6가지)로 실행했다.

| 순서 | 최종 |
|---|---|
| A읽기 → A저장 → B읽기 → B저장 | 1200 |
| B읽기 → B저장 → A읽기 → A저장 | 1200 |
| A읽기 → B읽기 → A저장 → B저장 | 700 |
| B읽기 → A읽기 → A저장 → B저장 | 700 |
| A읽기 → B읽기 → B저장 → A저장 | 1500 |
| B읽기 → A읽기 → B저장 → A저장 | 1500 |

6가지 중 정답 1200은 2가지뿐이다. 둘 다 1000을 읽기만 하면, 누가 먼저 읽었는지와 상관없이 마지막에 저장한 쪽이 결과를 정한다.

### 2. 스레드 두 개로 실제로 동시에

두 요청을 스레드로 동시에 보내고, 읽기와 저장 사이에 0.05초를 기다리게 했다(실제 서비스에서 계산이나 다른 조회에 걸리는 시간 대신). 5번씩 반복했다.

| 방식 | 5회 결과 |
|---|---|
| 읽기 → 계산 → 저장 | 1500, 700, 1500, 700, 700 |
| `point = point + n` | 1200, 1200, 1200, 1200, 1200 |

틈이 있으면 5번 모두 틀렸다. 한 문장 UPDATE는 5번 모두 1200이었다.

### 3. 조건부 차감

```text
시작 1000 → 바뀐 행 1, 최종 700
시작 200 → 바뀐 행 0, 최종 200
```

## 내가 헷갈렸던 것

이번에는 두 문제 다 맞혔다. 첫 문제의 내 답은 이랬다.

> 1200: 둘 중 하나의 결과를 읽고 실행했을 경우 / 1500, 700: 동시에 같은 값을 읽었을 경우 쓰기 요청이 1000 기준으로 진행됨

보충으로 받은 건 하나다. 1500과 700 중 무엇이 남는지는 **마지막에 저장한 요청**이 정한다. 위 예제 1번 표가 그걸 보여 준다. 12월 5일에는 서버 2대 문제에서 경쟁 상태를 멱등성이라고 불렀는데, 이번에는 같은 상황을 이름과 원인까지 맞게 설명했다.

## 정리 3줄

1. 락 없이 읽기 → 계산 → 저장을 하면, 둘 다 같은 값을 읽었을 때 마지막에 저장한 쪽만 남는다(잃어버린 갱신). 포인트 1000에 +500, −300이면 1200, 1500, 700이 다 나온다.
2. `UPDATE … SET point = point + n`처럼 계산을 DB 안의 한 문장으로 하면 매번 1200이다.
3. "300 이상일 때만 차감"처럼 조건이 있으면 WHERE에 같이 넣고, 바뀐 행 수로 성공 여부를 확인한다.

## 출처

- SQLite 공식 문서, UPDATE: [sqlite.org](https://www.sqlite.org/lang_update.html)
- PostgreSQL 공식 문서, 13.2 Transaction Isolation: [postgresql.org](https://www.postgresql.org/docs/current/transaction-iso.html)
- 강의 없이 튜터와 문답으로 공부했다. 예제 결과는 직접 실행한 것이다.
