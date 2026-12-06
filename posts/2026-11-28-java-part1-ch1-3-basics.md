---
title: 자바 스터디 Part1 1~3장: 코드를 치기 전에 알아야 할 것들
category: IT 공부
date: 2026-11-28
summary: 경로와 PATH, CPU와 RAM, 연산, 학습 순서, 바이트코드와 JVM. 1.1·1.2·1.3·1.4, 2.1·2.2·2.3, 3.1을 공부하고 재시험 75%로 통과한 기록.
---
## 들어가며

「독하게 시작하는 Java」 Part1을 공부하고 있다. 이 글은 1장, 2장, 그리고 3장 첫 회차까지 정리한 것이다. 아직 `public static void main`도 제대로 안 쳐 본 단계인데, 그 앞에 깔린 이야기가 생각보다 많았다.

- **범위**: 1.1·1.2·1.3·1.4, 2.1·2.2·2.3, 3.1 (3.2·3.3은 보류)
- **영상을 보지 못한 회차**: 1.4, 2.3, 3.1은 영상을 보지 않고 튜터와 회차 주제를 놓고 공부했다. 1.1도 "영상 먼저" 방식을 시작하기 전에 주제 기준으로 했다.
- **시험**: 11월 24일 첫 시험 60%로 떨어졌고, 같은 날 재시험에서 75%로 통과했다.
- 이 글은 강의 영상을 옮긴 게 아니라 내 스터디 노트, 약점 노트, 시험 기록으로 썼다. 강의 밖에서 덧붙인 내용은 (보충)으로 표시했다.
- 그림은 위쪽이 SW 층(코드, 번역, 실행기), 아래쪽이 HW 층(SSD, RAM, CPU)이다. 노랑은 입력, 파랑은 처리, 초록 원통은 저장이다.

## 회차별 핵심

### 1.1 학습준비에 대해 가정하는 것들

강의가 전제하는 출발선은 프로그램 설치, 파일과 폴더, 경로, 확장자, 타자 정도다. 여기서 중요한 건 관점이다. 사용자는 "실행된다"에서 멈추고, 개발자는 "무슨 일이 일어나서 실행되나"를 궁금해한다.

빨간 오류 메시지는 실패가 아니라 단서다. 개발자의 순서는 이렇다.

1. 오류 메시지를 읽는다: 종류, 위치(파일과 줄), 원인
2. 그 위치로 간다
3. 코드를 확인한다

코드부터 들여다보기 전에 메시지를 먼저 읽는 게 핵심이었다.

### 1.2 Windows OS 사용에 관한 정리

Java는 OS 위에서 파일을 읽고 실행되는 프로그램이다. 그래서 경로, 확장자, 실행 파일 같은 OS 기본을 알아야 Java가 어떻게 도는지 보인다.

- **절대 경로**는 루트부터 전부 쓴다: `C:\study\java\test.txt`
- **상대 경로**는 지금 있는 폴더가 기준이다. `.`은 현재 폴더, `..`은 한 단계 위. 그래서 어디서 실행하느냐에 따라 결과가 달라진다.
- `cd`는 폴더 이동, `dir`은 현재 폴더 **안의 목록**(한 단계만), `where java`는 PATH에서 `java.exe` 위치 찾기
- **PATH**는 명령을 입력했을 때 OS가 **실행 파일을 찾으러 가는 폴더 목록**이다.

`javac`를 입력하면 이렇게 찾는다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 344" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="javac를 입력하면 현재 폴더, 그다음 PATH에 적힌 폴더를 앞에서부터 열어 javac.exe를 찾고, 디스크의 JDK bin 폴더에서 찾은 파일을 RAM에 올려 CPU가 실행한다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>javac를 입력하면 현재 폴더, 그다음 PATH에 적힌 폴더를 앞에서부터 열어 javac.exe를 찾고, 디스크의 JDK bin 폴더에서 찾은 파일을 RAM에 올려 CPU가 실행한다</title><defs><marker id="fig-path-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="210" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="90" y="32" width="160" height="32" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="170" y="48.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">javac Hello.java</text><path d="M170,64 L170,84" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-path-a)"/><rect x="90" y="86" width="160" height="32" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="102.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">① 현재 폴더</text><path d="M170,118 L170,138" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-path-a)"/><text x="178" y="128" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">없으면</text><rect x="90" y="140" width="160" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="152.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">② PATH의 폴더를</text><text x="170" y="167.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">앞에서부터 열어 봄</text><text x="176" y="202" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">끝까지 없으면 '명령이 아닙니다' 오류</text><path d="M90,160 L60,160 L60,266" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-path-a)"/><text x="66" y="231" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">처음 찾은 것을 실행</text><rect x="10" y="244" width="320" height="92" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="259" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M22,274 A54,6 0 0 0 130,274 V316 A54,6 0 0 1 22,316 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="76" cy="274" rx="54" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="76" y="291.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD</text><text x="76" y="305.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">bin\javac.exe</text><path d="M130,295 L166,295" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-path-a)"/><text x="149" y="286" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">적재</text><path d="M168,274 A32,6 0 0 0 232,274 V316 A32,6 0 0 1 168,316 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="200" cy="274" rx="32" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="200" y="298.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><path d="M232,295 L268,295" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-path-a)"/><text x="251" y="286" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">Fetch</text><rect x="270" y="275" width="56" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="298" y="295.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text></svg></div>

그래서 JDK를 깔고 PATH에 등록하는 건 `javac.exe` 파일이 아니라 그 파일이 들어 있는 **JDK의 `bin` 폴더**다. 등록한 뒤에는 cmd를 새로 열어야 바뀐 PATH가 적용된다.

### 1.3 컴퓨터 구조에 대한 상식

데이터가 어디에 있고 어떻게 접근되는지 알아야 나중에 JVM의 메모리 구조가 이해된다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 372" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="프로그램 파일은 SSD에 있고, 실행하면 OS가 RAM에 올리며, CPU는 캐시를 거쳐 RAM 주소로 값을 읽어 계산한다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>프로그램 파일은 SSD에 있고, 실행하면 OS가 RAM에 올리며, CPU는 캐시를 거쳐 RAM 주소로 값을 읽어 계산한다</title><defs><marker id="fig-mem-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="66" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="29" y="30" width="120" height="32" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="89" y="46.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">프로그램 파일</text><text x="166" y="46" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">실행하면 RAM에 올라가</text><text x="166" y="61" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">프로세스가 된다</text><path d="M89,62 L89,118" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="95" y="88" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">파일로 저장</text><rect x="10" y="96" width="320" height="268" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="111" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M29,126 A60,6 0 0 0 149,126 V164 A60,6 0 0 1 29,164 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="89" cy="126" rx="60" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="89" y="148.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD</text><text x="166" y="145" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">느림 · 큼 · 전원 꺼도 남음</text><path d="M89,170 L89,198" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="95" y="184" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">OS가 적재</text><path d="M29,206 A60,6 0 0 0 149,206 V244 A60,6 0 0 1 29,244 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="89" cy="206" rx="60" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="89" y="228.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><text x="166" y="218" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">빠름 · 주소로 접근</text><text x="166" y="233" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">전원 끄면 사라짐</text><path d="M89,250 L89,276" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><text x="95" y="263" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">주소로 읽기</text><rect x="29" y="278" width="120" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="89" y="293.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">캐시 (보충)</text><text x="166" y="293" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">더 빠름 · 더 작음</text><path d="M89,308 L89,322" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-mem-a)"/><rect x="29" y="324" width="120" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="89" y="339.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU 레지스터</text><text x="166" y="339" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">계산 · 실행</text></svg></div>

- CPU는 RAM 주소로만 직접 접근할 수 있다. SSD에 있는 데이터는 OS가 RAM에 올려 줘야 한다. **(보충)**
- RAM을 거치는 이유는 **속도**, SSD가 필요한 이유는 **용량과 전원을 꺼도 남는다는 것**이다.
- 비유하면 CPU는 요리사, RAM은 조리대, SSD는 창고다.
- RAM은 주소가 붙은 칸들이다. **접근**은 주소로 찾아가 읽고 쓰는 것, **참조**는 값이 있는 위치를 가리키는 것이다.

### 1.4 실행의 다른 이름 '연산' (영상 미시청)

실행은 연산의 반복이다. CPU는 명령 하나를 처리할 때 네 단계를 돈다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 330" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="x = x + 1 한 줄은 바이트코드 명령 네 개가 되고, 명령 하나마다 CPU가 Fetch, Decode, Execute, 저장 네 단계를 반복한다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>x = x + 1 한 줄은 바이트코드 명령 네 개가 되고, 명령 하나마다 CPU가 Fetch, Decode, Execute, 저장 네 단계를 반복한다</title><defs><marker id="fig-cycle-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="110" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="22" y="40" width="110" height="34" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="77" y="57.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">x = x + 1;</text><path d="M132,57 L172,57" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><text x="152" y="47" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">javac</text><rect x="174" y="32" width="146" height="50" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="247" y="43.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">바이트코드 명령 4개</text><text x="247" y="57.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">iload · iconst</text><text x="247" y="71.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">iadd · istore</text><path d="M190,82 L190,162" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><text x="196" y="128" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">명령 하나씩</text><rect x="10" y="140" width="320" height="182" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="155" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층 (단순화)</text><path d="M22,192 A40,6 0 0 0 102,192 V240 A40,6 0 0 1 22,240 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="62" cy="192" rx="40" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="62" y="212.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><text x="62" y="226.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">명령 · x 값</text><rect x="126" y="164" width="92" height="42" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="172" y="178.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">① Fetch</text><text x="172" y="192.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">명령 가져오기</text><rect x="232" y="164" width="92" height="42" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="278" y="178.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">② Decode</text><text x="278" y="192.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">명령 해석</text><rect x="232" y="236" width="92" height="42" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="278" y="250.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">③ Execute</text><text x="278" y="264.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">값 읽기 · 계산</text><rect x="126" y="236" width="92" height="42" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="172" y="250.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">④ 저장</text><text x="172" y="264.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">결과 보관</text><path d="M102,196 L124,190" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><path d="M218,185 L230,185" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><path d="M278,206 L278,234" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><path d="M232,257 L220,257" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><path d="M172,236 L172,208" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-cycle-a)"/><text x="170" y="302" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">① → ④ 한 바퀴 = 명령 하나, 명령마다 반복</text></svg></div>

- **Fetch**는 RAM에서 **명령**을 가져오는 단계다. 변수 값을 읽는 건 Fetch가 아니라 Execute 안에서 일어난다.
- **Decode**는 가져온 명령이 무엇인지 해석하는 단계다.
- `a + b`에서 `+`는 연산자, `a`와 `b`는 피연산자다. 산술 연산의 결과는 숫자, 비교·논리 연산의 결과는 `true`/`false`다.
- `x = x + 1`은 오른쪽을 먼저 계산하고 그 값을 x에 다시 저장한다.
- 자료형에 따라 결과가 다르다. `10 / 3`은 3, `10.0 / 3`은 3.333…

### 2.1 제대로 달리는 학습순서

Part1이 전체 학습 로드맵에서 어디쯤인지 알려 주는 회차다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="학습 로드맵 다섯 단계: 절차적 프로그래밍, 자료구조와 OOP, 시스템 프로그래밍과 I/O, 웹 인프라 기술, 프레임워크. Part1은 첫 단계이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>학습 로드맵 다섯 단계: 절차적 프로그래밍, 자료구조와 OOP, 시스템 프로그래밍과 I/O, 웹 인프라 기술, 프레임워크. Part1은 첫 단계이다</title><defs><marker id="fig-road-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="264" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층 (학습 순서)</text><rect x="70" y="32" width="200" height="34" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="170" y="49.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">① 절차적 프로그래밍 (Part1)</text><path d="M170,66 L170,80" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-road-a)"/><rect x="70" y="82" width="200" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="99.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">② 자료구조 · OOP</text><path d="M170,116 L170,130" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-road-a)"/><rect x="70" y="132" width="200" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="149.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">③ 시스템 프로그래밍 · I/O</text><path d="M170,166 L170,180" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-road-a)"/><rect x="70" y="182" width="200" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="199.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">④ 웹 인프라 기술</text><path d="M170,216 L170,230" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-road-a)"/><rect x="70" y="232" width="200" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="249.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">⑤ 프레임워크</text><text x="170" y="288" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">HW 층: 해당 없음 (공부 순서 이야기)</text></svg></div>

각 단계가 앞 단계를 재료로 쓰기 때문에 건너뛰면 안 된다. 1층 없이 5층을 올릴 수는 없다. **(보충 비유)**

피해야 할 공부법은 **따라 치기**다. 강의 코드를 그대로 따라 치면 "틀린 그림 찾기"에서 끝난다. 대신 이 순서로 간다.

1. 문제를 정의한다
2. 풀이를 글로 쓴다
3. 변수(바뀌는 것), 상수(고정된 것), 경우의 수(상황별 분기)를 찾는다
4. 코드로 옮긴다

### 2.2 현실적인 이야기, 취업

회사가 신입에게 보는 건 결국 "함께 일하고 싶은 동료인가"다. 남의 코드를 읽는 능력, 코드 리뷰 능력, 자유로운 의사소통. 기간은 짧게 잡아도 1년이고, 기본기에 최소 6개월 이상은 써야 한다.

좋은 리뷰 댓글은 문제, 근거, 제안이 들어 있고 사람이 아니라 코드에 대해 말한다. **(보충)** 아래 예제에서 직접 해 봤다.

### 2.3 개발자의 기본기 (영상 미시청)

기본기는 **잘 변하지 않는 지식**이다. 컴퓨터 구조, OS, 메모리, 자료구조·알고리즘, 네트워크, I/O. 반대로 프레임워크, 라이브러리, 도구 사용법은 잘 변한다. 원리를 알면 새 기술도 빨리 익힌다(운전 원리를 알면 처음 타는 차도 금방 모는 것처럼).

기본기가 있는지 보는 방법 하나는 **이상한 결과를 원리로 설명할 수 있느냐**다. 대표적인 게 정수 오버플로다(예제 1).

HW 층과 직접 닿는 개념은 예제의 오버플로 하나라서 따로 그림은 그리지 않았다.

### 3.1 고급어와 저급어 그리고 JVM (영상 미시청)

저급어와 고급어는 좋고 나쁨이 아니라 추상화 수준의 차이다.

| 구분 | 예 | 특징 |
|---|---|---|
| 기계어 | `10110000 01100001` | CPU가 직접 실행 |
| 어셈블리어 | `MOV AL, 61h` | 기계어와 1:1, CPU 종류에 묶임 |
| 고급어 | `int c = a + b;` | 사람 말에 가까움, 번역이 필요 |

기계어는 CPU 명령어 체계(x86-64, ARM)와 OS의 실행 파일 형식(Windows PE, 리눅스 ELF, macOS Mach-O)마다 다르다. 그래서 C는 플랫폼마다 다시 컴파일한다. Java는 다르게 푼다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 380" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="Hello.java를 javac가 한 번 컴파일해 바이트코드 Hello.class를 만들고, Windows x86용 JVM과 macOS ARM용 JVM이 각자 자기 CPU의 기계어로 바꿔 실행한다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>Hello.java를 javac가 한 번 컴파일해 바이트코드 Hello.class를 만들고, Windows x86용 JVM과 macOS ARM용 JVM이 각자 자기 CPU의 기계어로 바꿔 실행한다</title><defs><marker id="fig-jvm-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="254" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="110" y="30" width="120" height="30" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="170" y="45.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">Hello.java</text><path d="M170,60 L170,82" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jvm-a)"/><rect x="110" y="84" width="120" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="99.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">javac</text><text x="236" y="99" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">컴파일 (한 번)</text><path d="M170,114 L170,134" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jvm-a)"/><path d="M110,142 A60,6 0 0 0 230,142 V176 A60,6 0 0 1 110,176 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="170" cy="142" rx="60" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="170" y="155.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">Hello.class</text><text x="170" y="169.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">바이트코드</text><path d="M140,182 L87,212" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jvm-a)"/><path d="M200,182 L253,212" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jvm-a)"/><rect x="22" y="214" width="130" height="36" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="87" y="225.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">Windows x86용</text><text x="87" y="239.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">JVM</text><rect x="188" y="214" width="130" height="36" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="253" y="225.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">macOS ARM용</text><text x="253" y="239.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">JVM</text><path d="M87,250 L87,306" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jvm-a)"/><text x="93" y="272" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">x86 기계어로</text><path d="M253,250 L253,306" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jvm-a)"/><text x="259" y="272" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">ARM 기계어로</text><rect x="10" y="284" width="320" height="88" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="299" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><rect x="22" y="308" width="130" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="87" y="325.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">x86 CPU</text><rect x="188" y="308" width="130" height="34" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="253" y="325.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">ARM CPU</text><text x="170" y="358" font-size="10" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">단순화: SSD → RAM 적재는 생략</text></svg></div>

- `javac`가 `.java`를 **바이트코드**(`.class`)로 한 번 컴파일한다. 바이트코드는 특정 CPU용이 아니다.
- **JVM은 OS·CPU마다 따로 있는 프로그램**이다. 각자 자기 기계의 기계어로 바꿔 실행한다. 그래서 `.class`는 한 번만 만들면 된다.
- 대가도 있다. 중간 계층이 하나 더 있어서 시작이 느리고 메모리를 더 쓴다. 이걸 보완하는 게 JIT(3.4), 대신 메모리 관리는 JVM이 해 준다.

## 예제

### 1. int 오버플로 (2.3)

```java
int max = Integer.MAX_VALUE;   // 2147483647
System.out.println(max + 1);   // -2147483648
long big = Integer.MAX_VALUE;
System.out.println(big + 1);   // 2147483648
```

int는 32비트라 범위를 넘으면 에러 없이 가장 작은 값으로 한 바퀴 돈다. 주행 거리계가 999999에서 000000으로 넘어가는 것과 같다. long은 64비트라 같은 덧셈이 정상으로 나온다.

### 2. 연산 결과 예측 (1.4)

```java
int a = 9, b = 4;
System.out.println(a / b);                 // 2
System.out.println(a % b);                 // 1
System.out.println(a / b * b + a % b);     // 9
System.out.println(a > b && a % 2 == 0);   // false
```

마지막 줄은 `9 % 2` → `1` → `1 == 0` → `false`, 그래서 `true && false` → `false`다. `% 2 == 0`은 짝수 판별이다.

### 3. 바이트코드 들여다보기 (3.1)

```java
public class Add {
    public static void main(String[] args) {
        int a = 3; int b = 4; int c = a + b;
        System.out.println(c);
    }
}
```

`javac Add.java`로 컴파일하고 `javap -c Add`로 열어 보면 `main` 부분이 이렇게 나온다.

```
 0: iconst_3
 1: istore_1      // 3 → a
 2: iconst_4
 3: istore_2      // 4 → b
 4: iload_1
 5: iload_2       // a, b 불러오기
 6: iadd          // 정수 더하기
 7: istore_3      // 결과 → c
```

`int c = a + b;` 한 줄이 불러오기 → 연산 → 저장, 명령 네 개가 된다. `i`는 int 전용 명령이라는 뜻이다. 그리고 이 명령 **하나하나가** 1.4의 Fetch → Decode → Execute → 저장을 거친다.

### 4. 경계값 버그 리뷰 (2.2)

```java
int age = 65; int price = 10000;
if (age < 13) price = 5000;
if (age > 65) price = 0;     // 버그
```

규칙은 "65세 이상 무료"인데 `>`는 기준값을 포함하지 않아서 65세가 10,000원을 낸다. 리뷰 댓글로 쓰면 이렇다.

> 규칙상 65세 이상은 무료인데, `age > 65`라서 65세는 10,000원이 나옵니다. `age >= 65`로 바꾸면 어떨까요?

예제 출력은 OpenJDK 21에서 직접 실행해 확인했다.

## 내가 헷갈렸던 것

- **PATH**: 처음엔 PATH가 "명령어들의 모음"이라고 생각했는데, 실제로는 **실행 파일을 찾으러 갈 폴더 목록**이었다. 시험에서도 "`javac.exe`를 등록한다", "현재 파일 → PATH 파일"처럼 폴더를 파일로 쓰는 실수를 여러 번 했다. 등록하는 건 `bin` **폴더**고, 찾는 순서는 현재 폴더 → PATH에 **적힌 순서대로** 앞에서부터다.
- **`dir`과 `cd ..`**: 처음엔 `dir`이 현재 경로를 보여 주는 줄 알았는데, 실제로는 현재 폴더 안의 목록이다. `cd ..`은 딱 한 단계 위로 간다.
- **정수는 boolean이 아니다**: 처음엔 `x % 2`가 1이니까 true라고 생각했는데, Java에서는 정수를 조건으로 쓸 수 없다. `if (x % 2)`는 컴파일 오류다. `== 0`까지 한 단계씩 계산해야 한다.
- **Fetch와 Decode**: 처음엔 네 단계를 "로드, 배치, 연산, 저장"이라고 외웠는데, 실제로는 Fetch가 **명령**을 가져오고 Decode가 그 명령을 **해석**한다. 변수 값 읽기는 Execute 안이다. 바이트코드 순서(`iload`, `iadd`, `istore`)를 CPU 단계로 착각한 적도 있다. 바이트코드 명령은 SW 쪽 단위고, 네 단계는 명령마다 CPU에서 반복된다.
- **javac와 JVM의 역할**: 처음엔 "JVM으로 컴파일한다", "`.class`는 기계어"라고 생각했는데, 실제로는 컴파일은 javac의 일이고 `.class`는 CPU가 바로 못 읽는 바이트코드다. JVM이 그걸 그 기계의 기계어로 바꿔 실행한다. C가 OS마다 안 되는 이유도 "확장자"가 아니라 **실행 파일 형식**이었다.
- **오류 메시지의 '위치'**: 처음엔 위치를 "JDK", "JRE"처럼 도구 이름으로 답했는데, 실제로는 메시지에 적힌 **내 코드의 파일과 줄**(`Calc.java:3`)이다.
- **변수·상수 찾기**: 처음엔 가격 같은 숫자만 상수로 봤는데, 실제로는 "13세 미만", "65세 이상"의 **기준값**도 상수고, 입력값(나이)은 변수다. 문제에 나온 숫자에 전부 밑줄을 긋고 하나씩 분류하는 게 요령이었다.
- **int의 가장 작은 값**: -2147483648을 "음수 중 가장 큰 수"라고 했는데, 가장 작은 값이다. 음수 중 가장 큰 수는 -1이다.

## 정리 3줄

1. PATH는 실행 파일을 찾으러 갈 **폴더 목록**이고, CPU는 RAM에 올라온 명령을 Fetch → Decode → Execute → 저장으로 하나씩 처리한다.
2. `javac`가 한 번 만든 바이트코드를 OS·CPU마다 따로 있는 JVM이 그 기계의 기계어로 바꿔 실행한다.
3. 공부는 따라 치기 대신 문제 정의 → 글로 풀이 → 변수·상수·경우의 수 → 코드 순서로, 로드맵을 건너뛰지 않고 간다.

## 출처

- 인프런 「기초 탄탄! 독하게 시작하는 Java - Part 1 : 절차적 프로그래밍」 (널널한 개발자): [강의 페이지](https://www.inflearn.com/course/취업전략-독하게-시작하는-java-part1)
- 널널한 개발자 TV, YouTube 「독하게 시작하는 Java」 Part 1 재생목록: [재생목록](https://www.youtube.com/playlist?list=PLXvgR_grOs1BLBHGmxtsoVFjYLSsX7oCK)

이 글의 내용은 강의를 듣고 내가 정리한 노트와 시험 기록이다. 강의 내용이 궁금하면 위 링크에서 직접 보는 게 정확하다.
