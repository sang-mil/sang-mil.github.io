---
title: IT 공부 Day 7: 컨텍스트 스위칭
category: IT 공부
date: 2026-12-10
summary: 코어가 4개인데 계산 스레드를 400개로 늘리면 왜 빨라지지 않을까. 동시에 계산하는 건 여전히 4개뿐이고, 늘어나는 건 스레드를 갈아 끼우는 횟수다. 2코어에서 2개·400개·4000개로 직접 재 봤다.
---
## 들어가며

12월 10일의 공부 정리다. [프로세스와 스레드](/blog/os-process-thread/)에서 스레드를 나눴다면, 이번에는 "스레드를 많이 만들면 왜 오히려 손해인가"를 봤다.

- **범위**: 컨텍스트 스위칭(문맥 교환), 시간 조각, 스레드 수와 코어 수
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 강의 원문은 남아 있지 않아 개념은 다시 정리했다.
- **확인 문제**: 4코어에서 계산 작업 스레드를 4개에서 400개로 늘리면 느려지는 이유를 고르는 문제에서 ②를 골라 맞혔다.
- 이날 SQL 풀이는 기록이 남아 있지 않아 이 글에는 넣지 않았다.
- 그림의 파랑은 처리, 초록 원통은 대기·저장, 빨강은 손해가 생기는 곳이다.

## 핵심

### 컨텍스트 스위칭이란

코어 하나는 한 순간에 스레드 하나만 실행한다. 운영체제는 스레드마다 짧은 시간 조각을 주고, 조각이 끝나면 지금 스레드의 상태(레지스터, 다음에 실행할 위치 등)를 저장하고 다음 스레드의 상태를 복원한다. 이 갈아 끼우기가 **컨텍스트 스위칭**이다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 270" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="코어가 4개면 한 번에 계산하는 스레드는 4개뿐이고, 나머지 396개는 대기열에서 기다린다. 시간 조각이 끝날 때마다 운영체제가 레지스터를 저장하고 다음 스레드 것을 복원하는데, 스레드가 많을수록 이 교체 횟수가 늘어난다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>코어가 4개면 한 번에 계산하는 스레드는 4개뿐이고, 나머지 396개는 대기열에서 기다린다. 시간 조각이 끝날 때마다 운영체제가 레지스터를 저장하고 다음 스레드 것을 복원하는데, 스레드가 많을수록 이 교체 횟수가 늘어난다</title><defs><marker id="fig-cs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-cs-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker><marker id="fig-cs-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA5B1"/></marker></defs><rect x="10" y="8" width="320" height="118" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층: 코어 4개</text><rect x="20" y="36" width="66" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="53.0" y="49.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">코어1</text><text x="53.0" y="63.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">계산 중</text><rect x="96" y="36" width="66" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="129.0" y="49.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">코어2</text><text x="129.0" y="63.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">계산 중</text><rect x="172" y="36" width="66" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="205.0" y="49.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">코어3</text><text x="205.0" y="63.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">계산 중</text><rect x="248" y="36" width="66" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="281.0" y="49.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">코어4</text><text x="281.0" y="63.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">계산 중</text><text x="170" y="104" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">한 번에 계산하는 스레드는 4개뿐</text><rect x="10" y="140" width="320" height="122" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="155" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층: 운영체제</text><path d="M20,170 A65.0,6 0 0 0 150,170 V214 A65.0,6 0 0 1 20,214 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="170" rx="65.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="188.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">대기 스레드</text><text x="85.0" y="202.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">396개</text><rect x="180" y="166" width="140" height="50" rx="8" fill="#D64545" stroke="#1F2937"/><text x="250.0" y="184.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">교체(스위칭)</text><text x="250.0" y="198.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">레지스터 저장·복원</text><path d="M150,192 L178,192" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cs-a)"/><path d="M250,166 L250,80" fill="none" stroke="#D64545" stroke-width="1.5" marker-end="url(#fig-cs-r)"/><text x="170" y="240" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">스레드가 많을수록 교체 횟수가 늘어난다</text></svg></div>

### 스레드를 늘려도 빨라지지 않는 이유

- **동시에 계산하는 수는 코어 수가 상한이다.** 4코어면 스레드가 400개여도 한 순간에 계산하는 건 4개다. 나머지는 줄 서서 기다린다.
- **교체 횟수가 늘어난다.** 대기 스레드가 많을수록 시간 조각마다 갈아 끼울 일이 생긴다. 교체하는 동안은 아무 계산도 하지 않는다.
- **캐시가 식는다.** 다른 스레드가 코어를 쓰고 나면 L1·L2에 있던 내 데이터가 밀려나 있다. 다시 RAM에서 가져와야 한다([CS 02강의 메모리 계층](/blog/cs-map-02-memory-hierarchy/)).

그래서 계산 작업은 스레드 수를 **코어 수 근처**로 맞춘다. 반대로 네트워크 응답처럼 기다리는 일은 기다리는 동안 코어를 놓으니 스레드를 더 둘 수 있다.

## 예제

C로 같은 총 계산량(40억 번 더하기)을 스레드 T개로 나눠 돌리고, 걸린 시간과 문맥 교환 횟수(`getrusage`)를 쟀다. 두 번 실행한 값이다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스 **2코어**, gcc -O2)

| 스레드 수 | 걸린 시간 | 강제 교체(시간 조각 끝) | 자발적 교체 |
|---|---|---|---|
| 2 | 0.65초, 0.66초 | 21회, 15회 | 1회, 1회 |
| 400 | 0.66초, 0.68초 | 364회, 333회 | 1회, 4회 |
| 4000 | 0.87초, 0.89초 | 313회, 330회 | 3255회, 3958회 |

- 2개 → 400개: 시간은 거의 같은데 **강제 교체가 약 20배** 늘었다. 늘어난 건 교체 "횟수"다. 이 실험에서는 스레드마다 다루는 데이터가 아주 작아서 캐시가 식는 손해가 거의 안 보였다. 그래서 시간 차이가 2~3%에 그쳤다.
- 4000개: 약 33% 느려졌다. 스레드를 만들고 기다리는 비용과 자발적 교체가 크게 늘었다.
- 어느 경우에도 스레드를 늘려서 **빨라지지는 않았다**. 코어가 2개라서다.

## 내가 헷갈렸던 것

확인 문제는 맞혔다. 내 설명은 "스레드가 늘면 스위칭 비용이 오르고, 캐시 히트율이 떨어져 메모리 접근이 잦아진다"였다.

보충으로 받은 건 두 가지다.

- 늘어나는 건 교체 한 번의 비용보다 주로 **교체 횟수**(그래서 총비용)다. 위 표에서도 한 번의 교체가 비싸진 게 아니라 횟수가 늘었다.
- 핵심 전제는 **코어가 4개라 동시 계산은 4개까지**라는 점이다. 이걸 먼저 말해야 "왜 400개가 소용없는지"가 선다.

## 정리 3줄

1. 코어는 한 순간에 스레드 하나만 실행하고, 운영체제는 시간 조각마다 상태를 저장·복원하며 스레드를 갈아 끼운다(컨텍스트 스위칭).
2. 계산 작업은 코어 수 이상으로 스레드를 늘려도 동시 계산 수가 늘지 않고, 교체 횟수와 캐시 손해만 늘어난다.
3. 계산 스레드는 코어 수 근처로, 기다리는 일은 더 많이 둔다.

## 출처

- Linux man-pages, getrusage(2) — ru_nvcsw, ru_nivcsw: [man7.org](https://man7.org/linux/man-pages/man2/getrusage.2.html)
- Linux man-pages, sched(7): [man7.org](https://man7.org/linux/man-pages/man7/sched.7.html)
- 강의 없이 튜터와 문답으로 공부했다. 측정값은 직접 실행한 결과다.
