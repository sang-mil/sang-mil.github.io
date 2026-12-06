---
title: 운영체제: 프로세스와 스레드, 그리고 경쟁 상태
category: IT 공부
date: 2026-12-06
summary: 프로세스는 메모리를 따로 갖고 스레드는 힙을 함께 쓴다. count += 1이 왜 값을 잃어버리는지, CPython에서 언제 스레드를 쓰고 언제 프로세스를 쓰는지 직접 돌려 봤다.
---
## 들어가며

IT 개념을 하루 하나씩, 레벨 테스트에서 틀린 것부터 공부하고 있다. 이 글은 그 Day 2(12월 5일)의 정리다. 레벨 테스트 6번 "스레드끼리 공유하는 메모리 영역은?"을 틀린 게 출발점이었다.

- **범위**: 프로세스와 스레드, 메모리 공유, 경쟁 상태, 락, CPython의 GIL
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 그래서 출처가 강의가 아니라 공식 문서다.
- **확인 문제**: 개념 확인 4문제는 모두 맞혔다. 응용 문제에서 CPython의 스레드·프로세스 쓰임을 반대로 답했다가, 설명을 듣고 다시 푼 2문제는 맞혔다.
- 그림의 노랑은 입력, 파랑은 처리, 초록 원통은 저장, 빨강은 문제가 생긴 곳이다.

## 핵심

### 프로세스와 스레드

- **프로세스**는 실행 중인 프로그램이다. OS가 프로세스마다 메모리 공간(코드·데이터·힙·스택)을 따로 준다([CS 01강](/blog/cs-map-01-big-picture/)의 "프로세스 단위로 할당"). 그래서 한 프로세스가 죽거나 값을 바꿔도 다른 프로세스는 영향을 받지 않는다. 이게 **격리**다.
- **스레드**는 프로세스 안에서 실제로 실행되는 흐름이다. 한 프로세스의 스레드들은 **코드·데이터·힙을 함께 쓰고**, 스택과 레지스터만 각자 갖는다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 252" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="프로세스 두 개는 각자 count를 따로 가져 하나씩 올려도 부모의 count는 0이다. 한 프로세스 안의 스레드 두 개는 스택은 따로지만 힙과 데이터를 공유해서 같은 count를 올린다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>프로세스 두 개는 각자 count를 따로 가져 하나씩 올려도 부모의 count는 0이다. 한 프로세스 안의 스레드 두 개는 스택은 따로지만 힙과 데이터를 공유해서 같은 count를 올린다</title><defs><marker id="fig-pt-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-pt-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="8" y="8" width="158" height="236" rx="10" fill="none" stroke="#4F71BE" stroke-width="1.5"/><text x="18" y="24" font-size="12" font-weight="700" fill="currentColor">프로세스 따로</text><rect x="20" y="34" width="134" height="26" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="87.0" y="47.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">프로세스 A</text><path d="M30,70 A57.0,6 0 0 0 144,70 V98 A57.0,6 0 0 1 30,98 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="87.0" cy="70" rx="57.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="87.0" y="87.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">count = 1</text><rect x="20" y="120" width="134" height="26" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="87.0" y="133.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">프로세스 B</text><path d="M30,156 A57.0,6 0 0 0 144,156 V184 A57.0,6 0 0 1 30,184 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="87.0" cy="156" rx="57.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="87.0" y="173.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">count = 1</text><text x="87" y="222" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">부모의 count = 0</text><rect x="174" y="8" width="158" height="236" rx="10" fill="none" stroke="#4F71BE" stroke-width="1.5"/><text x="184" y="24" font-size="12" font-weight="700" fill="currentColor">스레드 같이</text><rect x="186" y="34" width="62" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="217.0" y="47.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">스레드1</text><text x="217.0" y="61.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">스택</text><rect x="258" y="34" width="62" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="289.0" y="47.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">스레드2</text><text x="289.0" y="61.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">스택</text><path d="M217,74 L230,118" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-pt-a)"/><path d="M289,74 L276,118" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-pt-a)"/><path d="M190,126 A63.0,6 0 0 0 316,126 V176 A63.0,6 0 0 1 190,176 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="253.0" cy="126" rx="63.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="253.0" y="147.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">공유: 힙·데이터</text><text x="253.0" y="161.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">count</text><text x="253" y="205" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">코드도 공유</text><text x="253" y="222" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">같은 count를 올린다</text></svg></div>

| | 프로세스끼리 | 같은 프로세스의 스레드끼리 |
|---|---|---|
| 코드·데이터·힙 | 따로 | 공유 |
| 스택 | 따로 | 따로 |
| 하나가 죽으면 | 나머지는 산다 | 프로세스 전체가 위험하다 |
| 값 주고받기 | 파이프, 소켓 같은 별도 통로 | 같은 변수를 그냥 읽는다 |

레벨 테스트에서 틀린 게 바로 이 표의 첫 줄이다. 스레드끼리 함께 쓰는 건 힙이다. 스택은 함수 호출마다 쌓이는 자리라서 스레드마다 따로 있어야 한다.

### 경쟁 상태

`count += 1`은 한 줄이지만 CPU에서는 세 단계다. 읽고(load), 더하고(add), 쓴다(store). 두 스레드가 같은 값을 동시에 읽으면, 한쪽이 쓴 결과를 다른 쪽이 덮어써서 더하기 하나가 사라진다. 실행 순서에 따라 결과가 달라지는 이 상황이 **경쟁 상태**다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="스레드 A와 B가 둘 다 balance 0을 읽은 뒤 각자 1을 저장해서, 1을 두 번 더했는데 결과가 1이다. A의 더하기가 사라졌다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>스레드 A와 B가 둘 다 balance 0을 읽은 뒤 각자 1을 저장해서, 1을 두 번 더했는데 결과가 1이다. A의 더하기가 사라졌다</title><defs><marker id="fig-race-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-race-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><text x="68" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">스레드 A</text><text x="170" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">메모리 balance</text><text x="272" y="18" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">스레드 B</text><rect x="16" y="40" width="104" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="68.0" y="55.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">load → 0</text><path d="M140,44 A30.0,6 0 0 0 200,44 V66 A30.0,6 0 0 1 140,66 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="44" rx="30.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="58.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">0</text><path d="M140,55 L122,55" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-race-a)"/><rect x="220" y="92" width="104" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="272.0" y="107.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">load → 0</text><path d="M140,96 A30.0,6 0 0 0 200,96 V118 A30.0,6 0 0 1 140,118 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="96" rx="30.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="110.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">0</text><path d="M200,107 L218,107" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-race-a)"/><rect x="16" y="144" width="104" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="68.0" y="159.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">0+1 store</text><path d="M140,148 A30.0,6 0 0 0 200,148 V170 A30.0,6 0 0 1 140,170 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="148" rx="30.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="162.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1</text><path d="M120,159 L138,159" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-race-a)"/><rect x="220" y="196" width="104" height="30" rx="8" fill="#D64545" stroke="#1F2937"/><text x="272.0" y="211.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">0+1 store</text><path d="M140,200 A30.0,6 0 0 0 200,200 V222 A30.0,6 0 0 1 140,222 Z" fill="#D64545" stroke="#1F2937"/><ellipse cx="170.0" cy="200" rx="30.0" ry="6" fill="#D64545" stroke="#1F2937"/><text x="170.0" y="214.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1</text><path d="M220,211 L202,211" fill="none" stroke="#D64545" stroke-width="1.5" marker-end="url(#fig-race-r)"/><text x="170" y="252" font-size="11" font-weight="700" fill="#D64545" text-anchor="middle" dominant-baseline="central">+1을 두 번 했는데 결과는 1</text><text x="170" y="272" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">A가 쓴 1을 B가 같은 1로 덮었다</text></svg></div>

막는 방법은 **락**이다. load부터 store까지를 한 번에 한 스레드만 하게 묶는다. 다만 락은 그 프로세스 안에서만 통한다. 서버가 2대면 서로의 락이 보이지 않으니, 두 서버가 함께 보는 곳(DB의 락 같은)에서 막아야 한다.

### 경쟁 상태와 멱등성은 다른 이야기다

- **경쟁 상태**: 여러 실행 흐름이 **동시에** 같은 값을 건드려서, 순서에 따라 결과가 달라지는 문제
- **멱등성**: 같은 요청을 **여러 번** 보내도 결과가 한 번 보낸 것과 같은 성질. 예: "잔액을 5000으로 설정"은 멱등이고, "잔액에 1000 더하기"는 멱등이 아니다.

멱등한 요청이라도 동시에 들어오면 경쟁 상태는 생길 수 있다. 하나는 "동시에", 하나는 "여러 번"에 관한 말이다.

### CPython에서 스레드와 프로세스 고르기

CPython에는 GIL(전역 인터프리터 락)이 있어서, 한 프로세스 안에서는 한 번에 한 스레드만 파이썬 코드를 실행한다.

- **기다리는 일**(네트워크 응답, 파일, `sleep`): 기다리는 동안 GIL을 놓으니 **스레드**로 충분하다.
- **계산하는 일**: 스레드를 늘려도 한 번에 하나만 계산한다. 코어를 여러 개 쓰려면 **프로세스**를 나눈다.

(보충) Python 3.13부터 GIL을 끈 실험용 빌드가 따로 있다. 아래 측정은 기본 빌드(GIL 켜짐)에서 했다.

## 예제

Python 3.13(GIL 켜짐)에서 직접 실행해 출력을 확인했다. 측정 조건: 내 노트북이 아니라 클라우드 리눅스 2코어.

### 1. 공유되는지 직접 보기

```py
count = 0
def add_one():
    global count
    count += 1

# 스레드 4개가 add_one 실행 → count = 4
# 프로세스 4개가 add_one 실행 → 부모의 count = 0
```

스레드는 같은 `count`를 올렸고, 프로세스는 각자 복사본을 올려서 부모의 값은 그대로였다. Day 2 확인 문제("프로세스 4개면 count는?")를 코드로 다시 확인한 것이다.

### 2. 경쟁 상태 만들기

읽기와 쓰기 사이에 `time.sleep(0)`을 넣어 다른 스레드가 끼어들 틈을 일부러 만들었다. 스레드 4개가 1000번씩, 기대값은 4000이다.

```py
def deposit_unsafe(n):
    global balance
    for _ in range(n):
        v = balance        # load
        time.sleep(0)      # 여기서 다른 스레드로 넘어갈 수 있다
        balance = v + 1    # store
```

| 회차 | 락 없음 | 락 있음 |
|---|---|---|
| 1 | 1003 | 4000 |
| 2 | 1000 | 4000 |
| 3 | 1001 | 4000 |

락이 없으면 4000번 중 약 3000번이 사라졌다. `with lock:`으로 load~store를 묶으니 매번 4000이었다.

### 3. 기다리는 일과 계산하는 일

| 작업 2개 | 순서대로 | 스레드 2개 | 프로세스 2개 |
|---|---|---|---|
| 0.5초 기다리기 | 1.00초 | 0.50초 | 측정 안 함 |
| 3천만 번 더하기 | 1.25~1.62초 | 1.58~1.59초 | 0.84~0.88초 |

(두 번 실행한 범위다.) 기다리는 일은 스레드만으로 절반이 됐다. 계산하는 일은 스레드로는 줄지 않았고, 프로세스로 나눠야 줄었다. 2배가 아니라 1.5~1.9배 정도인 건 프로세스를 띄우는 비용이 들어서다.

## 내가 헷갈렸던 것

- **스레드가 공유하는 영역**: 레벨 테스트에서 틀렸다. 공유하는 건 힙(그리고 코드·데이터)이고, 스택은 스레드마다 따로다. Day 2 추가 문제(스레드별 스택, 프로세스 격리)에서는 맞혔다.
- **경쟁 상태를 멱등성이라고 불렀다**: 서버 2대가 같은 DB 값을 고치는 문제에서 왜 DB에서 막아야 하는지 이유는 맞혔는데, 문제 이름을 멱등성이라고 했다. 동시에 건드려서 생기는 건 경쟁 상태다.
- **CPython 쓰임을 반대로 답했다**: 기다리는 일에 프로세스, 계산하는 일에 스레드라고 했다. GIL 때문에 반대다. 설명을 듣고 다시 푼 2문제는 맞혔다.
- **`count += 1`이 두 스레드에서 돌면?**: 결과가 1 또는 2라고 맞혔다. 둘 다 0을 읽고 1을 쓰면 1이다.

## 정리 3줄

1. 프로세스는 메모리를 따로 받아 서로 격리되고, 같은 프로세스의 스레드는 코드·데이터·힙을 공유하고 스택만 따로 갖는다.
2. `count += 1`은 load·add·store 세 단계라서 여러 스레드가 동시에 하면 값을 잃는다(경쟁 상태). 락으로 묶고, 서버가 여러 대면 공유하는 곳(DB)에서 막는다.
3. CPython에서는 기다리는 일은 스레드로, 계산하는 일은 프로세스로 나눈다.

## 출처

- Python 공식 문서, threading: [docs.python.org](https://docs.python.org/3/library/threading.html)
- Python 공식 문서, multiprocessing: [docs.python.org](https://docs.python.org/3/library/multiprocessing.html)
- 강의 없이 튜터와 문답으로 공부했다. 실험 코드와 숫자는 직접 돌린 결과다.
