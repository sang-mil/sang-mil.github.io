---
title: IT 공부 Day 11: B-트리 인덱스와 LIKE '%…'
category: IT 공부
date: 2026-12-14
summary: 인덱스가 있어도 LIKE '%test.com'은 처음부터 끝까지 다 읽는다. 100만 행에서 'kim%'은 5μs, '%zzq@test.com'은 13행만 나오는데도 48ms가 걸렸다. B-트리가 앞부분으로 길을 고르기 때문이다.
---
## 들어가며

12월 14일의 공부 정리다. 레벨 테스트에서 맞힌 **DB 인덱스**가 실제로 어떻게 생겼는지, 그리고 언제 소용이 없는지를 봤다.

- **범위**: 트리, B-트리, DB 인덱스, LIKE 패턴과 인덱스
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 강의 원문은 남아 있지 않아 개념은 다시 정리했다.
- **확인 문제**: B-트리 인덱스로 가장 좁히기 어려운 LIKE 조건을 고르는 문제에서 ③ `'%test.com'`을 골라 맞혔다.
- 이날 SQL 풀이는 기록이 남아 있지 않아 이 글에는 넣지 않았다.
- 그림의 파랑은 내려가는 길, 초록 원통은 노드, 빨강은 전체를 읽는 경우다.

## 핵심

### B-트리는 값의 범위로 나뉜다

B-트리 노드 하나에는 키가 여러 개 정렬되어 있고, 키 사이사이가 아래 노드로 가는 갈래다. 예를 들어 뿌리에 `g | p`가 있으면 g보다 작은 값, g~p, p 이상으로 세 갈래가 나뉜다. 노드 하나가 갈래를 많이 가져서 트리가 낮고 넓다. 그래서 디스크를 몇 번만 읽어도 원하는 잎에 닿는다. 잎에서는 값이 정렬된 채 이어져 있다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="B-트리는 키 값의 범위로 나뉘어 있어서 kim으로 시작하는 값은 뿌리에서 한 갈래로 내려가 이어진 구간만 읽는다. test.com으로 끝나는 값은 시작 위치를 정할 수 없어 모든 잎을 읽는다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>B-트리는 키 값의 범위로 나뉘어 있어서 kim으로 시작하는 값은 뿌리에서 한 갈래로 내려가 이어진 구간만 읽는다. test.com으로 끝나는 값은 시작 위치를 정할 수 없어 모든 잎을 읽는다</title><defs><marker id="fig-bt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-bt-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker><marker id="fig-bt-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA5B1"/></marker></defs><rect x="110" y="14" width="120" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="31.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">뿌리: g | p</text><path d="M16,88 A46.0,6 0 0 0 108,88 V122 A46.0,6 0 0 1 16,122 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="62.0" cy="88" rx="46.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="62.0" y="108.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">a ~ f</text><path d="M124,88 A46.0,6 0 0 0 216,88 V122 A46.0,6 0 0 1 124,122 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="88" rx="46.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="108.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">g ~ o</text><path d="M232,88 A46.0,6 0 0 0 324,88 V122 A46.0,6 0 0 1 232,122 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="278.0" cy="88" rx="46.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="278.0" y="108.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">p ~ z</text><path d="M140,48 L62,82" fill="none" stroke="#9AA5B1" stroke-width="1.5" marker-end="url(#fig-bt-g)"/><path d="M170,48 L170,82" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-bt-a)"/><path d="M200,48 L278,82" fill="none" stroke="#9AA5B1" stroke-width="1.5" marker-end="url(#fig-bt-g)"/><text x="176" y="66" font-size="10" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">&#x27;kim%&#x27;</text><rect x="124" y="146" width="92" height="28" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="160.0" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">kim… 구간만</text><path d="M170,128 L170,144" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-bt-a)"/><rect x="16" y="196" width="308" height="30" rx="8" fill="#D64545" stroke="#1F2937"/><text x="170.0" y="211.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">&#x27;%test.com&#x27;: 잎 전부 처음부터 끝까지</text><text x="170" y="252" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">앞부분이 정해져야 내려갈 갈래를 고를 수 있다</text><text x="170" y="270" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">100만 행: 5μs vs 48ms (측정)</text></svg></div>

### LIKE와 인덱스

| 조건 | 인덱스로 좁히나 | 이유 |
|---|---|---|
| `email = 'kim@a.com'` | 예 | 정확한 값으로 한 길을 내려간다 |
| `email LIKE 'kim%'` | 예 | "kim 이상, kin 미만" 범위로 바꿔 이어진 구간만 읽는다 |
| `email LIKE '%test.com'` | 아니오 | 앞부분을 모르니 시작 위치를 정할 수 없다. 모두 읽어야 한다 |

끝 글자로 자주 찾아야 하면, 뒤집은 문자열이나 도메인만 따로 열로 두고 그 열에 인덱스를 거는 방법을 쓴다.

## 예제

SQLite 3.53.1에서 직접 실행했다. 무작위 이메일 100만 행(도메인 4종)에 `email` 인덱스를 걸고, 조건마다 5번 재서 중앙값을 적었다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스, 메모리 DB. SQLite는 `PRAGMA case_sensitive_like=ON`이어야 LIKE에 이 인덱스를 쓴다.)

| 조건 | 결과 | 걸린 시간 | 실행 계획 |
|---|---|---|---|
| `LIKE 'kim%'` | 65행 | 5μs | `SEARCH … USING COVERING INDEX (email>? AND email<?)` |
| `= '어떤 이메일'` | 1행 | 2μs | `SEARCH … USING COVERING INDEX (email=?)` |
| `LIKE '%test.com'` | 250,658행 | 72ms | `SCAN users` |
| `LIKE '%zzq@test.com'` | 13행 | 48ms | `SCAN users` |

- `'kim%'`은 실행 계획에 `email>? AND email<?`가 나왔다. 앞부분 패턴을 **범위**로 바꿔 인덱스를 탔다는 뜻이다.
- `'%zzq@test.com'`은 결과가 13행뿐인데도 48ms였다. 결과가 적어도 **어디서 시작할지 모르니** 100만 행을 다 읽는다. `'kim%'`보다 약 1만 배 느렸다.

## 내가 헷갈렸던 것

확인 문제는 맞혔다. 내 설명은 "B-트리는 위에서 아래로 앞 글자부터 비교하므로, 끝 글자로 찾는 것이 가장 비싸다"였다.

보충으로 받은 건 두 가지다.

- 비싼 이유를 더 정확히 하면, 앞부분을 모르면 **시작 위치 자체를 정할 수 없다**는 것이다. 그래서 끝까지 하나씩 검사한다(O(n)). 위 표의 `SCAN users`가 그 뜻이다.
- B-트리 노드는 **글자 하나씩 갈라지는 구조**(그건 트라이다)가 아니라, **키 전체 값의 범위**로 나뉜다. "앞 글자부터 비교"는 문자열을 사전 순으로 비교하는 방식이 그렇다는 것이지, 노드가 글자마다 있는 건 아니다.

## 정리 3줄

1. B-트리는 정렬된 키의 범위로 갈래를 나누고, 낮고 넓어서 몇 번만 내려가면 잎에 닿는다.
2. `=`과 `LIKE 'kim%'`은 범위로 바꿔 인덱스를 타고, `LIKE '%test.com'`은 시작 위치를 모르니 전부 읽는다.
3. 결과가 적다고 빠른 게 아니다. 100만 행에서 13행을 찾는 데 48ms, 65행을 찾는 데 5μs였다.

## 출처

- SQLite, The LIKE optimization: [sqlite.org](https://www.sqlite.org/optoverview.html#the_like_optimization)
- SQLite, EXPLAIN QUERY PLAN: [sqlite.org](https://www.sqlite.org/eqp.html)
- 강의 없이 튜터와 문답으로 공부했다. 측정값은 직접 실행한 결과다.
