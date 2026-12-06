---
title: CS 전체 지도 02강: 부품 스펙에서 메모리 계층까지
category: IT 공부
date: 2026-12-06
summary: 내 노트북 사양표를 직접 읽고, SSD에서 CPU까지 데이터가 올라가는 길, 캐시 미스와 페이지 폴트, 1TB가 931GB로 보이는 이유, 스왑과 지역성을 정리했다. 시험은 세 번 다 80점을 못 넘었다.
---
## 들어가며

[01강](/blog/cs-map-01-big-picture/)에서 그린 지도의 맨 아래, 컴퓨터 구조 칸을 채우는 강의다. 강의는 부품 쇼핑몰(다나와)의 부품 분류가 곧 컴퓨터 구조의 목차라는 이야기로 시작한다.

- **범위**: 같은 재생목록 02강 「다나와를 아시나요」
- **공부 방식**: 영상을 끝까지 보고 튜터와 문답으로 정리했다. 내 노트북 사양을 직접 확인하는 실습을 했고, 시험에서 떨어진 뒤 보완 수업을 두 번 받았다.
- **시험**: 11월 17~18일 세 번 봤고 75점, 75점, 72점으로 모두 80점 기준에 못 미쳤다. 흐름 추적 문항은 18/25 → 28/30 → 30/30으로 올라 만점이 됐다. 11월 20일 기록 기준으로 지역성과 블록·페이지 크기만 다시 보는 부분 재시험을 앞두고 있다.
- 강의 밖에서 덧붙인 내용은 (보충)으로 표시했다. 그림의 색 규칙은 01강과 같고, 빨강은 문제가 생긴 곳이다.

## 핵심

### 스펙표 읽기: 내 노트북

작업 관리자와 설정 화면에서 직접 확인한 값이다.

| 항목 | 내 PC 값 | 뜻 |
|---|---|---|
| CPU | Intel Core i7-1165G7 | |
| 클럭 | 2.80GHz | 1초에 28억(2.8×10⁹) 번 박자 |
| 코어 / 논리 프로세서 | 4 / 8 | 코어 하나에 스레드 2개(하이퍼스레딩) |
| 캐시 | L1 320KB · L2 5MB · L3 12MB | CPU 안의 고속 메모리 |
| RAM | 16GB (15.7GB 사용 가능) | 실행 중인 프로그램이 올라가는 작업 공간 |
| 저장장치 | NVMe SSD 477GB | 꺼져도 남는 창고. 여기서 RAM으로 읽어 온다 |

- 하이퍼스레딩은 코어가 쉬는 틈을 쓰는 방식이라 성능이 2배가 되지는 않는다. OS는 CPU를 논리 프로세서 8개로 보고 스레드를 나눠 놓는다.
- (보충) L1 320KB는 코어당 80KB × 4, L2 5MB는 코어당 1.25MB × 4이고, L3 12MB는 코어들이 함께 쓴다.
- 메인보드는 부품을 잇는 도로망(버스)이다. 01강 지도의 ↔ 화살표 그 자체다.

### 데이터가 CPU까지 올라가는 길

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 384" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="CPU가 찾는 데이터는 L1, L2, L3, RAM, SSD 순서로 내려가며 찾는다. 캐시에 없으면 캐시 미스로 하드웨어가 64바이트 블록 단위로 가져오고, RAM에 없으면 페이지 폴트로 운영체제가 4KB 페이지 단위로 SSD에서 가져온다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>CPU가 찾는 데이터는 L1, L2, L3, RAM, SSD 순서로 내려가며 찾는다. 캐시에 없으면 캐시 미스로 하드웨어가 64바이트 블록 단위로 가져오고, RAM에 없으면 페이지 폴트로 운영체제가 4KB 페이지 단위로 SSD에서 가져온다</title><defs><marker id="fig-mem-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker><marker id="fig-mem-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#D64545"/></marker></defs><rect x="10" y="8" width="320" height="368" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층 (위로 갈수록 빠르고 작다)</text><rect x="30" y="30" width="110" height="32" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="85.0" y="46.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text><path d="M30,88 A55.0,6 0 0 0 140,88 V114 A55.0,6 0 0 1 30,114 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="88" rx="55.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="104.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">L1</text><path d="M85,82 L85,64" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="148" y="103" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">320KB</text><path d="M30,140 A55.0,6 0 0 0 140,140 V166 A55.0,6 0 0 1 30,166 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="140" rx="55.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="156.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">L2</text><path d="M85,134 L85,122" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="148" y="155" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">5MB</text><path d="M30,192 A55.0,6 0 0 0 140,192 V218 A55.0,6 0 0 1 30,218 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="192" rx="55.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="208.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">L3</text><path d="M85,186 L85,174" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="148" y="207" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">12MB</text><path d="M30,244 A55.0,6 0 0 0 140,244 V270 A55.0,6 0 0 1 30,270 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="244" rx="55.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="260.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><path d="M85,238 L85,226" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="148" y="259" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">16GB</text><path d="M30,316 A55.0,6 0 0 0 140,316 V342 A55.0,6 0 0 1 30,342 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="85.0" cy="316" rx="55.0" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="85.0" y="332.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD</text><path d="M85,310 L85,278" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="148" y="331" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">477GB</text><text x="148" y="46" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">내 PC 값</text><path d="M214,88 L222,88 L222,270 L214,270" fill="none" stroke="currentColor" stroke-opacity="0.6"/><text x="228" y="160" font-size="10" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">없으면 캐시 미스</text><text x="228" y="176" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">처리: 하드웨어</text><text x="228" y="192" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">단위: 블록 64B</text><path d="M214,276 L222,276 L222,342 L214,342" fill="none" stroke="#D64545"/><text x="228" y="290" font-size="10" font-weight="700" fill="#D64545" text-anchor="start" dominant-baseline="central">RAM에 없으면</text><text x="228" y="305" font-size="10" font-weight="700" fill="#D64545" text-anchor="start" dominant-baseline="central">페이지 폴트</text><text x="228" y="320" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">처리: 운영체제</text><text x="228" y="335" font-size="10" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">단위: 페이지 4KB</text></svg></div>

| 찾는 곳에 없을 때 | 이름 | 다음에 찾는 곳 | 처리 | 옮기는 단위 |
|---|---|---|---|---|
| L1, L2, L3 | 캐시 미스 | 한 층 아래 | 하드웨어 | 블록(캐시 라인), 보통 64B |
| RAM | 페이지 폴트 | SSD | 운영체제 | 페이지, 보통 4KB |

- 찾는 곳에 있으면 **캐시 히트**다. "캐시 폴트"라는 말은 없다.
- 페이지 1개는 블록 64개 분량이다(4096 ÷ 64).
- 페이지 폴트를 OS가 맡는 이유: SSD의 어디에 있는지, RAM의 어느 자리에 넣을지, 무엇을 내보낼지 **판단**이 필요한 일이기 때문이다. SSD가 RAM보다 훨씬 느려서 소프트웨어로 처리하는 시간도 감당할 수 있다. 캐시 미스는 나노초 단위라 회로가 자동으로 처리한다.
- 대략적인 거리감(노트에 적힌 일반적인 값, 직접 재지 않음): L1 약 1ns, RAM 약 100ns, NVMe SSD 수십~100μs.

### 왜 캐시를 한 층으로 크게 만들지 않나

1. **빠를수록 비싸다.** 그래서 크게 만들기 어렵다.
2. **크면 느려진다.** 커질수록 찾는 시간과 신호가 오가는 거리가 늘어난다. 16GB짜리 L1은 L1 속도를 낼 수 없다.
3. **지역성 덕분에 작아도 된다.** 프로그램은 방금 쓴 것과 그 근처를 곧 다시 쓰는 경향이 있다. 그래서 작은 L1에도 대부분 히트한다.

### 지역성은 프로그램의 경향이다

- **시간 지역성**: 방금 쓴 데이터를 곧 다시 쓰는 경향
- **공간 지역성**: 방금 쓴 데이터의 근처 주소를 곧 쓰는 경향
- **인과**: 지역성(원인) → 그래서 작은 캐시에도 히트가 많다 → 그래서 작고 비싼 층과 크고 싼 층으로 나눈 계층이 효과적이다(결과). 계층이 있어서 지역성이 생기는 게 아니다.

```py
total = 0
scores = [90, 85, 77, 64, 100]
for i in range(len(scores)):
    total += scores[i]   # total, i: 시간 지역성 / scores[0], [1], [2]…: 공간 지역성
print(total)
```

### 1TB가 931GB로 보이는 이유

제조사는 1GB를 10⁹바이트로, Windows는 2³⁰바이트로 센다. 용량이 사라진 게 아니라 세는 단위가 다를 뿐이다. (보충: Windows가 쓰는 쪽의 정확한 이름은 GiB다.)

- 일반식: 표시 GB = 바이트 수 ÷ 2³⁰, 표시 TB = 바이트 수 ÷ 2⁴⁰
- 나눈 값과 단위가 맞는지 확인한다. ÷ 2³⁰이면 결과는 GB다.

### RAM이 모자라면: 스왑

PC의 OS는 프로그램을 바로 끄지 않는다. 덜 쓰는 **페이지**를 SSD의 페이지 파일로 내보내고(스왑), 다시 필요해지면 페이지 폴트가 나서 SSD에서 다시 읽어 온다. 이게 자주 반복되면 PC 전체가 느려진다(스래싱). (보충: 휴대폰 OS는 메모리가 부족하면 백그라운드 앱을 끄기도 한다.)

내 PC의 작업 관리자에서 확인한 "커밋됨" 한도는 26.2GB였다. RAM 15.7GB보다 큰 이유는 페이지 파일(약 10.5GB)까지 합친 값이기 때문이다.

## 예제

모두 직접 실행해 출력을 확인했다.

### 1. 표시 용량 계산 (Python)

```py
for label, b in (("512GB", 512e9), ("1TB", 1e12), ("256GB", 256e9)):
    print(label, "→", round(b / 2**30, 1), "GB 로 표시")
# 512GB → 476.8 GB 로 표시   ← 내 노트북 SSD가 477GB로 보이는 이유
# 1TB → 931.3 GB 로 표시
# 256GB → 238.4 GB 로 표시
```

### 2. 공간 지역성을 시간으로 재 보기 (C)

같은 4096×4096 `int` 배열(64MB)을 두 가지 순서로 더했다. 가로 순서는 이웃한 칸을 차례로 읽고, 세로 순서는 한 번에 16KB씩 건너뛰며 읽는다. 더하는 칸과 횟수는 같다.

```c
for (i = 0; i < N; i++) for (j = 0; j < N; j++) s += a[i][j];  // 가로
for (j = 0; j < N; j++) for (i = 0; i < N; i++) s += a[i][j];  // 세로
```

| 회차 | 가로 | 세로 | 차이 |
|---|---|---|---|
| 1 | 0.012초 | 0.144초 | 12.2배 |
| 2 | 0.009초 | 0.140초 | 15.3배 |
| 3 | 0.009초 | 0.143초 | 16.7배 |

가로는 한 번 가져온 64B 블록 안의 이웃 칸을 계속 쓰니 히트가 많고, 세로는 매번 다른 블록을 가져와야 해서 캐시 미스가 많다. 결과 합은 둘 다 16,777,216으로 같다. (측정 조건: 내 노트북이 아니라 클라우드 리눅스 2코어, gcc -O1. 배수는 기계마다 다르다.)

## 내가 헷갈렸던 것

- **용량과 속도**: "SSD 용량이 크면 프로그램이 빨리 켜진다"고 답했다. 켜지는 속도는 읽기 속도(MB/s, 1초에 읽어 오는 양)가 정하고, 용량(GB, 담을 수 있는 양)은 상관이 없다. 시험에서 SSD를 고르는 건 맞혔는데 GB의 뜻을 쓰라는 칸에 숫자를 적어 점수를 잃었다.
- **"캐시 폴트"**: 1회차 시험에서 캐시 미스를 이렇게 썼고, RAM에서 L1으로 바로 건너뛰어 L3·L2를 빠뜨렸다. 2회차부터 경로와 용어를 다 맞혔다.
- **스왑 단위**: 처음엔 프로세스 통째로, 2회차엔 블록으로 답했다. 3회차에서 처음으로 **페이지**라고 맞혔다. 그런데 크기는 블록을 KB, 페이지를 MB로 써서 또 틀렸다. 블록 64B, 페이지 4KB다.
- **지역성의 인과**: "캐시가 3계층이라서 지역성이 생긴다"고 썼다. 2회차에 바로잡았는데 3회차에 다시 같은 실수를 했다. 공간 지역성을 "캐시가 주변까지 가져오는 것"이라고 정의한 것도 틀렸다. 그건 캐시의 동작이고, 지역성은 프로그램의 경향이다. 지금 가장 오래 남은 약점이다.
- **2³⁰은 10⁹의 근사치가 아니다**: 두 쪽이 1GB를 다르게 정의할 뿐이다. 계산식은 처음에 못 세웠다가 힌트 한 번 뒤로는 스스로 세운다. 다만 시험에서 일반식을 쓰라는 칸을 두 번 연속 비워 두었다.
- **하위 질문 빠뜨리기**: 2회차에서 이것만으로 약 12점을 잃었다. 개념보다 답안 쓰는 습관 문제라서, 제출 전에 ①②③에 모두 답했는지 3초 확인하는 체크리스트를 만들었다.

## 정리 3줄

1. 데이터는 SSD → RAM → L3 → L2 → L1 → CPU로 올라온다. 캐시에 없으면 캐시 미스(하드웨어, 64B 블록), RAM에 없으면 페이지 폴트(운영체제, 4KB 페이지)다.
2. 캐시를 계층으로 나누는 건 빠를수록 비싸고 크면 느려지기 때문이고, 그래도 잘 돌아가는 건 프로그램에 지역성이 있기 때문이다.
3. 1TB가 931GB로 보이는 건 10⁹와 2³⁰의 정의 차이이고, RAM이 모자라면 OS는 페이지를 SSD로 내보낸다.

## 출처

- 널널한 개발자 TV, YouTube 「넓고 얕게 배우는 컴퓨터 구조, 자료구조와 알고리즘, 프로그래밍, 운영체제」 02강: [영상](https://www.youtube.com/watch?v=VVRuky6knzc&list=PLXvgR_grOs1BQCziQ_MpM877BdBxwbMzA)
- 학교 수업 자료 「소프트프로젝트 1. 정보의 표현과 컴퓨터 하드웨어」 (공개 링크 없음)
