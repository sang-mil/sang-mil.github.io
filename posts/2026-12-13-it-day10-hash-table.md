---
title: IT 공부 Day 10: 해시 테이블과 바뀌는 키
category: IT 공부
date: 2026-12-13
summary: HashMap에 넣은 키 객체의 이메일을 바꾸면 같은 객체로 찾아도 null이 나온다. 항목은 그대로 남아 있는데, 찾으러 가는 칸이 달라졌기 때문이다. 자바로 직접 돌려 보니 내가 답에 쓴 "다른 값이 나올 수도 있다"까지 재현됐다.
---
## 들어가며

12월 13일의 공부 정리다. [이진 탐색](/blog/it-level-test-and-api/)이 정렬된 목록을 반씩 줄여 O(log n)으로 찾는다면, 해시 테이블은 계산 한 번으로 칸을 정해 평균 O(1)로 찾는다.

- **범위**: 해시 함수, 버킷(칸), 충돌, `hashCode`와 `equals`, 키를 바꾸면 생기는 일
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 강의 원문은 남아 있지 않아 개념은 다시 정리했다.
- **확인 문제**: HashMap 키 객체의 이메일을 바꾼 뒤 `get()`이 null인 이유를 고르는 문제에서 ②를 골라 맞혔다.
- 이날 SQL 풀이는 기록이 남아 있지 않아 이 글에는 넣지 않았다.
- 그림의 노랑은 키, 초록 원통은 칸, 회색은 빈 칸, 빨강은 잘못된 길이다.

## 핵심

### 해시 테이블이 찾는 방법

1. 키로 **해시값**을 계산한다(자바는 `hashCode()`).
2. 해시값으로 배열의 **칸 번호**를 정한다.
3. 그 칸에 있는 항목들 중에서 `equals()`로 같은 키를 찾는다. 서로 다른 키가 같은 칸에 오는 걸 **충돌**이라고 하고, 그래서 3단계가 필요하다.

모든 항목을 훑지 않고 칸 하나만 보니 평균 O(1)이다.

### 키를 바꾸면 길을 잃는다

넣을 때는 `kim@a.com`의 해시값으로 칸 3에 저장했다. 그 뒤 같은 객체의 이메일을 `kim@b.com`으로 바꾸면, 찾을 때는 새 해시값으로 계산한 칸 7로 간다. 칸 7은 비어 있으니 null이다. **항목은 칸 3에 그대로 남아 있다.**

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 236" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="kim@a.com의 해시값으로 3번 칸에 저장했는데, 키의 이메일을 kim@b.com으로 바꾸면 해시값이 달라져 7번 칸을 찾게 되고, 그 칸이 비어 있어 null이 나온다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>kim@a.com의 해시값으로 3번 칸에 저장했는데, 키의 이메일을 kim@b.com으로 바꾸면 해시값이 달라져 7번 칸을 찾게 되고, 그 칸이 비어 있어 null이 나온다</title><defs><marker id="fig-hash-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-hash-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker><marker id="fig-hash-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA5B1"/></marker></defs><rect x="16" y="30" width="130" height="40" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="81.0" y="50.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">키: kim@a.com</text><rect x="16" y="110" width="130" height="40" rx="8" fill="#D64545" stroke="#1F2937"/><text x="81.0" y="123.5" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">키: kim@b.com</text><text x="81.0" y="136.5" font-size="10" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">(같은 객체, 값만 바꿈)</text><path d="M200,32 A62.0,6 0 0 0 324,32 V66 A62.0,6 0 0 1 200,66 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="262.0" cy="32" rx="62.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="262.0" y="52.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">칸 3: 김철수</text><path d="M200,112 A62.0,6 0 0 0 324,112 V146 A62.0,6 0 0 1 200,146 Z" fill="#9AA5B1" stroke="#1F2937"/><ellipse cx="262.0" cy="112" rx="62.0" ry="6" fill="#9AA5B1" stroke="#1F2937"/><text x="262.0" y="132.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">칸 7: 비어 있음</text><path d="M146,50 L198,50" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-hash-a)"/><text x="172" y="41" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">해시 → 3</text><path d="M146,130 L198,130" fill="none" stroke="#D64545" stroke-width="1.5" marker-end="url(#fig-hash-r)"/><text x="172" y="121" font-size="10" font-weight="400" fill="#D64545" text-anchor="middle" dominant-baseline="central">해시 → 7</text><text x="261" y="172" font-size="11" font-weight="700" fill="#D64545" text-anchor="middle" dominant-baseline="central">→ get() = null</text><text x="170" y="196" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">항목은 칸 3에 그대로 남아 있다</text><text x="170" y="216" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">키에는 바뀌지 않는 값을 쓴다</text></svg></div>

- 같은 객체이니 `equals()`는 참이다. 문제는 그 전 단계, **칸을 잘못 찾아간 것**이다.
- 예전 이메일로 새 객체를 만들어 찾아도 null이다. 칸 3에는 가지만, 그 안의 객체는 이제 `kim@b.com`이라 `equals()`가 거짓이다.
- 그래서 해시 키에는 **바뀌지 않는 값**(불변 객체, 또는 바뀌지 않는 ID)을 쓴다.

## 예제

OpenJDK 21에서 직접 실행해 출력을 확인했다. `User`는 이메일로 `equals`와 `hashCode`를 만든 클래스다.

```java
Map<User, String> m = new HashMap<>();
User u = new User("kim@a.com");
m.put(u, "김철수");
u.email = "kim@b.com";               // 키 안의 값을 바꿈
m.get(u);                            // ?
m.put(new User("kim@b.com"), "다른 사람");
m.get(u);                            // ?
```

```text
바꾸기 전 get: 김철수
바꾼 뒤 get(같은 객체): null
containsKey(같은 객체): false
get(new User("kim@a.com")): null
size: 1, 순회하면 보임: [김철수]
새 이메일로 다른 항목을 넣은 뒤 get(u): 다른 사람, size: 2
```

- 크기는 1이고 순회하면 "김철수"가 보이는데, 어떤 키로도 꺼낼 수 없다. 맵 안에 갇힌 셈이다.
- 마지막 줄: 새 이메일과 같은 키로 다른 항목을 넣으니, `get(u)`가 엉뚱하게 "다른 사람"을 돌려줬다.

## 내가 헷갈렸던 것

확인 문제는 맞혔다. 내 설명은 "이메일을 바꾸면서 접근할 배열 위치를 잃고 비교도 달라진다. null이 나오거나 아예 다른 값이 나올 수도 있다"였다.

보충으로 받은 건 두 가지다.

- **비교는 달라지지 않는다.** 같은 객체라서 `equals()`는 참이다. 못 찾는 이유는 저장할 때의 해시값과 지금 해시값이 달라 칸을 잘못 가기 때문이다.
- **다른 값이 나오는 건 조건이 있다.** 새 이메일과 같은 키의 항목이 이미 있을 때다. 위 예제 마지막 줄이 바로 그 경우다. 내 답의 "다른 값이 나올 수도"는 맞는 말이었고, 언제 그런지를 보충받았다.

## 정리 3줄

1. 해시 테이블은 키의 해시값으로 칸을 정하고, 그 칸 안에서 `equals()`로 같은 키를 찾는다. 그래서 평균 O(1)이다.
2. 넣은 뒤에 키의 값을 바꾸면 해시값이 달라져 다른 칸을 찾아가고, 항목은 남아 있는데 꺼낼 수 없게 된다.
3. 해시 키에는 바뀌지 않는 값을 쓴다.

## 출처

- Oracle, `java.lang.Object.hashCode()` API 문서: [docs.oracle.com](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html#hashCode())
- Oracle, `java.util.Map` API 문서(가변 객체를 키로 쓸 때의 주의): [docs.oracle.com](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Map.html)
- 강의 없이 튜터와 문답으로 공부했다. 예제 출력은 직접 실행한 결과다.
