---
title: IT 공부 Day 8: 가상 메모리와 스왑
category: IT 공부
date: 2026-12-11
summary: 프로그램이 보는 주소는 진짜 RAM 주소가 아니다. 200MB를 받아도 만지기 전에는 RAM을 쓰지 않았고, 처음 만질 때 4KB마다 폴트가 1번씩 났다. CPU는 놀고 스왑만 계속될 때 스레드를 늘리면 안 되는 이유도 정리했다.
---
## 들어가며

12월 11일의 공부 정리다. [CS 02강](/blog/cs-map-02-memory-hierarchy/)에서 스왑과 페이지 폴트를 처음 봤고, 이번에는 그 밑바탕인 가상 메모리를 봤다. [Day 7 컨텍스트 스위칭](/blog/it-day7-context-switching/)과 같은 "1회 비용 대 횟수" 이야기로 이어진다.

- **범위**: 가상 주소, 페이지 테이블, 페이지 폴트, 스왑
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다. 강의 원문은 남아 있지 않아 개념은 다시 정리했다.
- **확인 문제**: CPU 사용률은 낮은데 스왑이 계속될 때 스레드를 늘릴지 묻는 문제에서 ②를 골라 맞혔다.
- 이날 SQL 풀이는 기록이 남아 있지 않아 이 글에는 넣지 않았다.
- 그림의 노랑은 프로그램, 파랑은 처리, 초록 원통은 RAM, 빨강은 느린 길(스왑)이다.

## 핵심

### 프로그램이 보는 주소는 가짜다

프로세스마다 자기만의 **가상 주소 공간**이 있다. 프로그램이 쓰는 주소는 이 가상 주소이고, CPU가 **페이지 테이블**을 보고 실제 RAM 위치로 바꾼다. 바꾸는 단위는 **페이지**(보통 4KB)다.

- 그래서 프로세스끼리 같은 주소를 써도 서로의 메모리를 건드리지 않는다(격리).
- 그리고 실제 RAM보다 많은 메모리를 "준 것처럼" 할 수 있다. 실제 자리는 처음 쓸 때 배정하고, 모자라면 덜 쓰는 페이지를 SSD(스왑)로 내보낸다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="프로세스가 가상 주소에 접근하면 페이지 테이블이 실제 RAM 위치를 알려 준다. RAM에 있으면 바로 쓰고, 스왑으로 내보낸 페이지면 페이지 폴트가 나서 운영체제가 SSD에서 다시 읽어 온다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>프로세스가 가상 주소에 접근하면 페이지 테이블이 실제 RAM 위치를 알려 준다. RAM에 있으면 바로 쓰고, 스왑으로 내보낸 페이지면 페이지 폴트가 나서 운영체제가 SSD에서 다시 읽어 온다</title><defs><marker id="fig-vm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-vm-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker><marker id="fig-vm-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA5B1"/></marker></defs><rect x="10" y="8" width="320" height="92" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="20" y="36" width="130" height="44" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="85.0" y="51.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">프로세스</text><text x="85.0" y="65.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">가상 주소 0x7f…</text><rect x="190" y="36" width="130" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="255.0" y="51.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">페이지 테이블</text><text x="255.0" y="65.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">가상 → 실제</text><path d="M150,58 L188,58" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-vm-a)"/><rect x="10" y="118" width="320" height="174" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="133" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M30,156 A55.0,6 0 0 0 140,156 V200 A55.0,6 0 0 1 30,200 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="156" rx="55.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="174.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><text x="85.0" y="188.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">있으면 바로</text><path d="M200,156 A55.0,6 0 0 0 310,156 V200 A55.0,6 0 0 1 200,200 Z" fill="#D64545" stroke="#1F2937"/><ellipse cx="255.0" cy="156" rx="55.0" ry="6" fill="#D64545" stroke="#1F2937"/><text x="255.0" y="174.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD 스왑</text><text x="255.0" y="188.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">내보낸 페이지</text><path d="M230,80 L95,148" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-vm-a)"/><path d="M285,80 L255,148" fill="none" stroke="#D64545" stroke-width="1.5" marker-end="url(#fig-vm-r)"/><text x="292" y="98" font-size="10" font-weight="400" fill="#D64545" text-anchor="start" dominant-baseline="central">페이지</text><text x="292" y="111" font-size="10" font-weight="400" fill="#D64545" text-anchor="start" dominant-baseline="central">폴트</text><path d="M198,186 L142,186" fill="none" stroke="#D64545" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#fig-vm-r)"/><text x="170" y="228" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">4KB 페이지 단위로 다시 읽어 옴</text><text x="170" y="252" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">폴트 한 번 = SSD 왕복 한 번</text><text x="170" y="270" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">스레드가 늘면 필요한 페이지도 늘어 폴트 횟수가 는다</text></svg></div>

### 폴트에는 가벼운 것과 무거운 것이 있다

| | 언제 | 비용 |
|---|---|---|
| 가벼운 폴트(minor) | 처음 쓰는 페이지에 RAM 자리를 배정할 때 | RAM 안에서 끝남 |
| 무거운 폴트(major) | 스왑으로 내보낸 페이지를 다시 쓸 때 | SSD에서 읽어 와야 함 |

### CPU는 노는데 스왑이 계속된다면

CPU가 놀고 있는 건 계산할 게 없어서가 아니라 **SSD에서 페이지가 오기를 기다리기 때문**이다. 이때 스레드를 늘리면 스레드마다 스택과 작업 데이터가 필요해 RAM이 더 모자라고, 내보내고 다시 읽는 일이 더 잦아진다. 그래서 먼저 메모리를 누가 얼마나 쓰는지 찾아 줄이거나 RAM을 늘려야 한다.

## 예제

C로 200MB를 `malloc`한 뒤, 단계마다 가벼운 폴트 수(`getrusage`의 `ru_minflt`)를 쟀다. 두 번 실행해 같은 값이 나왔다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스, 페이지 크기 4096B)

| 단계 | 폴트 수 |
|---|---|
| `malloc(200MB)` 받기만 | 3 |
| 앞 100MB를 처음 쓰기(4KB마다 1바이트) | 25,599 |
| 같은 앞 100MB를 다시 쓰기 | 0 |
| 뒤 100MB를 처음 쓰기 | 25,600 |

- 100MB ÷ 4KB = 25,600페이지다. **처음 만지는 페이지마다 폴트가 딱 1번** 났다.
- 받기만 했을 때는 폴트가 거의 없었다. 가상 주소만 받았고, RAM 자리는 쓸 때 배정됐다.
- 다시 쓸 때는 0번이다. 이미 RAM에 있기 때문이다.
- 이 실험의 폴트는 모두 가벼운 폴트다. 스왑까지 가는 무거운 폴트는 RAM이 모자라야 생겨서 재현하지 않았다.

## 내가 헷갈렸던 것

확인 문제는 맞혔다. 내 설명은 "스왑 원인을 찾아 최적화하는 것이 1순위이고, 스레드를 늘리면 스왑 때마다 드는 비용이 커져 악화된다"였다.

보충으로 받은 건 하나다. 주로 커지는 건 스왑 **한 번의 비용**이 아니라 **횟수**다. 스레드가 늘면 필요한 메모리가 늘고, 그래서 페이지 폴트가 더 자주 난다. 하루 전 [Day 7](/blog/it-day7-context-switching/)에서 받은 보충("교체 한 번의 비용보다 교체 횟수")과 같은 구분이다. 이틀 연속 같은 지점을 짚였으니, 앞으로 "비용이 커진다"고 쓸 때는 한 번이 비싸지는지 횟수가 늘어나는지부터 나눠서 쓰기로 했다.

## 정리 3줄

1. 프로그램은 가상 주소를 쓰고, 페이지 테이블이 4KB 페이지 단위로 실제 RAM 위치를 알려 준다.
2. RAM 자리는 처음 쓸 때 배정되고(가벼운 폴트), 모자라면 페이지를 스왑으로 내보냈다가 다시 읽는다(무거운 폴트).
3. CPU는 놀고 스왑이 계속되면 스레드를 늘릴 게 아니라 메모리 사용을 줄여야 한다. 늘어나는 건 폴트 횟수다.

## 출처

- Linux man-pages, getrusage(2) — ru_minflt, ru_majflt: [man7.org](https://man7.org/linux/man-pages/man2/getrusage.2.html)
- The Linux Kernel documentation, Memory Management Concepts: [docs.kernel.org](https://docs.kernel.org/admin-guide/mm/concepts.html)
- 강의 없이 튜터와 문답으로 공부했다. 측정값은 직접 실행한 결과다.
