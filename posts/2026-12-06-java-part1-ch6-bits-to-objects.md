---
title: 자바 스터디 Part1 6장: 비트에서 객체까지 (+ 3.4·4.2·5.1)
category: IT 공부
date: 2026-12-06
summary: 컴파일 오류와 실행 오류, 변수와 상수, JDK·JRE·JVM, 그리고 6장의 자료형·부동소수점·객체·인코딩. 12월 4일 시험 70%로 통과한 기록.
---
## 들어가며

[1·2·3장 글](/blog/java-part1-ch1-3-basics/)에 이어지는 두 번째 정리다. 이번에는 Part1 6장 「독하게 시작하기」 전체와, 그 앞 장에서 짧게 짚고 넘어간 세 회차를 묶었다.

- **범위**: 3.4, 4.2, 5.1, 6.1·6.2·6.3·6.4·6.5·6.6
- **영상을 보지 못했다**: 이번 범위는 전부 영상을 보지 않고 공부했다. 3.4·4.2·5.1은 튜터가 회차 주제를 5분 안팎으로 짚어 준 **브리핑**이고, 6장 여섯 회차는 튜터와 회차 주제를 놓고 공부했다. 그래서 강의가 실제로 어떤 순서와 예시로 설명하는지는 이 글에 없다.
- **시험**: 12월 4일 3차 시험에서 10점 만점에 7.0점(70%)으로 딱 통과했다. 부분정답이 6문항이라 아직 덜 단단한 곳이 많다. 그 부분은 아래 "내가 헷갈렸던 것"에 그대로 적었다.
- 강의 밖에서 덧붙인 내용은 (보충)으로 표시했다. 그림은 위가 SW 층, 아래가 HW 층이고 노랑은 입력, 파랑은 처리, 초록 원통은 저장이다.

## 회차별 핵심

### 3.4 컴파일러와 인터프리터 (브리핑)

- **컴파일**은 실행 전에 전체를 한 번에 번역한다. 문법·타입 오류를 미리 잡고, 오류가 있으면 결과물(`.class`)을 만들지 않는다.
- **인터프리트**는 실행하면서 번역한다. 오류는 그 줄에 도착해야 드러난다.
- **Java는 둘 다**다. `javac`가 컴파일하고, JVM이 바이트코드를 해석하면서 자주 도는 부분은 JIT로 미리 기계어로 바꾼다(보충). 그래서 오류도 두 종류로 갈린다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 362" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="Shop.java를 javac가 컴파일하다 오류가 나면 컴파일 오류로 멈추고 class 파일이 생기지 않는다. 만들어진 Shop.class는 실행할 때 RAM에 올라가고, JVM이 실행 중 예외를 만나면 실행 오류가 난다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>Shop.java를 javac가 컴파일하다 오류가 나면 컴파일 오류로 멈추고 class 파일이 생기지 않는다. 만들어진 Shop.class는 실행할 때 RAM에 올라가고, JVM이 실행 중 예외를 만나면 실행 오류가 난다</title><defs><marker id="fig-err-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="238" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="40" y="32" width="120" height="30" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="100" y="47.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">Shop.java</text><path d="M100,62 L100,84" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><rect x="40" y="86" width="120" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="100" y="101.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">javac (실행 전)</text><path d="M160,101 L184,101" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><text x="190" y="94" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">오류면 여기서 멈춤</text><text x="190" y="109" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">= 컴파일 오류</text><path d="M100,116 L100,136" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><path d="M40,144 A60,6 0 0 0 160,144 V176 A60,6 0 0 1 40,176 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="100" cy="144" rx="60" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="100" y="163.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">Shop.class</text><path d="M100,182 L100,202" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><rect x="40" y="204" width="120" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="100" y="219.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">JVM (실행 중)</text><path d="M160,219 L184,219" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><text x="190" y="212" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">실행 중 예외</text><text x="190" y="227" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">= 실행 오류</text><path d="M160,160 L294,160 L294,294" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><text x="227" y="152" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">실행 시 적재</text><path d="M100,234 L100,298" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><text x="106" y="260" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">기계어로 번역</text><rect x="10" y="270" width="320" height="84" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="285" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><rect x="40" y="300" width="120" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="100" y="320.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text><path d="M266,302 A28,6 0 0 0 322,302 V338 A28,6 0 0 1 266,338 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="294" cy="302" rx="28" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="294" y="323.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><path d="M266,320 L162,320" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-err-a)"/><text x="214" y="312" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">Fetch</text></svg></div>

오류 메시지를 볼 때는 세 가지를 같이 읽는다. **종류**(컴파일 오류인가 실행 오류인가), **낸 명령**(`javac`인가 `java`인가), **위치**(내 코드의 파일:줄, 예를 들어 `Shop.java:5`).

### 4.2 변수와 상수 파악하기 (브리핑)

- **변수**는 실행할 때마다 달라질 수 있는 값이다. 입력값(나이, 날수)과 계산 결과(낼 금액), 그리고 그 사이의 **중간 계산값**도 변수다.
- **상수**는 문제가 정해 놓은 값이다. 가격, 비율, 그리고 **기준값**(14일, 19세 같은 경계).
- 요령: 문제의 숫자에 전부 밑줄을 긋고 "누가 정하는 값인가?"를 묻는다. 사용자가 넣거나 계산으로 나오면 변수, 문제가 정해 주면 상수다.
- 경계 표현은 코드로 이렇게 옮긴다.

| 말 | 기준값 포함? | 코드 |
|---|---|---|
| 19세 미만 | 안 함 | `age < 19` |
| 19세 이하 | 함 | `age <= 19` |
| 14일 초과 | 안 함 | `days > 14` |
| 65세 이상 | 함 | `age >= 65` |

공부 방법에 관한 회차라 HW 층 그림은 그리지 않았다.

### 5.1 JDK와 JRE (브리핑)

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 352" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="JDK 안에 개발 도구 javac.exe와 JRE가 있고, JRE 안에 JVM과 표준 라이브러리가 있다. javac.exe는 디스크의 JDK bin 폴더에 있고 실행하면 RAM에 올라가 CPU가 실행한다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>JDK 안에 개발 도구 javac.exe와 JRE가 있고, JRE 안에 JVM과 표준 라이브러리가 있다. javac.exe는 디스크의 JDK bin 폴더에 있고 실행하면 RAM에 올라가 CPU가 실행한다</title><defs><marker id="fig-jdk-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="226" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="24" y="30" width="292" height="192" rx="10" fill="none" stroke="#4F71BE" stroke-width="1.5"/><text x="34" y="46" font-size="12" font-weight="700" fill="currentColor">JDK = 개발 도구 + JRE</text><rect x="40" y="56" width="260" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="71.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">개발 도구: javac.exe</text><rect x="40" y="100" width="260" height="108" rx="10" fill="none" stroke="#4F71BE" stroke-width="1.5"/><text x="50" y="116" font-size="12" font-weight="700" fill="currentColor">JRE = JVM + 라이브러리</text><rect x="56" y="130" width="104" height="62" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="108" y="153.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">JVM</text><text x="108" y="168.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">실행 엔진</text><rect x="176" y="130" width="108" height="62" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="230" y="153.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">표준</text><text x="230" y="168.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">라이브러리</text><path d="M300,71 L308,71 L308,266" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jdk-a)"/><text x="302" y="243" font-size="11" font-weight="400" fill="currentColor" text-anchor="end" dominant-baseline="central">실제 위치</text><rect x="10" y="252" width="320" height="92" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="267" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><rect x="16" y="285" width="56" height="40" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="44" y="305.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text><path d="M106,305 L74,305" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jdk-a)"/><text x="90" y="296" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">Fetch</text><path d="M106,284 A30,6 0 0 0 166,284 V326 A30,6 0 0 1 106,326 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="136" cy="284" rx="30" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="136" y="308.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><path d="M200,305 L168,305" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-jdk-a)"/><text x="184" y="296" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">적재</text><path d="M200,274 A61,6 0 0 0 322,274 V326 A61,6 0 0 1 200,326 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="261" cy="274" rx="61" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="261" y="289.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD</text><text x="261" y="303.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">jdk-21\bin 폴더</text><text x="261" y="317.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">javac.exe</text></svg></div>

- **JDK ⊃ JRE ⊃ JVM**. JVM은 바이트코드를 실행하는 엔진, JRE는 JVM과 표준 라이브러리(실행에 필요한 것), JDK는 JRE에 개발 도구(`javac` 등)를 더한 것이다. 실행만 하려면 JRE, 만들려면 JDK. (보충: 요즘은 JRE를 따로 배포하지 않고 JDK만 까는 경우가 많다.)
- `javac.exe`는 JDK 설치 폴더의 **`bin` 폴더** 안에 있다. 그래서 PATH에는 이 폴더를 등록한다([1장 글의 PATH 그림](/blog/java-part1-ch1-3-basics/)과 같은 이야기).

### 6.1 Java의 특징과 JVM

3.1에서 본 흐름을 다시 확인한 회차다. 소스를 한 번 컴파일하면 같은 `.class`가 어느 OS에서나 돈다. 컴파일 결과가 특정 CPU용 기계어가 아니라 바이트코드이기 때문이다. 바이트코드는 국제 공용 문서, JVM은 나라마다 있는 통역사라고 생각하면 쉽다.

여기서 용어를 정리했다. **컴파일은 javac의 일**이고, JVM이 하는 일은 "바이트코드를 해석·번역해 실행"이라고 부른다. JVM이 하는 일까지 "컴파일"이라고 부르면 둘이 섞인다. 그 밖의 특징인 객체지향, 자동 메모리 관리(GC), 멀티스레드는 뒤에서 자세히 나온다.

### 6.2 CPU 수준 자료형 소개

CPU는 비트로만 계산한다. 자료형은 "몇 비트를 어떻게 해석할지"에 대한 약속이다.

- n비트로 만들 수 있는 가짓수는 2ⁿ개. 부호 있는 정수는 맨 앞 비트가 부호고 음수는 2의 보수로 표현한다.
- 같은 비트도 해석이 다르면 값이 다르다. `1111 1111`은 부호 없이 보면 255, 부호 있게 보면 -1.
- 범위를 넘으면 에러 없이 반대쪽 끝으로 돈다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 300" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="byte 변수 127에 1을 더하면 RAM의 0111 1111을 CPU가 이진 덧셈해 1000 0000이 되고, 이것을 부호 있는 8비트로 해석하면 -128이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>byte 변수 127에 1을 더하면 RAM의 0111 1111을 CPU가 이진 덧셈해 1000 0000이 되고, 이것을 부호 있는 8비트로 해석하면 -128이다</title><defs><marker id="fig-byte-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="96" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="16" y="36" width="150" height="34" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="91" y="53.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">b = 127;  b + 1</text><rect x="184" y="32" width="140" height="42" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="254" y="46.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">8비트를 부호 있는</text><text x="254" y="60.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">정수로 해석</text><path d="M91,70 L91,156" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-byte-a)"/><text x="97" y="117" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">값 적재</text><path d="M304,259 L332,259 L332,53 L326,53" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-byte-a)"/><text x="326" y="117" font-size="11" font-weight="400" fill="currentColor" text-anchor="end" dominant-baseline="central">맨 앞 비트 1 → -128</text><rect x="10" y="130" width="320" height="162" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="145" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M36,164 A55,6 0 0 0 146,164 V204 A55,6 0 0 1 36,204 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="91" cy="164" rx="55" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="91" y="179.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><text x="91" y="194.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">0111 1111</text><path d="M146,184 L202,184" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-byte-a)"/><text x="175" y="175" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">Fetch</text><rect x="204" y="162" width="100" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="254" y="176.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">CPU</text><text x="254" y="191.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">이진 덧셈</text><path d="M254,206 L254,232" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-byte-a)"/><path d="M204,240 A50,6 0 0 0 304,240 V278 A50,6 0 0 1 204,278 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="254" cy="240" rx="50" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="254" y="254.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">결과</text><text x="254" y="269.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">1000 0000</text><text x="91" y="250" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">범위 검사 없이</text><text x="91" y="265" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">8칸 덧셈만 한다</text></svg></div>

| 비트 | 부호 있는 범위 | Java 자료형 |
|---|---|---|
| 8 | -128부터 127 | `byte` |
| 16 | -32,768부터 32,767 | `short` |
| 32 | 약 ±21억 | `int` |
| 64 | 약 ±922경 | `long` |

그림은 8비트 CPU로 단순화했다. 실제 Java는 `byte` 연산도 `int`로 올려서 계산한다(6.6에서 다시 나옴).

### 6.3 실수형과 부동소수점 오차

- 실수는 `±가수 × 2^지수` 꼴로 저장한다. double은 64비트(부호 1, 지수 11, 가수 52), float는 32비트(1, 8, 23). (보충: IEEE 754)
- double은 약 15·16자리, float는 약 7자리까지 정확하다. 지수가 범위를, 가수가 정밀도를 정한다.
- **오차가 생기는 이유**: 10진수 0.1은 2진수로 무한히 반복된다. 1/3이 0.333…으로 끝나지 않는 것과 같다. 52비트에서 잘라 저장하니 아주 조금 어긋난다.
- **실무 규칙**: 실수끼리 `==`로 비교하지 않는다. 차이가 아주 작은지(`Math.abs(a - b) < 1e-9`)로 비교하고, 돈처럼 정확해야 하면 처음부터 원 단위 정수로 다루거나 `BigDecimal`을 문자열로 만들어 쓴다(보충).

그림 대신 예제 2에서 직접 돌려 본 결과로 보여 준다.

### 6.4 Java의 자료형

| 구분 | 자료형 | 크기 | 비고 |
|---|---|---|---|
| 정수 | `byte` `short` `int` `long` | 1·2·4·8바이트 | long 리터럴은 `L` |
| 실수 | `float` `double` | 4·8바이트 | float 리터럴은 `f`, 기본은 double |
| 문자 | `char` | 2바이트 | 0부터 65,535 |
| 논리 | `boolean` | 규격에 크기 없음(보충) | `true` / `false` |

- 숫자를 그냥 쓰면 정수는 `int`, 실수는 `double`이다.
- 크기는 OS·CPU와 상관없이 고정이다. `int`는 어디서나 32비트다. (C와 다른 점, 6.1의 플랫폼 독립성과 같은 이야기)
- **오른쪽 식은 피연산자 타입으로 먼저 계산한 다음 저장한다.** 담는 변수가 `double`이어도 `7 / 2`는 먼저 정수 3이 된다(예제 1).

### 6.5 객체, 클래스, 인스턴스, 참조 — 용어정리

- **클래스**는 설계도, **객체**는 그 설계도로 메모리에 만든 실체다. **인스턴스**는 같은 대상을 "어느 클래스에서 나왔나"에 초점을 두고 부르는 말이다. 붕어빵 틀과 붕어빵.
- `new`는 힙에 객체를 만들고 그 위치(주소)를 돌려준다.
- **참조 변수는 객체가 아니라 주소를 담는다.** 그래서 `s2 = s1`은 객체 복사가 아니라 주소 복사다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 290" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="s1 = new Student는 힙에 객체를 만들고 그 주소를 스택의 s1에 저장한다. s2 = s1은 같은 주소를 복사할 뿐이라 객체는 하나, 참조 변수는 둘이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>s1 = new Student는 힙에 객체를 만들고 그 주소를 스택의 s1에 저장한다. s2 = s1은 같은 주소를 복사할 뿐이라 객체는 하나, 참조 변수는 둘이다</title><defs><marker id="fig-ref-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="100" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="16" y="32" width="196" height="30" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="114" y="47.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">s1 = new Student(&quot;kim&quot;);</text><rect x="16" y="70" width="120" height="30" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="76" y="85.0" font-size="11" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">s2 = s1;</text><rect x="226" y="40" width="98" height="48" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="275" y="57.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">객체 1개</text><text x="275" y="71.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">참조 변수 2개</text><path d="M190,62 L190,144 L259,144 L259,158" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-ref-a)"/><text x="196" y="120" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">new → 힙에 생성</text><path d="M110,100 L110,158" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-ref-a)"/><text x="116" y="120" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">주소 복사</text><rect x="10" y="132" width="320" height="150" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="147" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층 (RAM)</text><path d="M16,166 A65,6 0 0 0 146,166 V230 A65,6 0 0 1 16,230 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="81" cy="166" rx="65" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="81" y="187.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">스택</text><text x="81" y="201.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">s1 → 주소</text><text x="81" y="215.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">s2 → 같은 주소</text><path d="M194,166 A65,6 0 0 0 324,166 V230 A65,6 0 0 1 194,230 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="259" cy="166" rx="65" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="259" y="186.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">힙</text><text x="259" y="201.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">Student 객체</text><text x="259" y="216.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">name</text><path d="M146,200 L192,200" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-ref-a)"/><text x="170" y="256" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">변수는 주소만 들고, 객체는 힙에 하나</text></svg></div>

```java
Student s1 = new Student("kim");
Student s2 = s1;
s2.name = "park";
System.out.println(s1.name);   // park
```

객체는 하나라서 `s2`로 바꾼 이름이 `s1`으로도 보인다. 아무 변수도 가리키지 않는 객체는 GC의 회수 대상이 된다(보충, 7.2에서 정식으로 나옴). 스택과 힙은 RAM 안의 영역으로 단순하게 그렸다.

### 6.6 문자와 문자(배)열 및 인코딩

- 컴퓨터는 글자를 모르고 번호만 안다. 글자마다 번호를 붙인 약속이 **문자 집합**(ASCII는 영문 128개, 유니코드는 전 세계 문자)이다.
- **인코딩**은 그 번호를 바이트로 저장하는 규칙이다. UTF-8은 길이가 바뀐다. 영문은 1바이트, 한글은 3바이트.
- 저장할 때와 읽을 때 규칙이 다르면 글자가 깨진다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 316" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="글자 '가'는 유니코드 번호 U+AC00이고, UTF-8로 인코딩하면 EA B0 80 세 바이트가 되어 RAM과 파일에 저장된다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>글자 '가'는 유니코드 번호 U+AC00이고, UTF-8로 인코딩하면 EA B0 80 세 바이트가 되어 RAM과 파일에 저장된다</title><defs><marker id="fig-enc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4472C4"/></marker></defs><rect x="10" y="8" width="320" height="180" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="23" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">SW 층</text><rect x="100" y="32" width="140" height="30" rx="8" fill="#F4C542" stroke="#1F2937"/><text x="170" y="47.0" font-size="12" font-weight="600" fill="#000" text-anchor="middle" dominant-baseline="central">글자 '가'</text><path d="M170,62 L170,88" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-enc-a)"/><text x="178" y="75" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">문자 집합</text><rect x="100" y="90" width="140" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="105.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">번호 U+AC00</text><path d="M170,120 L170,146" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-enc-a)"/><text x="178" y="133" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">인코딩</text><rect x="100" y="148" width="140" height="30" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170" y="163.0" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">UTF-8: EA B0 80</text><path d="M120,178 L120,240" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-enc-a)"/><text x="126" y="200" font-size="11" font-weight="400" fill="currentColor" text-anchor="start" dominant-baseline="central">3바이트로 저장</text><rect x="10" y="212" width="320" height="96" rx="10" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-dasharray="4 3"/><text x="20" y="227" font-size="11" font-weight="700" fill="currentColor" fill-opacity="0.75">HW 층</text><path d="M40,246 A55,6 0 0 0 150,246 V286 A55,6 0 0 1 40,286 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="95" cy="246" rx="55" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="95" y="262.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">RAM</text><text x="95" y="276.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">EA B0 80</text><path d="M150,266 L188,266" fill="none" stroke="#4472C4" stroke-width="1.5" marker-end="url(#fig-enc-a)"/><text x="169" y="257" font-size="11" font-weight="400" fill="currentColor" text-anchor="middle" dominant-baseline="central">기록</text><path d="M190,246 A55,6 0 0 0 300,246 V286 A55,6 0 0 1 190,286 Z" fill="#4FAD5B" stroke="#1F2937"/><ellipse cx="245" cy="246" rx="55" ry="6" fill="#4FAD5B" stroke="#1F2937"/><text x="245" y="261.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">SSD</text><text x="245" y="276.5" font-size="12" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">파일</text></svg></div>

- `char`는 문자 하나(작은따옴표, 2바이트, 숫자처럼 계산된다), `String`은 문자열(큰따옴표, 6.5의 참조형)이다.
- `String`은 한 번 만들면 내용을 바꿀 수 없다. (보충)

## 예제

모두 OpenJDK 21에서 직접 컴파일하고 실행해 출력을 확인했다.

### 1. 계산이 먼저, 저장은 나중 (6.4)

```java
double avg = 7 / 2;                        // 3.0
double r   = (double) 7 / 2;               // 3.5  캐스팅은 피연산자에
long t  = 2_000_000_000 + 1_000_000_000;   // -1294967296  int끼리 넘친 뒤 저장
long ok = 2_000_000_000L + 1_000_000_000;  // 3000000000
```

### 2. 부동소수점 비교 (6.3)

```java
System.out.println(0.1 + 0.2);                          // 0.30000000000000004
System.out.println(0.1 + 0.2 == 0.3);                   // false
System.out.println(0.1f + 0.2f == 0.3f);                // true  (우연히 같아짐)
System.out.println((0.1 + 0.2) * 10);                   // 3.0000000000000004
System.out.println(19.99 * 100);                        // 1998.9999999999998
System.out.println(Math.abs((0.1 + 0.2) - 0.3) < 1e-9); // true
System.out.println(new BigDecimal("0.1").add(new BigDecimal("0.2"))); // 0.3
System.out.println(new BigDecimal(0.1));
// 0.1000000000000000055511151231257827021181583404541015625
```

- float 쪽이 `true`인 건 오차가 없어서가 아니라 float의 거친 정밀도로 반올림되다 보니 우연히 같은 값이 된 것이다.
- 곱셈도 부동소수점 연산이라 10이나 100을 곱해도 소수가 깔끔하게 없어지지 않는다.
- `BigDecimal`은 문자열로 만들어야 한다. `new BigDecimal(0.1)`은 이미 어긋난 double 값을 그대로 옮겨 온다.

### 3. byte 오버플로와 char 계산 (6.2·6.6)

```java
byte b = 127;
b++;
System.out.println(b);              // -128

char c = 'A';
System.out.println(c + 1);          // 66  char + int → int
System.out.println((char) (c + 1)); // B
System.out.println("가".getBytes(StandardCharsets.UTF_8).length); // 3
```

### 4. 컴파일 오류와 실행 오류 구분 (3.4)

```
(가) Shop.java:5: error: incompatible types: possible lossy conversion from double to int
(나) Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3
        at Shop.main(Shop.java:12)
```

- (가)는 `javac`가 낸 **컴파일 오류**, 위치는 `Shop.java:5`. 이때는 `.class`가 만들어지지 않는다.
- (나)는 `java`로 실행하다 난 **실행 오류**, 위치는 `Shop.java:12`. 칸이 3개라 유효한 인덱스는 0·1·2다.

## 내가 헷갈렸던 것

- **부동소수점 비교** (아직 해결 못 함): 처음엔 `0.1 + 0.2 == 0.3`이 false인 이유를 "double이 더 정밀해서"라고 생각했는데, 실제로는 double도 float도 0.1을 정확히 못 담는다. 또 "10을 곱해서 정수로 만들면 된다"고 생각했는데 곱셈도 오차가 난다(예제 2). 오차 허용 비교 `Math.abs(a - b) < 1e-9`도 시험과 복습에서 계속 빠뜨렸고, 한 번은 부등호를 `>`로 반대로 썼다. **같다는 건 차이가 작다(`<`)는 뜻**이다.
- **참조 변수와 객체**: 처음엔 `Student s2 = s1;`을 보고 "객체는 s1"이라고 말했는데, 실제로는 `s1`은 객체를 가리키는 **참조 변수**고 객체는 `new`가 힙에 만든 것이다. 변수, 주소, 객체를 한 문장에 섞어 쓰지 않으려고 신경 쓰고 있다.
- **담는 변수가 계산을 바꾸지 않는다**: 처음엔 `double avg = 7 / 2;`가 3.5일 거라고 생각했는데 3.0이다. 오른쪽 `7 / 2`가 int끼리 먼저 계산되고 나서 double에 담긴다. `L`도 소수점 표시가 아니라 long 리터럴 표시였다. 이건 12월 4일 시험까지 두 번 연속 맞혀서 이제는 잡혔다.
- **컴파일이 실패했는데 실행이 됐다**: 시험에서 `javac`가 실패했는데 `java Report`가 돌아가는 상황을 "인터프리터라서"라고 답했다. 실제로는 `java`는 `.class`를 실행하는데, 컴파일이 실패하면 새 `.class`가 안 생기니 **어제 만든 옛 `.class` 파일**이 그대로 돈 것이다. 다시 컴파일하기 전에는 소스를 고친 게 반영되지 않는다.
- **JVM은 하나가 아니다**: 처음엔 "JVM은 어느 컴퓨터에서나 같다"고 말했다가 바로 앞뒤가 안 맞았다. 바이트코드는 하나지만 **JVM은 OS·CPU마다 다른 프로그램**이다. 그래서 다른 CPU의 컴퓨터에는 다시 컴파일할 필요 없이 그 기계용 JVM(JRE)만 있으면 된다.
- **PATH에 등록하는 건 폴더**: 5.1 확인 질문에서 찾는 순서를 "현재 자신의 파일 → PATH에 등록된 파일"이라고 썼다. 1장 때부터 이어진 실수다. 현재 **폴더** → PATH에 적힌 **폴더**들을 앞에서부터 열어 `javac.exe`를 찾는다.
- **중간 계산값도 변수**: 도서관 연체료 문제에서 상수(14일, 하루 300원, 최대 5,000원)와 경계(`days > 14`)는 맞혔는데, 연체일수(`days - 14`)를 변수로 짚지 않았다. 이름을 붙여 따로 빼면 코드가 훨씬 읽기 쉽다.

## 정리 3줄

1. `javac`는 실행 전에 통째로 번역해 오류를 미리 잡고, JVM은 OS·CPU마다 따로 있어 같은 바이트코드를 그 기계의 기계어로 바꿔 실행한다. 그래서 오류도 컴파일 오류와 실행 오류로 나뉜다.
2. 자료형은 비트를 해석하는 약속이다. 오른쪽 식은 피연산자 타입으로 먼저 계산되고, 범위를 넘으면 조용히 넘치고, 실수는 2진수 근사라 `==`로 비교하면 안 된다.
3. 참조 변수는 객체의 주소를 담을 뿐이고 객체는 `new`가 힙에 만든다. 글자도 결국 번호이고, 인코딩 규칙이 그 번호를 바이트로 바꾼다.

## 출처

- 인프런 「기초 탄탄! 독하게 시작하는 Java - Part 1 : 절차적 프로그래밍」 (널널한 개발자): [강의 페이지](https://www.inflearn.com/course/취업전략-독하게-시작하는-java-part1) (6장은 인프런에만 있다)
- 널널한 개발자 TV, YouTube 「독하게 시작하는 Java」 Part 1 재생목록 (3.4·4.2·5.1 포함): [재생목록](https://www.youtube.com/playlist?list=PLXvgR_grOs1BLBHGmxtsoVFjYLSsX7oCK)

이 범위는 영상을 보지 않고 공부했기 때문에, 강의가 실제로 어떻게 설명하는지는 위 링크에서 직접 확인하는 게 정확하다.
