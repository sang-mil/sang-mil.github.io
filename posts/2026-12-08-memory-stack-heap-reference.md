---
title: 메모리: 스택과 힙, 함수가 끝나도 배열이 남는 이유
category: IT 공부
date: 2026-12-08
summary: 함수가 끝나면 지역 변수는 사라지는데, 그 함수가 만든 배열은 왜 남을까. 돌려받는 건 배열이 아니라 참조(주소)이고, 누군가 그 주소를 들고 있는 한 GC가 치우지 않는다.
---
## 들어가며

IT 개념을 하루 하나씩 공부하는 중이고, 이 글은 Day 4(12월 7일) 정리다. [프로세스와 스레드 글](/blog/os-process-thread/)에서 "스레드는 힙을 같이 쓰고 스택은 각자 갖는다"고 정리했는데, 그럼 스택과 힙에는 각각 무엇이 들어가는지가 다음 질문이었다.

- **범위**: 스택과 힙, 참조 복사, 가비지 컬렉션(GC)과 도달 가능성
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다.
- **확인 문제**: `make()`가 배열을 돌려준 뒤에도 값이 유지되는 이유를 고르는 문제에서 ②를 골라 맞혔다.
- 그림의 노랑은 변수(입력), 파랑은 실행 중인 칸, 초록 원통은 힙의 객체, 회색은 이미 끝난 것, 빨강은 버려진 것이다.

## 핵심

### 스택과 힙

| | 스택 | 힙 |
|---|---|---|
| 들어가는 것 | 함수 호출마다 생기는 칸(프레임): 지역 변수, 매개변수 | `new`로 만든 객체, 배열 |
| 언제 사라지나 | 함수가 끝나면 그 칸이 통째로 사라진다 | 아무도 가리키지 않게 되면 GC가 치운다 |
| 누가 쓰나 | 스레드마다 따로 | 같은 프로세스의 스레드가 함께 |
| 크기 | 작다. 너무 깊이 부르면 넘친다 | 크다 |

### 돌려받는 건 배열이 아니라 주소다

```java
static int[] make() {
    int[] a = {1, 2, 3};   // a는 make()의 스택 칸, 배열 자체는 힙
    return a;              // 배열을 통째로 복사하지 않고 주소를 돌려준다
}
int[] r = make();          // r이 그 주소를 복사해서 받는다
```

`make()`가 끝나면 스택의 `a`는 사라진다. 하지만 `a`는 배열의 **주소**를 담은 칸이었을 뿐이고, 배열은 힙에 있다. `return`할 때 그 주소가 `r`에 복사됐으니, 배열은 여전히 `r`을 통해 닿을 수 있다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="make()가 끝나면 스택의 make 칸과 지역 변수 a는 사라지지만, a가 가리키던 힙의 배열은 main의 r과 s가 같은 주소를 들고 있어서 남는다. 아무도 가리키지 않는 다른 배열은 GC가 수거한다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>make()가 끝나면 스택의 make 칸과 지역 변수 a는 사라지지만, a가 가리키던 힙의 배열은 main의 r과 s가 같은 주소를 들고 있어서 남는다. 아무도 가리키지 않는 다른 배열은 GC가 수거한다</title><defs><marker id="fig-sh-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-sh-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="8" y="8" width="150" height="284" rx="10" fill="none" stroke="#4F71BE" stroke-width="1.5"/><text x="18" y="24" font-size="12" font-weight="700" fill="currentColor">스택 (스레드마다)</text><rect x="20" y="36" width="126" height="26" rx="8" fill="#9AA5B1" stroke="#1F2937"/><text x="83.0" y="49.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">make() 칸: 끝남</text><rect x="28" y="66" width="110" height="26" rx="8" fill="#9AA5B1" stroke="#1F2937"/><text x="83.0" y="79.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">a (사라짐)</text><rect x="20" y="120" width="126" height="26" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="83.0" y="133.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">main() 칸</text><rect x="28" y="152" width="110" height="26" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="83.0" y="165.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">r = 주소</text><rect x="28" y="186" width="110" height="26" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="83.0" y="199.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">s = 같은 주소</text><text x="83" y="236" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">참조만 들고 있다</text><rect x="174" y="8" width="158" height="284" rx="10" fill="none" stroke="#4F71BE" stroke-width="1.5"/><text x="184" y="24" font-size="12" font-weight="700" fill="currentColor">힙 (함께 씀)</text><path d="M190,150 A63.0,6 0 0 0 316,150 V196 A63.0,6 0 0 1 190,196 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="253.0" cy="150" rx="63.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="253.0" y="169.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">int[] 배열</text><text x="253.0" y="183.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">{99, 2, 3}</text><path d="M190,236 A63.0,6 0 0 0 316,236 V270 A63.0,6 0 0 1 190,270 Z" fill="#D64545" stroke="#1F2937"/><ellipse cx="253.0" cy="236" rx="63.0" ry="6" fill="#D64545" stroke="#1F2937"/><text x="253.0" y="256.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">버려진 배열</text><path d="M138,165 L188,168" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-sh-a)"/><path d="M138,199 L188,182" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-sh-a)"/><text x="253" y="222" font-size="10" font-weight="400" fill="#D64545" text-anchor="middle" dominant-baseline="central">아무도 안 가리킴 → GC</text><text x="253" y="60" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">r과 s가 가리키는 한</text><text x="253" y="76" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">수거되지 않는다</text></svg></div>

### GC는 "닿을 수 있는가"로 판단한다

GC는 오래됐는지가 아니라 **지금 누군가 가리키고 있는지**(도달 가능성)를 본다. 스택의 지역 변수처럼 지금 살아 있는 곳에서 출발해 참조를 따라가 닿는 객체는 남기고, 닿지 않는 객체를 치운다. 그래서 `r`이 배열 주소를 들고 있는 한 배열은 수거되지 않는다.

### 참조 복사와 값 복사

- `int[] s = r;`은 배열을 하나 더 만드는 게 아니라 **주소를 복사**한다. 배열은 하나, 이름은 둘이다. `s[0]`을 바꾸면 `r[0]`도 바뀐다.
- `int y = x;`처럼 기본형은 **값을 복사**한다. `y`를 바꿔도 `x`는 그대로다.

이게 스레드 이야기와 이어진다. 스레드마다 스택은 따로지만, 두 스레드의 지역 변수가 **같은 힙 객체의 주소**를 들고 있으면 같은 객체를 함께 고치게 된다. 경쟁 상태가 힙에서 생기는 이유다.

## 예제

OpenJDK 21에서 직접 컴파일하고 실행해 출력을 확인했다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스)

```java
int[] r = make();
System.out.println("r[0]=" + r[0] + ", r.length=" + r.length);

int[] s = r;  s[0] = 99;
System.out.println("s[0]=99 후 r[0]=" + r[0] + ", 같은 배열? " + (r == s));

int x = 5; int y = x; y = 7;
System.out.println("y=7 후 x=" + x);
```

```text
r[0]=1, r.length=3
s[0]=99 후 r[0]=99, 같은 배열? true
y=7 후 x=5
```

### 닿을 수 없는 배열만 사라진다

`WeakReference`는 GC를 막지 않는 참조라서, 객체가 수거됐는지 들여다볼 때 쓸 수 있다. `r`이 가리키는 배열과, `make()`로 만들고 아무 변수에도 담지 않은 배열을 두고 `System.gc()`를 불렀다.

```text
r이 가리키는 배열 남음? true / 아무도 안 가리키는 배열 남음? false
```

세 번 실행해서 세 번 다 같았다. 다만 `System.gc()`는 "치워 달라"는 요청일 뿐이라, 언제 치울지는 JVM이 정한다. 그래서 다른 환경에서는 버려진 배열이 아직 남아 있을 수도 있다.

### 스택은 작다

자기 자신을 끝없이 부르는 함수로 스택이 넘칠 때(`StackOverflowError`)까지의 깊이를 쟀다. 5번 재니 10,732 ~ 22,516번으로 매번 달랐다. 기본 스택 크기 안에서 프레임 크기가 실행 중 최적화(JIT)에 따라 달라지기 때문으로 보인다. 어쨌든 수만 번 정도면 넘친다. 힙은 기본 설정으로도 이보다 훨씬 크다.

## 내가 헷갈렸던 것

이번 Day 4에는 틀린 문제가 없었다. 확인 문제의 내 설명은 이랬다.

> make가 반환하는 건 참조 주소이고, r이 그 주소를 복사했으니 힙의 객체는 수거되지 않는다

참조 복사와 GC의 도달 가능성을 둘 다 짚었다. 그리고 12월 5일 레벨 테스트에서 틀렸던 "스레드는 힙을 공유하고 스택은 각자 갖는다"를 이번 내용과 스스로 이어서 설명했다. 틀렸던 문제가 다음 개념의 발판이 된 셈이다.

## 정리 3줄

1. 스택에는 함수마다 생기는 칸(지역 변수)이 쌓였다가 함수가 끝나면 사라지고, `new`로 만든 객체와 배열은 힙에 남는다.
2. 함수가 배열을 돌려줄 때 넘어가는 건 주소다. 그 주소를 누군가 들고 있으면 GC는 배열을 치우지 않는다.
3. 참조형 대입은 주소 복사(같은 객체를 함께 봄), 기본형 대입은 값 복사다. 그래서 스레드들이 같은 힙 객체를 함께 고칠 수 있다.

## 출처

- Oracle, Java Language Specification 4.12.3 Kinds of Variables, 12.6 Finalization of Class Instances: [docs.oracle.com](https://docs.oracle.com/javase/specs/jls/se21/html/index.html)
- Oracle, `java.lang.ref.WeakReference` API 문서: [docs.oracle.com](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ref/WeakReference.html)
- 강의 없이 튜터와 문답으로 공부했다. 예제 출력은 직접 실행한 결과다.
