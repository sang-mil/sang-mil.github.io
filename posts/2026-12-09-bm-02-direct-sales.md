---
title: BM Day 2: 직접 판매 모델과 손익분기점
category: 비즈니스 모델
date: 2026-12-09
summary: 가장 단순한 비즈니스 모델인 직접 판매를 이익 공식과 손익분기점으로 풀었다. 카페 계산은 정답, 손익분기점을 낮추는 방법은 부분 정답, 약점 보완은 방향이 달랐다.
---
## 들어가며

비즈니스 모델(BM) 공부 Day 2(12월 9일) 정리다. [Day 1](/blog/bm-01-what-is-business-model/)에서 캔버스 9칸을 배웠고, 오늘은 대표 유형 중 가장 단순한 **직접 판매**를 숫자로 풀었다.

- **범위**: 직접 판매 모델, 변동비와 고정비, 손익분기점
- **공부 방식**: 강의 없이 튜터(Claude)와 문답으로 공부했다.
- **확인 문제**: 3개 중 1개 정답, 1개 부분 정답, 1개는 방향이 달랐다.
- 그림의 파랑은 매출·개선, 주황은 비용, 빨강은 문제가 생긴 곳, 초록은 맞은 부분이다.

## 핵심

### 직접 판매란

물건이나 서비스를 만들어서 **한 번 팔 때마다 돈을 받는** 모델이다. 카페, 빵집, 옷가게, 스마트폰 판매가 모두 여기에 들어간다. 수익원 칸이 "판매 대금" 한 줄이라 구조가 가장 단순하다.

- **이익 = (판매가 − 개당 원가) × 판매량 − 고정비**
- **개당 원가(변동비)**: 하나 더 팔 때마다 드는 돈. 원두, 우유, 컵.
- **고정비**: 하나도 안 팔려도 나가는 돈. 월세, 기본 인건비.
- **손익분기점** = 고정비 ÷ (판매가 − 개당 원가). 이만큼 팔아야 본전이다.
- 약점: 고객이 오늘 샀다고 내일 또 산다는 보장이 없어서, 매달 매출을 처음부터 다시 만들어야 한다.

## 확인 문제

### 1. 아메리카노 4,500원, 한 잔 원가 1,000원, 월 고정비 700만 원이면 몇 잔을 팔아야 본전인가?

> **내 답**: 2000잔

**정답.** 700만 원 ÷ (4,500원 − 1,000원) = 2,000잔이다. 한 달을 30일로 보면 하루 약 67잔이다. 한 잔을 팔 때마다 4,500원 중 원가 1,000원을 뺀 3,500원이 고정비를 메운다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 262" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="손익분기점 그림. 아메리카노 가격 4,500원, 개당 원가 1,000원, 월 고정비 700만 원으로 가정했을 때, 매출선과 총비용선이 2,000잔에서 만난다. 2,000잔 미만이면 손실, 넘으면 이익이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>손익분기점 그림. 아메리카노 가격 4,500원, 개당 원가 1,000원, 월 고정비 700만 원으로 가정했을 때, 매출선과 총비용선이 2,000잔에서 만난다. 2,000잔 미만이면 손실, 넘으면 이익이다</title><defs><marker id="fb-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="fb-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><line x1="50" y1="180.0" x2="320" y2="180.0" stroke="#888" stroke-opacity=".35"/><text x="44" y="180.0" font-size="10" font-weight="500" fill="currentColor" text-anchor="end" dominant-baseline="central">0만</text><line x1="50" y1="100.0" x2="320" y2="100.0" stroke="#888" stroke-opacity=".35"/><text x="44" y="100.0" font-size="10" font-weight="500" fill="currentColor" text-anchor="end" dominant-baseline="central">700만</text><line x1="50" y1="20.0" x2="320" y2="20.0" stroke="#888" stroke-opacity=".35"/><text x="44" y="20.0" font-size="10" font-weight="500" fill="currentColor" text-anchor="end" dominant-baseline="central">1,400만</text><text x="50.0" y="196" font-size="10" font-weight="500" fill="currentColor" text-anchor="middle" dominant-baseline="central">0잔</text><text x="140.0" y="196" font-size="10" font-weight="500" fill="currentColor" text-anchor="middle" dominant-baseline="central">1,000잔</text><text x="230.0" y="196" font-size="10" font-weight="500" fill="currentColor" text-anchor="middle" dominant-baseline="central">2,000잔</text><text x="320.0" y="196" font-size="10" font-weight="500" fill="currentColor" text-anchor="middle" dominant-baseline="central">3,000잔</text><path d="M50.0,180.0 L320.0,25.7" stroke="#4F71BE" stroke-width="2.5" fill="none"/><path d="M50.0,100.0 L320.0,65.7" stroke="#B8651B" stroke-width="2.5" fill="none"/><circle cx="230.0" cy="77.1" r="5" fill="#D64545"/><text x="238.0" y="105.14285714285714" font-size="11" font-weight="700" fill="#D64545" text-anchor="start" dominant-baseline="central">2,000잔 · 900만 원</text><text x="316.0" y="15.714285714285722" font-size="11" font-weight="700" fill="#4F71BE" text-anchor="end" dominant-baseline="central">매출</text><text x="316.0" y="79.71428571428571" font-size="11" font-weight="700" fill="#B8651B" text-anchor="end" dominant-baseline="central">총비용</text><text x="122.0" y="114.85714285714286" font-size="11" font-weight="700" fill="#D64545" text-anchor="middle" dominant-baseline="central">손실</text><text x="284.0" y="58.28571428571429" font-size="11" font-weight="700" fill="#3F8F4A" text-anchor="middle" dominant-baseline="central">이익</text><text x="15" y="222" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">매출 = 4,500원 × 잔 수 · 총비용 = 700만 원 + 1,000원 × 잔 수</text><text x="15" y="240" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">가정한 숫자로 계산한 예시이고, 실제 가게 값이 아니다</text></svg></div>

### 2. 가격을 그대로 두고 손익분기점을 낮추는 방법 두 가지는?

> **내 답**: 고정비를 줄여야 한다. 직원을 줄이거나 월세가 낮은 곳으로 간다.

**부분 정답.** 고정비를 줄이면 손익분기점이 내려간다는 건 맞다. 아쉬운 곳은 두 가지다.

- **두 방법이 모두 고정비 쪽이다.** 가격을 그대로 둘 때 손익분기점은 고정비와 개당 원가, 두 군데서 내려간다. 원두 단가를 협상하거나 컵 크기를 조정하는 **개당 원가 쪽**이 빠졌다.
- **직원을 줄이면 가치 제안이 흔들릴 수 있다.** 손익분기점은 가장 크게 내려가지만(아래 그림), 주문이 밀리면 손님이 줄어서 판매량이 목표보다 더 떨어질 수 있다. 숫자가 내려간다고 항상 이득은 아니다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 250" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="손익분기점을 낮추는 방법 비교. 현재 2,000잔. 월세를 100만 원 줄이면 1,715잔, 개당 원두값을 200원 줄이면 1,892잔, 직원 1명 인건비 250만 원을 줄이면 1,286잔이지만 서비스 품질이 떨어질 위험이 있다. 내 답은 고정비를 줄이는 쪽만 두 개 말했다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>손익분기점을 낮추는 방법 비교. 현재 2,000잔. 월세를 100만 원 줄이면 1,715잔, 개당 원두값을 200원 줄이면 1,892잔, 직원 1명 인건비 250만 원을 줄이면 1,286잔이지만 서비스 품질이 떨어질 위험이 있다. 내 답은 고정비를 줄이는 쪽만 두 개 말했다</title><defs><marker id="fk-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="fk-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><text x="10" y="24" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">현재</text><rect x="10" y="34" width="250.0" height="16" rx="4" fill="#5B6170"/><text x="266.0" y="42" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">2,000잔</text><text x="10" y="68" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">월세 −100만 원</text><rect x="10" y="78" width="214.3" height="16" rx="4" fill="#4F71BE"/><text x="230.28571428571428" y="86" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">1,715잔</text><text x="10" y="112" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">원두값 −200원</text><rect x="10" y="122" width="236.5" height="16" rx="4" fill="#4F71BE"/><text x="252.48648648648648" y="130" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">1,892잔</text><text x="10" y="156" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">직원 1명 −250만 원</text><rect x="10" y="166" width="160.7" height="16" rx="4" fill="#4F71BE"/><text x="176.71428571428572" y="174" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">1,286잔</text><text x="10" y="196" font-size="10" font-weight="600" fill="#D64545" text-anchor="start" dominant-baseline="central">직원 −250만 원은 손익분기점이 가장 크게 내려가지만</text><text x="10" y="211" font-size="10" font-weight="600" fill="#D64545" text-anchor="start" dominant-baseline="central">손님을 받는 속도와 서비스가 떨어질 수 있다 (가정한 금액)</text><text x="10" y="236" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">계산: 고정비 ÷ (판매가 4,500원 − 개당 원가) · 가격은 그대로</text></svg></div>

### 3. 직접 판매의 약점("매달 처음부터 다시")을 줄이는 방법은? (캔버스 칸 이름으로)

> **내 답**: 수익원과 비용 구조를 통해 계산식을 만들어 두고 매달 결과를 넣는다.

**방향이 달랐다.** 질문은 "매달 처음부터"라는 **약점 자체를 줄이는 방법**이었는데, 답은 결과를 **관리하는 방법**이었다. 다만 이건 버릴 답이 아니다. 위 1번의 손익분기점 계산식을 시트에 넣어 두고 매달 판매량을 입력하면 "이번 달 본전까지 몇 잔 남았나"를 바로 알 수 있어서, 좋은 운영 도구다.

약점을 줄이는 칸은 두 곳이다.

- **수익원**: 판매 대금 한 줄에 **정기권**(월 구독)을 더한다. 매달 들어오는 돈이 미리 정해진다.
- **고객 관계**: 스탬프, 단골 혜택으로 **다시 올 이유**를 만든다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 210" width="400" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="직접 판매의 약점은 매달 매출을 처음부터 다시 만들어야 한다는 점이다. 내 답인 매달 계산식은 좋은 관리 습관이지만 약점을 줄이지는 못한다. 해결은 수익원 칸에 정기권을 더하고 고객 관계 칸에 스탬프와 단골 혜택을 넣는 것이다" font-family="system-ui,-apple-system,'Segoe UI','Noto Sans KR','Apple SD Gothic Neo',sans-serif"><title>직접 판매의 약점은 매달 매출을 처음부터 다시 만들어야 한다는 점이다. 내 답인 매달 계산식은 좋은 관리 습관이지만 약점을 줄이지는 못한다. 해결은 수익원 칸에 정기권을 더하고 고객 관계 칸에 스탬프와 단골 혜택을 넣는 것이다</title><defs><marker id="fm-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#888"/></marker><marker id="fm-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#B8651B"/></marker></defs><text x="10" y="36" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">약점</text><rect x="88" y="10" width="242" height="52" rx="8" fill="#D64545" stroke="#1F2937"/><text x="209.0" y="28.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">직접 판매: 매달 매출을 0에서 다시 시작</text><text x="209.0" y="43.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">한 번 사고 끝이라 다음 달이 불안하다</text><text x="10" y="96" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">내 답</text><rect x="88" y="70" width="242" height="52" rx="8" fill="#B8651B" stroke="#1F2937"/><text x="209.0" y="88.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">수익원·비용으로 계산식을 만들어 매달 입력</text><text x="209.0" y="103.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">좋은 관리 습관, 약점 자체는 그대로</text><text x="10" y="156" font-size="11" font-weight="700" fill="currentColor" text-anchor="start" dominant-baseline="central">해결</text><rect x="88" y="130" width="242" height="52" rx="8" fill="#3F8F4A" stroke="#1F2937"/><text x="209.0" y="148.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">수익원에 정기권 추가 (수익원 칸)</text><text x="209.0" y="163.5" font-size="11" font-weight="600" fill="#fff" text-anchor="middle" dominant-baseline="central">스탬프·단골 혜택 (고객 관계 칸)</text><text x="10" y="198" font-size="10" font-weight="500" fill="currentColor" text-anchor="start" dominant-baseline="central">빨강 = 약점 · 주황 = 내 답 · 초록 = 해결</text></svg></div>

## 정리 3줄

1. 직접 판매의 이익은 (판매가 − 개당 원가) × 판매량 − 고정비이고, 손익분기점은 고정비 ÷ (판매가 − 개당 원가)다. 예시 카페는 2,000잔이다.
2. 손익분기점은 **고정비**와 **개당 원가** 두 군데서 내린다. 고정비만 보면 한쪽만 본 것이고, 직원을 줄이는 방법은 서비스 저하 위험이 있다.
3. 직접 판매의 약점은 수익원에 정기권을, 고객 관계에 단골 혜택을 더해서 줄인다. 계산식은 그 효과를 확인하는 도구다.

## 출처

- Alexander Osterwalder, Yves Pigneur, 『Business Model Generation』(2010). 캔버스 칸 이름의 원전.
- 손익분기점(break-even) 공식은 일반적인 관리회계 개념이다.
- 강의 없이 튜터와 문답으로 공부했다. 카페의 가격, 원가, 고정비는 문제에서 가정한 숫자이고 실제 가게 값이 아니다. 직원·월세·원두값 절감액도 가정이다.
