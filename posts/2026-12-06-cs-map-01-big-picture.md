---
title: CS 전체 지도 01강: 네 과목은 하나의 시스템이다
category: IT 공부
date: 2026-12-06
summary: 컴퓨터 구조·운영체제·자료구조와 알고리즘·프로그래밍을 한 장의 지도로 잇고, 변수 하나를 세 층에서 따라가 봤다. 11월 17일 시험 82점으로 통과한 기록.
---
## 들어가며

자바 스터디와 따로, 컴퓨터공학 전체를 넓고 얕게 훑는 공부를 시작했다. 깊게 파기 전에 "무엇이 어디에 연결되는지"부터 머릿속에 지도로 그려 두려는 것이다. 이 글은 그 첫 강의 정리다.

- **범위**: 널널한 개발자 TV 「넓고 얕게 배우는 컴퓨터 구조, 자료구조와 알고리즘, 프로그래밍, 운영체제」 01강 「들어가기에 앞서」
- **공부 방식**: 영상을 끝까지 보고, 튜터(Claude)와 문답으로 정리했다. 그 기록을 다른 세션이 검증하고, 또 다른 세션이 시험을 냈다.
- **시험**: 11월 17일 100점 만점에 82점으로 통과했다. 흐름 추적 문항은 20/20.
- 강의 밖에서 덧붙인 내용은 (보충)으로 표시했다. 그림은 [자바 글](/blog/java-part1-ch1-3-basics/)과 같은 규칙이다. 위가 SW 층, 아래가 HW 층이고, 노랑은 입력, 파랑은 처리, 초록 원통은 저장이다.

## 핵심

### 왜 지도가 먼저인가

학교에서는 과목을 쪼개서 배웠다. 그런데 "변수" 하나만 봐도 프로그래밍 용어이면서, 실체는 메모리(컴퓨터 구조)의 한 공간이고, 그 메모리를 나눠 주는 건 운영체제다. 과목은 따로지만 실제로는 하나의 시스템이라서, 지도가 없으면 같은 대상이 과목마다 다른 얼굴로 나올 때 서로 잇지 못한다.

### 네 과목과 맡은 자리

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 318" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="코드를 컴파일러가 실행 파일로 만들고, 실행하면 운영체제가 프로세스를 만들어 메모리를 할당한다. 하드웨어 층에서는 CPU, RAM, 입출력장치가 이어져 있다. 자료구조와 알고리즘은 코드 안의 도구다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>코드를 컴파일러가 실행 파일로 만들고, 실행하면 운영체제가 프로세스를 만들어 메모리를 할당한다. 하드웨어 층에서는 CPU, RAM, 입출력장치가 이어져 있다. 자료구조와 알고리즘은 코드 안의 도구다</title><defs><marker id="fig-map-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-map-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="10" y="8" width="320" height="170" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="20" y="34" width="80" height="30" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="60.0" y="49.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">코드</text><path d="M100,49 L118,49" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-map-a)"/><rect x="120" y="34" width="90" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="165.0" y="49.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">컴파일러</text><path d="M210,49 L228,49" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-map-a)"/><path d="M232,36 A45.0,6 0 0 0 322,36 V64 A45.0,6 0 0 1 232,64 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="277.0" cy="36" rx="45.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="277.0" y="53.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">실행 파일</text><text x="20" y="86" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">도구: 자료구조·알고리즘</text><text x="20" y="101" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">(배열·스택 / 정렬·탐색)</text><path d="M277,70 L277,118" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-map-a)"/><text x="283" y="95" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">실행</text><rect x="40" y="120" width="260" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="134.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">운영체제</text><text x="170.0" y="149.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">프로세스 생성 · 메모리 할당</text><rect x="10" y="196" width="320" height="114" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="211" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M170,164 L170,236" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-map-a)"/><text x="176" y="186" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">프로세스 단위로 할당</text><rect x="20" y="244" width="80" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="60.0" y="258.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text><text x="60.0" y="273.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">연산</text><path d="M130,246 A40.0,6 0 0 0 210,246 V284 A40.0,6 0 0 1 130,284 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170.0" cy="246" rx="40.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170.0" y="260.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><text x="170.0" y="275.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">기억</text><rect x="240" y="244" width="80" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="280.0" y="258.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">입출력</text><text x="280.0" y="273.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD·화면</text><path d="M130,266 L102,266" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-map-a)"/><text x="116" y="300" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">Fetch</text><path d="M240,266 L212,266" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-map-a)"/><text x="226" y="300" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">적재</text></svg></div>

| 과목 | 지도에서 맡는 자리 | 대표 항목 |
|---|---|---|
| 프로그래밍 | 맨 위 출발점. 코드 → 컴파일 → 실행 파일 | 컴파일러, 실행 파일 |
| 자료구조·알고리즘 | 프로그래밍 안의 도구. 데이터를 어떻게 배치하고 어떤 절차로 답을 낼지 | 배열·스택·큐·트리, 정렬·탐색 |
| 운영체제 | 실행 파일을 프로세스로 만들고 자원을 나눠 준다 | 프로세스/스레드, 메모리 할당, 파일, 네트워크 |
| 컴퓨터 구조 | 실제로 계산하고 기억하는 하드웨어 | CPU(연산), 메모리(기억), 입출력장치 |

핵심 흐름은 한 줄이다. **코드 → 컴파일 → 실행 파일 → OS가 프로세스로 만들어 메모리 할당 → CPU가 명령 실행.**

### 변수 하나를 세 층에서 보기

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="int a = 10; a = a + 5;를 실행하면 컴파일러가 이름 a를 주소 1000으로 바꾸고, RAM의 1000~1003 네 칸에 a가 있다. CPU가 load로 10을 가져와 5를 더하고 store로 15를 다시 쓴다. 운영체제는 이름 a를 모른다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>int a = 10; a = a + 5;를 실행하면 컴파일러가 이름 a를 주소 1000으로 바꾸고, RAM의 1000~1003 네 칸에 a가 있다. CPU가 load로 10을 가져와 5를 더하고 store로 15를 다시 쓴다. 운영체제는 이름 a를 모른다</title><defs><marker id="fig-var-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-var-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="10" y="8" width="320" height="100" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="16" y="34" width="150" height="44" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="91.0" y="48.5" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">int a = 10;</text><text x="91.0" y="63.5" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">a = a + 5;</text><rect x="184" y="34" width="140" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="254.0" y="49.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">컴파일러</text><text x="254.0" y="63.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">이름 a → 주소 1000</text><path d="M91,78 L91,156" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-var-a)"/><text x="97" y="120" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">실행</text><rect x="10" y="130" width="320" height="162" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="145" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M26,164 A65.0,6 0 0 0 156,164 V210 A65.0,6 0 0 1 26,210 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="91.0" cy="164" rx="65.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="91.0" y="183.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM 1000~1003</text><text x="91.0" y="197.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">a (int라서 4칸)</text><rect x="204" y="162" width="100" height="50" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="254.0" y="179.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text><text x="254.0" y="194.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">10 + 5 = 15</text><path d="M156,178 L202,178" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-var-a)"/><text x="179" y="168" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">load</text><path d="M204,200 L158,200" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-var-a)"/><text x="181" y="211" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">store</text><text x="170" y="248" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">칸 수는 값이 아니라 자료형이 정한다</text><text x="170" y="266" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">OS는 이름 a를 모르고, 프로세스에 통째로 준다</text></svg></div>

- **프로그래밍**: 이름과 값을 갖고 바뀔 수 있는 것. 자료형도 함께 정해진다.
- **컴퓨터 구조**: 메모리는 바이트마다 주소가 붙은 칸이다. 변수는 어떤 주소에서 시작하는 몇 바이트 공간이고, **칸 수는 자료형이 정한다**(int는 보통 4바이트). CPU는 레지스터로 load → 연산 → store 한다.
- **운영체제**: 변수 단위가 아니라 **프로세스 단위로** 메모리를 통째로 준다. 변수 이름은 모른다. 이름은 컴파일 때 위치로 바뀐다.

(보충) "이름이 주소로 바뀐다"는 단순화한 말이다. 지역 변수는 고정 주소가 아니라 스택 프레임 기준의 상대 위치가 되고, 전역 변수의 실제 주소는 링크·로드 때 정해진다. 이건 다음 단계(C)에서 다룬다.

### 캐시는 하드웨어인가, 운영체제인가

둘 다 있다. 어떤 캐시냐에 따라 답이 다르다.

| | 위치 | 하는 일 | 관리 |
|---|---|---|---|
| CPU 캐시(L1~L3) | CPU 안 | RAM에 가는 시간을 줄인다 | 하드웨어 |
| 페이지 캐시 | RAM 안 | 디스크(SSD) 읽기를 줄인다 | 운영체제 |

공통 원리는 "느린 곳의 데이터를 빠른 곳에 복사해 둔다"이다. 이건 [02강](/blog/cs-map-02-memory-hierarchy/)에서 더 자세히 나온다.

## 직접 풀어 본 문제

### 1. 흐름 추적 (시험 2번, 20/20)

`short`는 2바이트, `b`는 주소 2000번부터 배정된다고 할 때 `short b = 3; b = b * 2;`

- 차지하는 칸: 2000~2001, 2칸. 값 3이 작아서가 아니라 `short`라서 2칸이다.
- `b = b * 2;`의 CPU 동작: load(메모리 → 레지스터) → mul → store(레지스터 → 메모리)
- 실행 파일에 이름 `b`가 남는가: 남지 않는다. 위치만 남는다.

### 2. 주소 계산 (시험 5번)

주소 3000번부터 빈틈없이 `char c`(1B), `short s`(2B), `int n`(4B)를 놓으면 `c`는 3000, `s`는 3001~3002, `n`은 3003~3006, 모두 7바이트다. `char`에 300을 넣을 수 없는 이유는 1바이트가 2⁸ = 256가지라서 부호 없이 0~255까지만 담기 때문이다.

### 3. 내가 쓰는 프로그램을 지도에 올리기

크롬을 올려 보면 이렇다.

- **프로그래밍**: HTML을 화면에 그리는 렌더링 엔진
- **자료구조**: 뒤로 가기 기록은 스택, 탭 목록은 배열이나 리스트
- **운영체제**: 크롬 프로세스에 메모리 할당, 파일 저장, 네트워크(소켓)
- **컴퓨터 구조**: 네트워크 카드, RAM, CPU, SSD

## 내가 헷갈렸던 것

- **네 과목 이름**: 처음엔 자료구조를 빼먹고, 두 번째엔 자료구조와 알고리즘을 둘로 나누고 프로그래밍을 뺐다. 힌트를 받고 세 번째에 맞혔다. 시험에서는 힌트 없이 맞혔다.
- **변수 크기는 값이 정한다고 생각했다**: 10이 작으니 1칸이라고 했다. 칸 수는 자료형이 정한다. int면 4칸이다. 시험에서 `short`로 바꿔 나왔을 때는 맞혔다.
- **OS가 변수에게 공간을 준다고 생각했다**: 시험에서도 "OS가 자료형을 보고 할당한다"고 썼다(15점 중 7점). 정리하면 이렇다. 컴파일러는 자료형으로 칸 수와 위치를 정하고, OS는 프로세스에 메모리를 통째로 주고, 하드웨어는 주소 붙은 칸에서 load → 연산 → store 한다.
- **OS 캐시를 스케줄링으로 봤다**: "프로세스를 재우고 깨우는 걸 관리하면서 쓴다"고 답했다. OS 캐시는 페이지 캐시이고, 하는 일은 파일 읽기를 빠르게 하는 것이다.
- **서버의 일을 앱 안의 일로 봤다**: 카카오톡과 크롬을 지도에 올릴 때 B+트리 검색 색인을 앱 안에 넣었다. 그건 서버 쪽 DB나 검색 서비스의 일이다. 클라이언트와 서버를 구분하는 게 아직 약점이다.
- **비유로만 답하는 습관**: 네 과목의 역할을 "뼈대, 근육, 뇌, 전신"으로 썼다(8점 중 4점). 비유 뒤에 대표 항목 2~3개를 같이 쓰기로 했다.

## 정리 3줄

1. 네 과목은 따로가 아니라 한 시스템이다. 코드 → 컴파일 → 실행 파일 → OS가 프로세스로 만들고 메모리 할당 → CPU가 실행.
2. 변수의 칸 수는 자료형이 정하고(컴파일러), 메모리는 프로세스 단위로 받으며(OS), 계산은 load → 연산 → store로 한다(하드웨어).
3. 캐시는 CPU 캐시(하드웨어)와 페이지 캐시(OS) 두 가지가 있고, 둘 다 느린 곳의 데이터를 빠른 곳에 복사해 두는 장치다.

## 출처

- 널널한 개발자 TV, YouTube 「넓고 얕게 배우는 컴퓨터 구조, 자료구조와 알고리즘, 프로그래밍, 운영체제」 01강: [영상](https://www.youtube.com/watch?v=ucBfQGpNjPo&list=PLXvgR_grOs1BQCziQ_MpM877BdBxwbMzA)
- 학교 수업 자료 「소프트프로젝트 1. 정보의 표현과 컴퓨터 하드웨어」 (공개 링크 없음)
