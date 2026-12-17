---
title: BM Day 5: 광고 모델, 노출 수와 CPM
category: 비즈니스 모델
date: 2026-12-17
summary: 이용자에게는 무료로 주고 광고주에게서 돈을 받는 광고 모델을 노출 수와 CPM으로 계산했다. 계산 두 문제는 정답, 광고 제거 구독 문제는 방법은 맞고 칸 이름이 빠져 부분 정답.
---
## 들어가며

비즈니스 모델(BM) 공부 Day 5(12월 17일) 정리다. [Day 4](/blog/bm-04-platform/)의 중개 수수료 다음으로, 당근·네이버·유튜브가 쓰는 **광고 모델**을 숫자로 풀었다.

- **범위**: 광고 모델, 노출 수, CPM, CTR과 CPC, 광고를 늘릴 때의 손익
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다.
- **확인 문제**: 3개 중 2개 정답, 1개 부분 정답.
- 그림의 파랑은 고객·보충 계산, 주황은 돈·보충, 초록은 맞은 곳, 빨강은 약점·손해다.

## 핵심

### 광고 모델이란

이용자에게는 **무료**로 서비스를 주고, **광고주에게서 돈**을 받는다. 앱이 파는 것은 이용자의 **관심과 시간**이다. [Day 1](/blog/bm-01-what-is-business-model/)에서 본 유튜브의 시청자가 바로 이 경우다.

- **노출 수** = 이용자 수 × 1인당 광고 노출 횟수
- **CPM**: 광고 1,000회 노출당 광고주가 내는 돈. **광고 수익 = 노출 수 ÷ 1,000 × CPM**
- **CTR** = 클릭 수 ÷ 노출 수, **CPC**: 클릭 1회당 광고주가 내는 돈
- 약점: 광고를 늘리면 이용자가 불편해서 떠나고, 이용자가 줄면 노출도 줄어든다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 262" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="광고 모델의 구조. 광고주는 앱에 광고비를 내고, 앱은 광고주에게 노출 기회를 준다. 앱은 이용자에게 무료 서비스를 주고, 이용자는 앱에 관심과 시간을 준다. 돈은 광고주에게서만 들어온다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>광고 모델의 구조. 광고주는 앱에 광고비를 내고, 앱은 광고주에게 노출 기회를 준다. 앱은 이용자에게 무료 서비스를 주고, 이용자는 앱에 관심과 시간을 준다. 돈은 광고주에게서만 들어온다</title><defs><marker id="ad-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="ad-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><rect x="60" y="10" width="220" height="36" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="28.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">광고주</text><rect x="60" y="106" width="220" height="40" rx="8" fill="#5B6170" stroke="#1F2937"/><text x="170.0" y="126.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">앱 (회사)</text><rect x="60" y="206" width="220" height="36" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="224.0" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">이용자</text><path d="M110,48 L110,104" fill="none" stroke="#B8651B" stroke-width="2" marker-end="url(#ad-o)"/><text x="118" y="76" font-size="11" font-weight="700" fill="#B8651B" text-anchor="start" dominant-baseline="central">광고비</text><path d="M230,104 L230,48" fill="none" stroke="#888" stroke-width="1.5" marker-end="url(#ad-g)"/><text x="224" y="76" font-size="10" font-weight="600" fill="currentColor" text-anchor="end" dominant-baseline="central">노출 기회</text><path d="M110,148 L110,204" fill="none" stroke="#888" stroke-width="1.5" marker-end="url(#ad-g)"/><text x="118" y="176" font-size="10" font-weight="600" fill="currentColor" text-anchor="start" dominant-baseline="central">무료 서비스</text><path d="M230,204 L230,148" fill="none" stroke="#888" stroke-width="1.5" marker-end="url(#ad-g)"/><text x="224" y="176" font-size="10" font-weight="600" fill="currentColor" text-anchor="end" dominant-baseline="central">관심·시간</text><text x="15" y="254" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">돈은 광고주에게서만 들어온다 · 이용자는 돈 대신 관심을 낸다</text></svg></div>

## 확인 문제

문제의 가정: 동네 커뮤니티 앱, 월 이용자 500,000명, 1인당 월 광고 60회, CPM 2,000원. 모두 가정한 숫자다.

### 1. 월 광고 노출 수와 월 광고 수익은?

> **내 답**: 노출 수 30,000,000원, 수익 60,000,000원

**정답.** 500,000명 × 60회 = 30,000,000회, 30,000,000 ÷ 1,000 × 2,000원 = 60,000,000원이다. 하나만 고치면, 노출 수의 단위는 **원이 아니라 회**다. 숫자에 단위를 정확히 붙이는 습관은 계산 실수를 줄여 준다.

보충으로 하나 더 계산해 봤다. 수익을 이용자 수로 나누면 **이용자 1명이 한 달에 벌어 주는 광고 수익은 120원**이다. 광고 모델에서 이용자 한 명의 값은 이렇게 작다. 그래서 이용자를 많이 모아야 한다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 220" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="Q1 채점. 월 노출 수는 이용자 50만 명 곱하기 1인당 60회로 3천만 회이고, 광고 수익은 3천만을 1,000으로 나눠 CPM 2,000원을 곱한 6천만 원이다. 내 답의 숫자는 맞았지만 노출 수의 단위는 원이 아니라 회다. 보충으로 이용자 1명의 월 광고 수익은 120원이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>Q1 채점. 월 노출 수는 이용자 50만 명 곱하기 1인당 60회로 3천만 회이고, 광고 수익은 3천만을 1,000으로 나눠 CPM 2,000원을 곱한 6천만 원이다. 내 답의 숫자는 맞았지만 노출 수의 단위는 원이 아니라 회다. 보충으로 이용자 1명의 월 광고 수익은 120원이다</title><defs><marker id="aa-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="aa-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><rect x="15" y="8" width="310" height="44" rx="8" fill="#B8651B" stroke="#1F2937"/><text x="170.0" y="22.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">① 월 노출 수: 500,000명 × 60회</text><text x="170.0" y="37.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">= 30,000,000회  (내 답 숫자 ✓, 단위는 '원'이 아니라 '회')</text><path d="M170,52 L170,68" fill="none" stroke="#888" stroke-width="1.5" marker-end="url(#aa-g)"/><rect x="15" y="70" width="310" height="44" rx="8" fill="#3F8F4A" stroke="#1F2937"/><text x="170.0" y="84.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">② 광고 수익: 30,000,000 ÷ 1,000 × 2,000원</text><text x="170.0" y="99.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">= 60,000,000원  ✓</text><path d="M170,114 L170,130" fill="none" stroke="#888" stroke-width="1.5" marker-end="url(#aa-g)"/><rect x="15" y="132" width="310" height="44" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="170.0" y="146.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">③ 이용자 1명의 월 광고 수익</text><text x="170.0" y="161.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">60,000,000원 ÷ 500,000명 = 120원 (보충)</text><text x="15" y="208" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">초록 = 맞음 · 주황 = 단위 보충 · 파랑 = 보충 계산</text></svg></div>

### 2. 광고를 90회로 늘리고 이용자가 10% 떠나면 수익은? 몇 % 이상 떠나면 손해인가?

> **내 답**: 81,000,000, 늘었다, 34%부터 손해

**정답.** 450,000명 × 90회 ÷ 1,000 × 2,000원 = 81,000,000원으로 **35% 늘었다**. 손해가 시작되는 이탈률은 정확히 **33.3%(1/3)**다. 광고 횟수가 60회에서 90회로 1.5배가 되니, 이용자가 1 ÷ 1.5 = 2/3 아래로 줄면 총 노출이 줄기 때문이다. 정수로 올려 읽은 "34%부터 손해"도 같은 결론이다.

다만 현실에서는 이 계산이 낙관적이다. 광고가 많아지면 광고 한 건의 가치(CPM)가 내려갈 수 있고, 떠난 이용자는 쉽게 돌아오지 않는다. 계산상 이득이어도 이탈률 10%는 **일시적인 숫자가 아니라 영구적인 손실**일 수 있다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 268" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="Q2 채점. 기존은 월 광고 수익 6천만 원이다. 광고를 90회로 늘리고 이용자가 10퍼센트 떠나면 8,100만 원으로 약 35퍼센트 늘어난다. 이용자가 33.3퍼센트 떠나면 다시 6천만 원으로 같아지고, 40퍼센트가 떠나면 5,400만 원으로 줄어 손해다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>Q2 채점. 기존은 월 광고 수익 6천만 원이다. 광고를 90회로 늘리고 이용자가 10퍼센트 떠나면 8,100만 원으로 약 35퍼센트 늘어난다. 이용자가 33.3퍼센트 떠나면 다시 6천만 원으로 같아지고, 40퍼센트가 떠나면 5,400만 원으로 줄어 손해다</title><defs><marker id="ab-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="ab-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><text x="10" y="16" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">기존: 60회, 이탈 0%</text><rect x="10" y="28" width="200.0" height="16" rx="4" fill="#8A8F9C"/><text x="325" y="16" font-size="10" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">60,000,000원</text><text x="10" y="68" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">90회 + 이용자 10% 이탈</text><rect x="10" y="80" width="270.0" height="16" rx="4" fill="#3F8F4A"/><text x="325" y="68" font-size="10" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">81,000,000원 (+35%)  ✓</text><text x="10" y="120" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">90회 + 이용자 33.3% 이탈</text><rect x="10" y="132" width="200.0" height="16" rx="4" fill="#B8651B"/><text x="325" y="120" font-size="10" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">60,000,000원 (같아지는 지점)  ✓</text><text x="10" y="172" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">90회 + 이용자 40% 이탈</text><rect x="10" y="184" width="180.0" height="16" rx="4" fill="#D64545"/><text x="196.0" y="192" font-size="10" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">54,000,000원 (손해)</text><text x="10" y="236" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">계산: 이용자 × 광고 횟수 ÷ 1,000 × 2,000원 (같은 9,000만 원 축)</text><text x="10" y="252" font-size="10" font-weight="600" fill="currentColor" text-anchor="start" dominant-baseline="central">손해가 시작되는 이탈률 = 1 − 60 ÷ 90 = 33.3%  (내 답: 34%부터)</text></svg></div>

### 3. 광고 모델의 약점 하나와 그걸 줄이는 방법 하나는? (캔버스 칸 이름으로)

> **내 답**: 광고 제거 기능을 구독제로 판매하여 돈을 내고 광고를 보지 않을 고객을 확보

**부분 정답.** 방법은 정확하다. [Day 3](/blog/bm-03-subscription/)의 구독을 광고 모델에 붙이는 방식이고, 실제로 많은 서비스가 쓴다. 빠진 것은 두 가지다.

- **약점을 쓰지 않았다.** 약점은 "광고를 늘리면 이용자가 불편해서 떠난다"이고, 캔버스에서는 **가치 제안** 칸이 흔들린다.
- **칸 이름이 빠졌다.** 광고 제거 구독은 **수익원** 칸에 구독료를 더하고, 광고가 싫은 이용자라는 **고객 세그먼트**를 새로 만든다.

계산도 하나 붙일 수 있다. 구독자는 광고를 안 보니 그 이용자의 광고 수익 월 120원이 사라진다. 그래서 **구독료가 월 120원보다 커야** 이득이다. 이 계산이 구독료를 정하는 첫 기준이 된다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 274" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="Q3 정리. 광고 모델의 약점은 광고를 늘리면 이용자가 떠나는 것이다. 내 답인 광고 제거 구독은 수익원 칸에 구독료를 더하는 방법으로 맞았다. 보충으로 광고를 안 보는 구독자는 광고 수익 월 120원을 포기하게 되므로 구독료가 그보다 커야 이득이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>Q3 정리. 광고 모델의 약점은 광고를 늘리면 이용자가 떠나는 것이다. 내 답인 광고 제거 구독은 수익원 칸에 구독료를 더하는 방법으로 맞았다. 보충으로 광고를 안 보는 구독자는 광고 수익 월 120원을 포기하게 되므로 구독료가 그보다 커야 이득이다</title><defs><marker id="ac-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="ac-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><text x="10" y="36.0" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">약점</text><rect x="86" y="10" width="244" height="52" rx="8" fill="#D64545" stroke="#1F2937"/><text x="208.0" y="28.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">광고를 늘리면 이용자가 불편해서 떠난다</text><text x="208.0" y="43.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">가치 제안 칸이 흔들린다 (보충)</text><text x="10" y="96.0" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">내 답</text><rect x="86" y="70" width="244" height="52" rx="8" fill="#3F8F4A" stroke="#1F2937"/><text x="208.0" y="88.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">광고 제거 기능을 구독으로 판매</text><text x="208.0" y="103.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">수익원 칸에 구독료를 더한다 ✓</text><text x="10" y="156.0" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">새 고객</text><rect x="86" y="130" width="244" height="52" rx="8" fill="#B8651B" stroke="#1F2937"/><text x="208.0" y="148.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">광고가 싫은 이용자를 돈 내는 고객으로</text><text x="208.0" y="163.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">고객 세그먼트 칸이 하나 늘어난다 (보충)</text><text x="10" y="216.0" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">계산</text><rect x="86" y="190" width="244" height="52" rx="8" fill="#4F71BE" stroke="#1F2937"/><text x="208.0" y="208.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">구독료 > 이용자 1명의 광고 수익</text><text x="208.0" y="223.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">월 120원보다 커야 이득 (보충)</text><text x="10" y="262" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">빨강 = 약점 · 초록 = 내 답 · 주황·파랑 = 보충</text></svg></div>

## 정리 3줄

1. 광고 수익은 노출 수 ÷ 1,000 × CPM이다. 예시 앱은 3,000만 회 노출에서 월 6,000만 원, 이용자 1명당 120원을 번다.
2. 광고를 늘리면 노출은 늘지만 이용자가 떠난다. 광고를 1.5배 늘렸다면 이용자가 33.3% 넘게 떠날 때 손해다. 현실에서는 CPM 하락과 영구 이탈까지 따져야 한다.
3. 광고 모델의 약점(가치 제안 훼손)은 광고 제거 구독으로 줄인다. 수익원 칸에 구독료를 더하고, 구독료는 이용자 1명의 광고 수익보다 커야 한다.

## 출처

- Alexander Osterwalder, Yves Pigneur, 『Business Model Generation』(2010). 무료 모델(FREE)과 광고 패턴의 원전.
- CPM, CTR, CPC는 온라인 광고에서 널리 쓰는 지표이고, 이 글의 계산식은 가장 단순한 형태다.
- 강의 없이 튜터와 문답으로 공부했다. 이용자 수, 노출 횟수, CPM, 이탈률은 문제에서 가정한 숫자이고 실제 서비스 값이 아니다.
