---
title: SQL 기초: SELECT부터 GROUP BY까지
category: IT 공부
date: 2026-12-06
summary: SQL을 거의 모르는 상태에서 SELECT, WHERE, AND/OR, ORDER BY, 집계 함수, GROUP BY, UPDATE를 하루에 배웠다. 가장 헷갈린 건 GROUP BY와 ORDER BY의 차이였다.
---
## 들어가며

IT 개념 공부(매일 개념 하나)와 별도로 SQL을 따로 공부하기로 했다(12월 5일 결정). 시작할 때 내 상태는 "SQL은 거의 모름"이라서 개념부터 시작했다.

- **범위**: SELECT, UPDATE, WHERE, AND/OR, ORDER BY(ASC/DESC), 집계 함수, GROUP BY
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 한 번에 많이 하면 부담스러워서 작게 나눠 진행했다.
- **다음 순서**: NULL → 함수 → HAVING → 조인 → SQL 활용·관리 구문
- 그림의 파랑은 실행되는 단계, 회색은 이 쿼리에서 쓰지 않은 단계다.

## 핵심

예제에 쓴 표는 이렇다. 카페 주문 6건이다.

| id | customer | item | price |
|---|---|---|---|
| 1 | 민수 | 커피 | 4500 |
| 2 | 지영 | 케이크 | 6000 |
| 3 | 민수 | 케이크 | 6000 |
| 4 | 하늘 | 커피 | 4500 |
| 5 | 지영 | 커피 | 4500 |
| 6 | 민수 | 쿠키 | 2500 |

### 구문 한 줄씩

| 구문 | 하는 일 | 한 줄 예 |
|---|---|---|
| `SELECT` | 어떤 열을 볼지 | `SELECT item, price FROM orders` |
| `WHERE` | 어떤 **행**을 남길지 | `WHERE customer = '민수'` |
| `AND` / `OR` | 조건 둘 다 / 둘 중 하나 | `WHERE a AND b` |
| `ORDER BY` | 결과 **줄 세우기** | `ORDER BY price DESC` |
| `ASC` / `DESC` | 작은 것부터(기본값) / 큰 것부터 | |
| `COUNT` `SUM` `AVG` `MAX` `MIN` | 여러 행을 값 하나로 | `SELECT SUM(price)` |
| `GROUP BY` | 같은 값끼리 **묶기** | `GROUP BY customer` |
| `UPDATE` | 있는 행의 값 바꾸기 | `UPDATE orders SET price = 5000 WHERE …` |

`UPDATE`에서 `WHERE`를 빼면 **모든 행**이 바뀐다. 실무에서 가장 무서운 실수라서 따로 적어 둔다.

### GROUP BY와 ORDER BY는 하는 일이 다르다

- `GROUP BY`는 **묶는다**. 묶음 하나가 결과의 한 행이 되므로 행 수가 줄어든다.
- `ORDER BY`는 **줄 세운다**. 행 수는 그대로다.
- 둘을 같이 쓰면, 먼저 묶고 나서 묶은 결과를 줄 세운다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 306" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="쿼리는 FROM으로 6행을 가져오고, WHERE는 이 쿼리에 없으며, GROUP BY가 손님별 3묶음을 만들고, SELECT가 묶음마다 합계를 내고, ORDER BY가 합계가 큰 순서로 줄 세운다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>쿼리는 FROM으로 6행을 가져오고, WHERE는 이 쿼리에 없으며, GROUP BY가 손님별 3묶음을 만들고, SELECT가 묶음마다 합계를 내고, ORDER BY가 합계가 큰 순서로 줄 세운다</title><defs><marker id="fig-sql-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-sql-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="16" y="14" width="160" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="96.0" y="31.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">FROM orders</text><text x="188" y="31" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">6행을 가져온다</text><rect x="16" y="66" width="160" height="34" rx="8" fill="#9AA5B1" stroke="#1F2937"/><text x="96.0" y="83.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">WHERE</text><text x="188" y="83" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">(이 쿼리엔 없음)</text><path d="M96,48 L96,64" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-sql-a)"/><rect x="16" y="118" width="160" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="96.0" y="135.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">GROUP BY customer</text><text x="188" y="135" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">민수·지영·하늘 3묶음</text><path d="M96,100 L96,116" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-sql-a)"/><rect x="16" y="170" width="160" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="96.0" y="187.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SELECT SUM(price)</text><text x="188" y="187" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">묶음마다 1행: 3행</text><path d="M96,152 L96,168" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-sql-a)"/><rect x="16" y="222" width="160" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="96.0" y="239.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">ORDER BY total DESC</text><text x="188" y="239" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">13000·10500·4500</text><path d="M96,204 L96,220" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-sql-a)"/><text x="170" y="284" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">쓰는 순서와 실행 순서가 다르다</text></svg></div>

(보충) 실행 순서는 대략 FROM → WHERE → GROUP BY → SELECT → ORDER BY다. 그래서 `ORDER BY`에서는 `SELECT`에서 붙인 별명(`total`)을 쓸 수 있다. 다음에 배울 `HAVING`은 GROUP BY 바로 뒤, 묶음을 걸러 내는 자리다.

## 예제

SQLite 3.53에서 직접 실행해 출력을 확인했다.

### 1. WHERE와 AND / OR

```sql
SELECT id, item, price FROM orders WHERE customer = '민수' AND price >= 3000;
-- (1, 커피, 4500), (3, 케이크, 6000)    쿠키 2500은 빠짐

SELECT id, customer, item FROM orders WHERE item = '쿠키' OR customer = '하늘';
-- (4, 하늘, 커피), (6, 민수, 쿠키)
```

### 2. ORDER BY 방향

```sql
SELECT id, price FROM orders ORDER BY price DESC, id ASC;
-- (2, 6000), (3, 6000), (1, 4500), (4, 4500), (5, 4500), (6, 2500)
```

가격이 큰 것부터, 가격이 같으면 id가 작은 것부터다.

### 3. 집계: 묶지 않으면 표 전체가 한 묶음

```sql
SELECT COUNT(*), SUM(price), AVG(price), MAX(price) FROM orders;
-- (6, 28000, 4666.666666666667, 6000)
```

### 4. GROUP BY만 / ORDER BY만 / 둘 다

```sql
SELECT customer, COUNT(*), SUM(price) FROM orders GROUP BY customer;
-- (민수, 3, 13000), (지영, 2, 10500), (하늘, 1, 4500)       ← 3행

SELECT customer, price FROM orders ORDER BY customer;
-- (민수, 4500), (민수, 6000), (민수, 2500), (지영, 6000), (지영, 4500), (하늘, 4500)   ← 6행 그대로

SELECT customer, SUM(price) AS total FROM orders GROUP BY customer ORDER BY total DESC;
-- (민수, 13000), (지영, 10500), (하늘, 4500)
```

`ORDER BY customer`만 쓰면 같은 손님끼리 붙어 보여서 묶인 것처럼 보이지만, 행은 여전히 6개다. 묶이지 않았으니 합계도 없다. 같은 손님 안의 순서는 정해 주지 않았으므로 DB마다 다를 수 있다.

### 5. UPDATE

```sql
UPDATE orders SET price = 5000 WHERE item = '커피';
SELECT id, item, price FROM orders WHERE item = '커피';
-- (1, 커피, 5000), (4, 커피, 5000), (5, 커피, 5000)
```

## 내가 헷갈렸던 것

- **GROUP BY와 ORDER BY**: 이 둘을 구분하는 게 첫날 복습 거리로 남았다. 위 예제 4번처럼 행 수가 줄면 GROUP BY, 그대로면 ORDER BY다.
- **철자**: `GROUP`을 틀리게 썼다. 키워드 철자가 틀리면 SQL은 바로 문법 오류를 낸다.
- **ASC / DESC 방향**: 이것도 복습 거리였다. DESC가 내림차순(큰 것부터), ASC가 오름차순이고 기본값이다. 마지막에 방향 문제 3개는 모두 맞혔다.

## 정리 3줄

1. WHERE는 행을 거르고, ORDER BY는 줄을 세우고, GROUP BY는 같은 값끼리 묶어서 묶음마다 한 행을 만든다.
2. 집계 함수(COUNT, SUM, AVG, MAX, MIN)는 묶음 하나를 값 하나로 줄인다. GROUP BY가 없으면 표 전체가 한 묶음이다.
3. DESC는 큰 것부터, ASC(기본값)는 작은 것부터이고, UPDATE에는 WHERE를 꼭 붙인다.

## 출처

- SQLite 공식 문서, SELECT: [sqlite.org](https://www.sqlite.org/lang_select.html)
- SQLite 공식 문서, UPDATE: [sqlite.org](https://www.sqlite.org/lang_update.html)
- 강의 없이 튜터와 문답으로 공부했다. 예제 표는 연습용으로 만든 것이다.
