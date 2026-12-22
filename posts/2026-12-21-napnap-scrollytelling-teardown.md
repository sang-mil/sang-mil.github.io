---
title: 웹 UI 분해 & 클린룸 역설계: napnap.co.kr 스크롤·아키텍처·모듈 정리
category: IT 공부
date: 2026-12-21
toc: true
summary: napnap.co.kr 메인 페이지의 이중 스크롤 셸, 360px zoom 스케일링, 2,110px 스크롤 핀 수학 곡선, 헤더·CTA 상태 머신을 분해하고 클린룸 데모로 재구현하며 배운 점, 레퍼런스, 핵심 스킬, 실무 추천 모듈을 정리했다.
---

## 들어가며

공개된 웹페이지 `napnap.co.kr`의 인터랙션과 레이아웃 완성도가 높아서, 실제 DOM·CSS 수치를 분해하고 클린룸(Clean-room) 방식으로 재구현해 보며 학습 기록을 남겼다. 저작권·상표권 침해 없이 구조와 물리 원리만 배우기 위해 가상 브랜드(`zzz zzz`), 자체 CSS/SVG, 오픈 폰트(`Pretendard`)로 데모를 새로 작성했다.

- **분석 대상**: `napnap.co.kr` 메인 페이지 (`1440×900` 데스크톱 / `390×844` 모바일 실측)
- **학습 원칙**: 최소한의 일반 브라우저 탐색만 수행하고, 원본 코드·이미지·폰트·브랜드 카피는 복제하지 않았다.
- **데모 결과물**: Zero-dependency Vanilla HTML/CSS/JS 클린룸 데모 (`zzz zzz`, 11구간 데이터 환급 슬라이더 포함)
- **재사용 스킬화**: 같은 5단계 절차(탐색 → 정밀 DOM/CSS 텔레메트리 → 클린룸 구현 → 브라우저 QA → 블로그 정리)를 글로벌 스킬(`web-ui-teardown`)로 저장했다.

---

## 무엇을 사용했는가 — 원본 사이트(napnap.co.kr) 정밀 분해

겉으로 보면 화려한 풀스크린 애니메이션 사이트 같지만, 실제 DOM과 CSS를 뜯어보면 계산된 미니멀리즘과 몇 가지 실무 레이아웃 트릭으로 완성도를 끌어올린 구조다.

### 1. `window`가 아닌 우측 `<main>` 독립 스크롤 셸 (Desktop Split Shell)

가장 먼저 눈에 띈 구조는 **PC 화면에서 `window.scrollY`가 항상 `0`**이라는 점이다.

- **루트 셸**: `body > div.fixed.inset-0.overflow-hidden`으로 뷰포트 전체(`100vw × 100svh`)를 고정한다.
- **PC 스플릿 레이아웃 (`>= 1200px`)**:
  - 좌측 `<aside>`는 `position: sticky; top: 0; height: 100svh`로 고정되어 브랜드 슬로건, 스토어 배지, QR 카드를 노출한다.
  - 좌우 프레임 간격은 CSS 변수로 동적 계산한다.
    ```css
    --pc-frame-gap: min(180px, calc((100vw - 1120px) / 3));
    /* 컨테이너 max-width: calc(1120px + var(--pc-frame-gap)) */
    ```
  - 우측 칼럼(`max-w-[440px]`) 내부의 `<main class="flex-1 overflow-y-auto">`가 **실제 스크롤 컨테이너** 역할을 한다 (`1440×900` 기준 총 콘텐츠 높이 `15,037.23px`, 최대 `scrollTop = 14,137.33px`).

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 390" width="680" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="PC 스플릿 셸 컴포넌트 구조도. 고정 뷰포트 안에서 좌측 aside 프로모션 패널은 sticky로 고정되고, 우측 440px 칼럼 안의 main 요소만 독립적으로 15,037px 스크롤된다" font-family="Pretendard,system-ui,-apple-system,'Segoe UI','Noto Sans KR',sans-serif"><title>PC 스플릿 셸 및 main 독립 스크롤 구조</title><defs><marker id="d1-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs><text x="340" y="18" font-size="12" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">div.fixed.inset-0.overflow-hidden  (window.scrollY = 0 항상 고정)</text><rect x="16" y="32" width="648" height="328" rx="14" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6 4"/><rect x="34" y="54" width="256" height="284" rx="12" fill="#e9eaee" stroke="#94a3b8" stroke-width="1.2"/><text x="162" y="74" font-size="11" font-weight="700" fill="#191a1b" text-anchor="middle" dominant-baseline="central">&lt;aside&gt; sticky top-0 h-svh</text><text x="162" y="92" font-size="10" fill="#55585d" text-anchor="middle" dominant-baseline="central">PC (≥ 1200px) 전용 고정 패널</text><rect x="52" y="108" width="48" height="48" rx="12" fill="#0e0f05"/><text x="76" y="132" font-size="18" font-weight="900" fill="#b6f803" text-anchor="middle" dominant-baseline="central">zz</text><text x="112" y="124" font-size="12" font-weight="700" fill="#191a1b" dominant-baseline="central">통신 고민을 끝내는</text><text x="112" y="143" font-size="12" font-weight="700" fill="#191a1b" dominant-baseline="central">단 하나의 답</text><rect x="52" y="172" width="106" height="30" rx="15" fill="#131415"/><text x="105" y="187" font-size="11" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">App Store</text><rect x="166" y="172" width="106" height="30" rx="15" fill="#131415"/><text x="219" y="187" font-size="11" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">Google Play</text><rect x="52" y="216" width="220" height="98" rx="12" fill="#ffffff" stroke="#cbd5e1"/><text x="68" y="246" font-size="11" font-weight="700" fill="#191a1b" dominant-baseline="central">QR코드 찍고</text><text x="68" y="264" font-size="11" font-weight="700" fill="#191a1b" dominant-baseline="central">앱 다운받기</text><text x="68" y="286" font-size="9.5" fill="#55585d" dominant-baseline="central">스캔 안내 카드</text><rect x="206" y="240" width="50" height="50" rx="6" fill="#f8f9fa" stroke="#131415" stroke-width="1.2"/><rect x="213" y="247" width="12" height="12" fill="#131415"/><rect x="237" y="247" width="12" height="12" fill="#131415"/><rect x="213" y="271" width="12" height="12" fill="#131415"/><rect x="229" y="263" width="6" height="6" fill="#131415"/><rect x="239" y="273" width="10" height="10" fill="#131415"/><line x1="296" y1="196" x2="362" y2="196" stroke="#64748b" stroke-width="1.4" marker-start="url(#d1-a)" marker-end="url(#d1-a)"/><text x="329" y="154" font-size="9.5" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">--pc-frame-gap</text><text x="329" y="170" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">min(180px,</text><text x="329" y="218" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">(vw-1120)/3)</text><text x="329" y="234" font-size="9.5" font-weight="600" fill="currentColor" text-anchor="middle" dominant-baseline="central">≈ 106.7px</text><rect x="368" y="54" width="278" height="284" rx="12" fill="#191a1b" stroke="#64748b" stroke-width="1.2"/><text x="507" y="70" font-size="10.5" font-weight="700" fill="#e5e7eb" text-anchor="middle" dominant-baseline="central">.col  (max-w: 440px, relative)</text><rect x="382" y="84" width="250" height="28" rx="6" fill="#334155" stroke="#94a3b8" stroke-width="1"/><text x="507" y="98" font-size="10" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">&lt;header&gt; sticky h-0 z-20 (blur 8px)</text><rect x="382" y="118" width="250" height="170" rx="8" fill="#0e0f05" stroke="#b6f803" stroke-width="1.6"/><text x="503" y="132" font-size="10" font-weight="700" fill="#b6f803" text-anchor="middle" dominant-baseline="central">&lt;main&gt; 독립 스크롤 (15,037px)</text><text x="503" y="146" font-size="9" fill="#d1d5db" text-anchor="middle" dominant-baseline="central">width: 360px × zoom 1.222</text><rect x="394" y="158" width="218" height="22" rx="4" fill="#1e293b"/><text x="503" y="169" font-size="10" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">S0 Hero (886px · Dark)</text><rect x="394" y="184" width="218" height="20" rx="4" fill="#f4f5f8"/><text x="503" y="194" font-size="10" font-weight="600" fill="#191a1b" text-anchor="middle" dominant-baseline="central">S1 문제 제기 (550px · Light)</text><rect x="394" y="208" width="218" height="26" rx="4" fill="#c3f150"/><text x="503" y="221" font-size="10" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">S2 Pin 트랙 (3,672px · zoom 1.0)</text><rect x="394" y="238" width="218" height="20" rx="4" fill="#1e293b"/><text x="503" y="248" font-size="10" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">S3~S8 이유·멤버스·영상</text><rect x="394" y="262" width="218" height="20" rx="4" fill="#e9eaee"/><text x="503" y="272" font-size="10" font-weight="600" fill="#191a1b" text-anchor="middle" dominant-baseline="central">S9~S13 TIP·FAQ·푸터</text><rect x="620" y="128" width="5" height="52" rx="2.5" fill="#b6f803"/><rect x="382" y="294" width="250" height="32" rx="16" fill="#b6f803"/><text x="507" y="310" font-size="10.5" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">플로팅 CTA · absolute bottom-0 z-40</text><text x="340" y="376" font-size="10" fill="currentColor" text-anchor="middle" dominant-baseline="central">1440×900 실측 기준 · 모바일(390px)에서는 좌측 &lt;aside&gt;가 숨겨지고 우측 칼럼만 zoom 1.083으로 노출</text></svg></div>

### 2. 360px 기준 설계 + CSS `zoom` 비례 스케일링

모바일과 데스크톱(440px 칼럼)에서 동일한 비율을 유지하려고 **360px 캔버스에 `zoom`을 곱하는 방식**을 쓴다.

- 데스크톱 (`440px`): `width: 360px; zoom: 1.22222;` (`440 / 360`)
- 모바일 (`390px`): `width: 360px; zoom: 1.08333;` (`390 / 360`)
- **역보정 예외**: `position: sticky` 핀 구간(Section 2)과 YouTube `<iframe>` 섹션(Section 8)에는 `zoom: 0.818182` (`360 / 440`)를 걸어 실질 배율 `1.0×`로 되돌린다. `zoom`과 `sticky` 또는 cross-origin `<iframe>`이 겹칠 때 생기는 좌표 오차를 피하기 위한 우회다.

### 3. 2,110px 스크롤 핀(Pin) 스토리텔링과 수학 곡선

스크롤해도 화면이 넘어가지 않고 멈춘 채 이야기만 전환되는 구간의 정체는 **`position: sticky; top: 0` 스테이지 + `2,110px` 높이의 빈 스페이서(`spacer`)** 조합이다. CSS `scroll-timeline`, Lottie, WebGL 없이 순수 스크롤 오프셋 계산과 보간(Lerp)으로 구현되어 있다.

- **구간 구조 (`scrollTop = 1,436.10px ~ 3,546.10px`, `offset = 0 ~ 2,110px`)**:
  1. **`0 ~ 160px` (초기 정지)**: 중앙 `220px` 라임 원(`scale(2)`), 내부 회색 원(`110px`, `scale(2)`), 첫 번째 카피(`"그래서 탄생했습니다"`)를 유지한다.
  2. **`160 ~ 560px` (원 확장 — `easeInOutQuad`)**: 정규화 값 `t = (offset - 160) / 400`에 `easeInOutQuad`를 적용해 외곽 라임 원을 `scale(2)`에서 **`scale(4.07068)`**까지 키워 `440×780` 대각선(`≈ 895.5px`)을 채우고, 내부 원은 `opacity: 1 → 0`으로 사라진다.
  3. **`400 ~ 1,610px` (3단계 선형 크로스페이드)**:
     - 텍스트 1 페이드아웃: `400 ~ 560px`
     - 텍스트 2 페이드인(`560 ~ 720px`) → 유지(`720 ~ 970px`) → 페이드아웃(`970 ~ 1,290px`)
     - 텍스트 3(브랜드 로고 + 설명) 페이드인(`1,290 ~ 1,610px`) → 유지(`1,610 ~ 2,110px`) 후 언핀(Unpin)
- **부드러운 정착감**: 스크롤을 멈춰도 즉각 끊기지 않고 약 `0.9 ~ 1.1초`에 걸쳐 목표값으로 수렴하는 **Lerp(선형 보간)**가 적용되어 있으며, 위로 스크롤하면 정확히 역재생된다.

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 390" width="680" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="section.story 3,672px의 DOM 구조와 2,110px 핀 구간 동안 진행되는 4단계 원 확장 및 텍스트 전환 타임라인" font-family="Pretendard,system-ui,-apple-system,'Segoe UI','Noto Sans KR',sans-serif"><title>2,110px 스크롤 핀 DOM 구조 및 4단계 타임라인</title><defs><marker id="d2-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker><clipPath id="d2-c2"><rect x="186" y="160" width="146" height="162" rx="10"/></clipPath></defs><text x="340" y="18" font-size="12" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">section.story (총 3,672px) — Sticky 스테이지 + 빈 Spacer 구조</text><rect x="24" y="40" width="168" height="68" rx="8" fill="#c3f150" stroke="#131415" stroke-width="1.3"/><text x="108" y="60" font-size="11" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">div.sticky.top-0</text><text x="108" y="78" font-size="10.5" font-weight="600" fill="#131415" text-anchor="middle" dominant-baseline="central">Stage (780px)</text><text x="108" y="95" font-size="9.5" fill="#191a1b" text-anchor="middle" dominant-baseline="central">뷰포트 y=0 고정</text><rect x="198" y="40" width="132" height="68" rx="8" fill="#f4f5f8" stroke="#64748b" stroke-width="1.2"/><text x="264" y="60" font-size="11" font-weight="700" fill="#191a1b" text-anchor="middle" dominant-baseline="central">Child B (782px)</text><text x="264" y="78" font-size="10" fill="#55585d" text-anchor="middle" dominant-baseline="central">정적 화이트 섹션</text><text x="264" y="95" font-size="9.5" fill="#55585d" text-anchor="middle" dominant-baseline="central">언핀 후 노출</text><rect x="336" y="40" width="320" height="68" rx="8" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6 4"/><text x="496" y="60" font-size="11" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">div.spacer (2,110px 빈 스크롤 트랙)</text><text x="496" y="78" font-size="10" fill="currentColor" text-anchor="middle" dominant-baseline="central">scrollTop 1,436 → 3,546px</text><text x="496" y="95" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">이 높이만큼 내려도 Stage는 화면에 고정됨</text><text x="340" y="126" font-size="10" font-weight="600" fill="currentColor" text-anchor="middle" dominant-baseline="central">offset = scrollTop - 1,436.10  (0 → 2,110px)</text><line x1="24" y1="144" x2="656" y2="144" stroke="#94a3b8" stroke-opacity="0.4"/><rect x="24" y="160" width="146" height="162" rx="10" fill="#f4f5f8" stroke="#64748b" stroke-width="1.2"/><circle cx="97" cy="241" r="46" fill="#c3f150"/><circle cx="97" cy="241" r="24" fill="#f4f5f8"/><text x="97" y="234" font-size="11" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">그래서</text><text x="97" y="250" font-size="11" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">탄생했습니다</text><text x="97" y="338" font-size="10.5" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">① 0 ~ 160px</text><text x="97" y="354" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">초기 정지 · scale(2)</text><rect x="186" y="160" width="146" height="162" rx="10" fill="#f4f5f8" stroke="#64748b" stroke-width="1.2"/><g clip-path="url(#d2-c2)"><circle cx="259" cy="241" r="68" fill="#c3f150"/><circle cx="259" cy="241" r="54" fill="none" stroke="#131415" stroke-width="1" stroke-dasharray="3 3" stroke-opacity="0.45"/><circle cx="259" cy="241" r="22" fill="#f4f5f8" fill-opacity="0.45"/></g><text x="259" y="234" font-size="10.5" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">원 확장 (400px)</text><text x="259" y="252" font-size="9.5" fill="#191a1b" text-anchor="middle" dominant-baseline="central">t1 아웃: 400~560</text><text x="259" y="338" font-size="10.5" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">② 160 ~ 560px</text><text x="259" y="354" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">easeInOutQuad · →4.07</text><rect x="348" y="160" width="146" height="162" rx="10" fill="#c3f150" stroke="#131415" stroke-width="1.2"/><text x="421" y="230" font-size="12" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">신경 꺼도 되는</text><text x="421" y="248" font-size="12" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">새로운 통신</text><rect x="373" y="272" width="96" height="20" rx="10" fill="#131415" fill-opacity="0.12"/><text x="421" y="282" font-size="9" font-weight="600" fill="#131415" text-anchor="middle" dominant-baseline="central">유지 720 ~ 970px</text><text x="421" y="338" font-size="10.5" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">③ 560 ~ 1,290px</text><text x="421" y="354" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">선형 인/아웃 · 카피 2</text><rect x="510" y="160" width="146" height="162" rx="10" fill="#c3f150" stroke="#131415" stroke-width="1.2"/><text x="583" y="220" font-size="19" font-weight="900" fill="#131415" text-anchor="middle" dominant-baseline="central">zzz zzz</text><text x="583" y="248" font-size="10" font-weight="600" fill="#131415" text-anchor="middle" dominant-baseline="central">신경 끌 자유</text><text x="583" y="264" font-size="9.5" fill="#191a1b" text-anchor="middle" dominant-baseline="central">브랜드 소개 노출</text><rect x="536" y="282" width="94" height="20" rx="10" fill="#131415"/><text x="583" y="292" font-size="9" font-weight="600" fill="#b6f803" text-anchor="middle" dominant-baseline="central">언핀 → Child B</text><text x="583" y="338" font-size="10.5" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">④ 1,290 ~ 2,110px</text><text x="583" y="354" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">선형 인 · 유지 후 언핀</text><line x1="171" y1="241" x2="184" y2="241" stroke="#64748b" stroke-width="1.5" marker-end="url(#d2-a)"/><line x1="333" y1="241" x2="346" y2="241" stroke="#64748b" stroke-width="1.5" marker-end="url(#d2-a)"/><line x1="495" y1="241" x2="508" y2="241" stroke="#64748b" stroke-width="1.5" marker-end="url(#d2-a)"/><text x="340" y="378" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">Lerp 보간으로 스크롤 정지 후 약 0.9~1.1초 내 수렴 · 위로 스크롤 시 완전 역재생</text></svg></div>

```js
const easeInOutQuad = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);
const clamp = (v, min, max) => Math.min(max, Math.max(min, v));
const lin = (offset, start, end) => clamp((offset - start) / (end - start), 0, 1);

function computeTargets(offset) {
  const e = easeInOutQuad(lin(offset, 160, 560));
  return {
    scale: 2 + 2.07068 * e,
    innerOpacity: 1 - e,
    t1: offset < 400 ? 1 : 1 - lin(offset, 400, 560),
    t2: offset < 560 ? 0 : offset < 720 ? lin(offset, 560, 720) : offset < 970 ? 1 : 1 - lin(offset, 970, 1290),
    t3: offset < 1290 ? 0 : lin(offset, 1290, 1610),
  };
}
```

### 4. 제로 높이 스티키 헤더(`h-0`), 프로스트 글라스 & 테마 스위칭

- `<header class="sticky top-0 z-20 h-0 pointer-events-none">`: 높이를 `0`으로 두어 첫 화면 히어로 이미지 위에 여백 없이 겹쳐 시작한다.
- **글라스모피즘 (`scrollTop > 56px`)**: `backdrop-filter: blur(8px) saturate(150%)`, `background-color: color-mix(in oklab, #ffffff 10%, transparent)`.
- **섹션별 자동 테마 스위칭**: 어두운 섹션(`#0e0f05`) 위에서는 화이트 로고·아이콘, 밝은 섹션(`#ffffff`, `#f4f5f8`, 라임) 위에서는 다크 로고·아이콘(`#191a1b`)으로 전환된다.
- **햄버거 드로어**: 슬라이드 트랜지션 없이 조건부 마운트·언마운트로 즉각 열리고 닫히며, `#141414a6` 딤 백드롭을 뷰포트 전체에 깐다.

### 5. `scrollTop = 120px` 바통 터치 & 단일 열림 FAQ 아코디언

- **히어로 스크롤 유도 필**: `opacity = max(0, 1 - scrollTop / 120)`으로 사라지다가 `120px` 이상에서 언마운트된다.
- **하단 플로팅 CTA**: **`scrollTop >= 120px`**부터 우측 칼럼 하단(`position: absolute; bottom: 0; z-index: 40`)에 고정 노출된다.
- **FAQ 아코디언**: JavaScript 높이 측정 없이 **CSS Grid Row 트릭**으로 8개 항목 중 하나만 열리게 구현했다.

```css
.accordion-panel {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.3s cubic-bezier(0, 0, 0.2, 1);
}
.accordion-item.open .accordion-panel {
  grid-template-rows: 1fr;
}
.accordion-panel > div {
  overflow: hidden;
}
```

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 315" width="680" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="scrollTop 위치에 따른 14개 섹션 배경, Header 테마와 글라스 효과, 스크롤 필 페이드아웃, 하단 플로팅 CTA 바통 터치 상태 머신" font-family="Pretendard,system-ui,-apple-system,'Segoe UI','Noto Sans KR',sans-serif"><title>scrollTop 상태 머신: 섹션 · Header · 스크롤 필 · CTA</title><text x="340" y="18" font-size="12" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">scrollTop 상태 머신 — 섹션 배경 · Header · 스크롤 필 · CTA (1440×900)</text><text x="134" y="42" font-size="9" font-weight="600" fill="currentColor" text-anchor="middle" dominant-baseline="central">0</text><text x="166" y="42" font-size="9" font-weight="700" fill="#2563eb" text-anchor="middle" dominant-baseline="central">56</text><text x="194" y="42" font-size="9" font-weight="700" fill="#dc2626" text-anchor="middle" dominant-baseline="central">120</text><text x="250" y="42" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">886</text><text x="335" y="42" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">1.4k~3.5k</text><text x="376" y="42" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">5.1k</text><text x="464" y="42" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">9.3k</text><text x="496" y="42" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">9.6k</text><text x="556" y="42" font-size="9" fill="currentColor" text-anchor="middle" dominant-baseline="central">11.9k</text><text x="652" y="42" font-size="9" fill="currentColor" text-anchor="end" dominant-baseline="central">14.1k px</text><text x="122" y="77" font-size="11" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">섹션 배경</text><rect x="134" y="56" width="116" height="42" rx="4" fill="#0e0f05" stroke="#475569" stroke-width="0.8"/><text x="192" y="77" font-size="9.5" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">S0 Hero (Dark)</text><rect x="250" y="56" width="44" height="42" rx="4" fill="#f4f5f8" stroke="#94a3b8" stroke-width="0.8"/><text x="272" y="77" font-size="9.5" font-weight="600" fill="#191a1b" text-anchor="middle" dominant-baseline="central">S1</text><rect x="294" y="56" width="82" height="42" rx="4" fill="#c3f150" stroke="#131415" stroke-width="0.8"/><text x="335" y="77" font-size="9.5" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">S2 Pin · Lime</text><rect x="376" y="56" width="88" height="42" rx="4" fill="#0e0f05" stroke="#475569" stroke-width="0.8"/><text x="420" y="77" font-size="9.5" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">S3~S5 (#1~3)</text><rect x="464" y="56" width="32" height="42" rx="4" fill="#f4f5f8" stroke="#94a3b8" stroke-width="0.8"/><text x="480" y="77" font-size="9" font-weight="600" fill="#191a1b" text-anchor="middle" dominant-baseline="central">S6</text><rect x="496" y="56" width="60" height="42" rx="4" fill="#0e0f05" stroke="#475569" stroke-width="0.8"/><text x="526" y="77" font-size="9.5" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">S7~S8</text><rect x="556" y="56" width="104" height="42" rx="4" fill="#f4f5f8" stroke="#94a3b8" stroke-width="0.8"/><text x="608" y="77" font-size="9.5" font-weight="600" fill="#191a1b" text-anchor="middle" dominant-baseline="central">S9~S13 FAQ·푸터</text><text x="122" y="133" font-size="11" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">Header</text><rect x="134" y="112" width="32" height="42" rx="4" fill="#334155" fill-opacity="0.22" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 2"/><text x="150" y="133" font-size="9" font-weight="600" fill="currentColor" text-anchor="middle" dominant-baseline="central">투명</text><rect x="166" y="112" width="84" height="42" rx="4" fill="#1e293b"/><text x="208" y="133" font-size="9.5" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">Glass · White</text><rect x="250" y="112" width="126" height="42" rx="4" fill="#e9eaee" stroke="#94a3b8" stroke-width="0.8"/><text x="313" y="133" font-size="9.5" font-weight="700" fill="#191a1b" text-anchor="middle" dominant-baseline="central">Glass · Dark 로고</text><rect x="376" y="112" width="88" height="42" rx="4" fill="#1e293b"/><text x="420" y="133" font-size="9.5" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">Glass · White</text><rect x="464" y="112" width="32" height="42" rx="4" fill="#e9eaee" stroke="#94a3b8" stroke-width="0.8"/><text x="480" y="133" font-size="9" font-weight="700" fill="#191a1b" text-anchor="middle" dominant-baseline="central">Dark</text><rect x="496" y="112" width="60" height="42" rx="4" fill="#1e293b"/><text x="526" y="133" font-size="9.5" font-weight="600" fill="#ffffff" text-anchor="middle" dominant-baseline="central">White</text><rect x="556" y="112" width="104" height="42" rx="4" fill="#e9eaee" stroke="#94a3b8" stroke-width="0.8"/><text x="608" y="133" font-size="9.5" font-weight="700" fill="#191a1b" text-anchor="middle" dominant-baseline="central">Glass · Dark 로고</text><text x="122" y="187" font-size="11" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">스크롤 필</text><rect x="134" y="168" width="60" height="38" rx="4" fill="#fef08a" stroke="#ca8a04" stroke-width="1"/><text x="164" y="187" font-size="9" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">1→0 페이드</text><rect x="194" y="168" width="466" height="38" rx="4" fill="#334155" fill-opacity="0.22" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="427" y="187" font-size="9.5" font-weight="600" fill="currentColor" text-anchor="middle" dominant-baseline="central">언마운트 (display: none)</text><text x="122" y="239" font-size="11" font-weight="700" fill="currentColor" text-anchor="end" dominant-baseline="central">플로팅 CTA</text><rect x="134" y="220" width="60" height="38" rx="4" fill="#334155" fill-opacity="0.22" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="164" y="239" font-size="9.5" font-weight="600" fill="currentColor" text-anchor="middle" dominant-baseline="central">숨김</text><rect x="194" y="220" width="466" height="38" rx="4" fill="#b6f803" stroke="#131415" stroke-width="1"/><text x="427" y="239" font-size="10.5" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">마운트 고정 (z-40 · #b6f803 · 120px 이상 전 구간 유지)</text><path d="M166,49 V56 M166,98 V112 M166,154 V168 M166,206 V220 M166,258 V266" stroke="#2563eb" stroke-width="1.6" stroke-dasharray="3 2"/><path d="M194,49 V56 M194,98 V112 M194,154 V168 M194,206 V220 M194,258 V266" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="3 2"/><text x="166" y="274" font-size="8.5" font-weight="700" fill="#2563eb" text-anchor="middle" dominant-baseline="central">56px</text><text x="194" y="274" font-size="8.5" font-weight="700" fill="#dc2626" text-anchor="middle" dominant-baseline="central">120px</text><text x="340" y="294" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">56px: 글라스(blur 8px) 활성화  ·  120px: 필 종료 ↔ 하단 CTA 바통 터치  ·  가로 폭은 이해를 돕는 비선형 눈금</text></svg></div>

### 6. 하이브리드 렌더링 전략 & 디자인 토큰

| 구분 | 관찰된 설계 |
| --- | --- |
| 하이브리드 렌더링 | 화보·그라데이션 카드가 결합된 강점 섹션(Reason #1~3, 멤버스)은 `@2x/@3x` WebP 통이미지로 해상도를 고정하고, 표·아코디언·브러시 밑줄(SVG)·헤더·CTA는 라이브 DOM으로 구현 |
| 컬러 토큰 | 네온 라임 `#b6f803`(Primary Accent), `#c3f150`(Highlight Brush), `#88d305`(Text Accent) / 다크 `#0e0f05`, `#131415` / 라이트 `#ffffff`, `#f4f5f8`, `#e9eaee` / 텍스트 `#191a1b`, `#55585d`, `#6f737b` |
| 타이포그래피 | 브랜드 디스플레이 `KT Flow`(`100`, `500`, `700`, `900`) + 본문·UI `Pretendard`(`100~900`), `cqw` + `clamp()` 반응형 헤더 높이 |

---

## 클린룸 데모(zzz zzz) 구현과 QA에서 잡은 6가지 함정

<div class="diagram"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 340" width="680" style="display:block;margin:20px auto;max-width:100%;height:auto" role="img" aria-label="클린룸 데모의 4단계 Z-Index 레이어 스택과 4개의 순수 Vanilla JS 이벤트 및 상태 파이프라인" font-family="Pretendard,system-ui,-apple-system,'Segoe UI','Noto Sans KR',sans-serif"><title>Z-Index 레이어 스택 및 클린룸 데모 데이터 흐름</title><defs><marker id="d4-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#64748b"/></marker></defs><text x="166" y="20" font-size="12" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">Z-Index 레이어 스택 (아래 → 위)</text><rect x="24" y="44" width="284" height="52" rx="10" fill="#dc2626"/><text x="166" y="63" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">z-10001 · 전역 모달 포털</text><text x="166" y="81" font-size="9.5" fill="#fee2e2" text-anchor="middle" dominant-baseline="central">가입 안내 · 채팅상담 다이얼로그</text><rect x="24" y="110" width="284" height="52" rx="10" fill="#b6f803" stroke="#131415" stroke-width="1"/><text x="166" y="129" font-size="11" font-weight="700" fill="#131415" text-anchor="middle" dominant-baseline="central">z-40 · 하단 플로팅 CTA</text><text x="166" y="147" font-size="9.5" fill="#191a1b" text-anchor="middle" dominant-baseline="central">드로어 오픈 시 숨김 처리 (겹침 방지)</text><rect x="24" y="176" width="284" height="64" rx="10" fill="#1e293b"/><text x="166" y="196" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">z-20 · &lt;header&gt; &amp; 드로어</text><text x="166" y="214" font-size="9.5" fill="#cbd5e1" text-anchor="middle" dominant-baseline="central">sticky h-0 · 백드롭(#141414a6)</text><text x="166" y="229" font-size="9" fill="#94a3b8" text-anchor="middle" dominant-baseline="central">백드롭 z-index: -10 (헤더 스택 내부)</text><rect x="24" y="254" width="284" height="52" rx="10" fill="#f4f5f8" stroke="#64748b" stroke-width="1.2"/><text x="166" y="273" font-size="11" font-weight="700" fill="#191a1b" text-anchor="middle" dominant-baseline="central">z-0 (auto) · &lt;main&gt; 본문</text><text x="166" y="291" font-size="9.5" fill="#55585d" text-anchor="middle" dominant-baseline="central">Hero · S1 · S2 Pin · FAQ · Footer</text><line x1="336" y1="24" x2="336" y2="308" stroke="#94a3b8" stroke-opacity="0.45" stroke-dasharray="5 4"/><text x="508" y="20" font-size="12" font-weight="700" fill="currentColor" text-anchor="middle" dominant-baseline="central">Vanilla JS 반응형 파이프라인</text><rect x="356" y="48" width="90" height="44" rx="8" fill="#2563eb"/><text x="401" y="70" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">main.scroll</text><line x1="446" y1="70" x2="459" y2="70" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="462" y="48" width="88" height="44" rx="8" fill="#0f766e"/><text x="506" y="63" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">target(off)</text><text x="506" y="79" font-size="8.5" fill="#ccfbf1" text-anchor="middle" dominant-baseline="central">easeInOutQuad</text><line x1="550" y1="70" x2="563" y2="70" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="566" y="48" width="94" height="44" rx="8" fill="#1e293b"/><text x="613" y="63" font-size="9.5" font-weight="700" fill="#b6f803" text-anchor="middle" dominant-baseline="central">rAF Lerp k=0.2</text><text x="613" y="79" font-size="8.5" fill="#e5e7eb" text-anchor="middle" dominant-baseline="central">op≤0.03 숨김</text><rect x="356" y="116" width="90" height="44" rx="8" fill="#2563eb"/><text x="401" y="138" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">main.scroll</text><line x1="446" y1="138" x2="459" y2="138" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="462" y="116" width="102" height="44" rx="8" fill="#0f766e"/><text x="513" y="131" font-size="9.5" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">elementFromPoint</text><text x="513" y="147" font-size="8.5" fill="#ccfbf1" text-anchor="middle" dominant-baseline="central">헤더 아래 요소</text><line x1="564" y1="138" x2="575" y2="138" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="578" y="116" width="82" height="44" rx="8" fill="#1e293b"/><text x="619" y="131" font-size="9.5" font-weight="700" fill="#b6f803" text-anchor="middle" dominant-baseline="central">.hbar 테마</text><text x="619" y="147" font-size="8.5" fill="#e5e7eb" text-anchor="middle" dominant-baseline="central">dark / glass</text><rect x="356" y="184" width="90" height="44" rx="8" fill="#2563eb"/><text x="401" y="206" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">range input</text><line x1="446" y1="206" x2="459" y2="206" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="462" y="184" width="88" height="44" rx="8" fill="#0f766e"/><text x="506" y="199" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">tiers 탐색</text><text x="506" y="215" font-size="8.5" fill="#ccfbf1" text-anchor="middle" dominant-baseline="central">0~150GB 11단</text><line x1="550" y1="206" x2="563" y2="206" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="566" y="184" width="94" height="44" rx="8" fill="#1e293b"/><text x="613" y="199" font-size="9.5" font-weight="700" fill="#b6f803" text-anchor="middle" dominant-baseline="central">포인트 계산</text><text x="613" y="215" font-size="8.5" fill="#e5e7eb" text-anchor="middle" dominant-baseline="central">테이블 행 강조</text><rect x="356" y="252" width="102" height="44" rx="8" fill="#2563eb"/><text x="407" y="274" font-size="9.5" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">ResizeObserver</text><line x1="458" y1="274" x2="470" y2="274" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="473" y="252" width="86" height="44" rx="8" fill="#0f766e"/><text x="516" y="267" font-size="9.5" font-weight="700" fill="#ffffff" text-anchor="middle" dominant-baseline="central">colW / 360</text><text x="516" y="283" font-size="8.5" fill="#ccfbf1" text-anchor="middle" dominant-baseline="central">실시간 배율</text><line x1="559" y1="274" x2="570" y2="274" stroke="#64748b" stroke-width="1.5" marker-end="url(#d4-a)"/><rect x="573" y="252" width="87" height="44" rx="8" fill="#1e293b"/><text x="616" y="267" font-size="9.5" font-weight="700" fill="#b6f803" text-anchor="middle" dominant-baseline="central">--z 갱신</text><text x="616" y="283" font-size="8.5" fill="#e5e7eb" text-anchor="middle" dominant-baseline="central">CSS zoom 반영</text><text x="508" y="322" font-size="9.5" fill="currentColor" text-anchor="middle" dominant-baseline="central">※ 외부 라이브러리 0개 — 순수 브라우저 API만으로 동작</text></svg></div>

원본 소스·이미지·폰트를 쓰지 않고 가상 브랜드 `zzz zzz`, 순수 CSS/SVG, `Pretendard`, 그리고 인터랙티브 **데이터 사용량별 포인트 환급 슬라이더(11단계)**를 더해 Vanilla HTML/CSS/JS로 재구현했다. 실제 브라우저(`1440×900`)로 스크롤·클릭 QA를 돌리면서 잡은 6가지 함정은 다음과 같다.

1. **`#top` ID와 `window.top` 전역 충돌 버그**
   - `<button id="top">`을 두고 JS에서 `top.classList.toggle(...)`을 부르면 전역 객체 `window.top`이 먼저 잡혀 `TypeError`가 난다.
   - **해결**: 항상 `document.getElementById('top')`처럼 명시적으로 DOM을 조회한다.
2. **Lerp 감쇠 잔상(텍스트 겹침)**
   - Lerp 계수(`k = 0.14`)가 낮으면 이전 카피의 `opacity`가 `0.09`쯤 남아 다음 카피 뒤에 비친다.
   - **해결**: 계수를 `0.2`로 높이고 `opacity <= 0.03`일 때 `visibility: hidden`으로 컷오프했다.
3. **고정 높이 스테이지(`780px`)가 `900px` 뷰포트에서 만드는 하단 흰 띠**
   - `360px` 모바일 비율(`aspect-ratio: 360/725` 히어로, `height: 780px` 스테이지)을 그대로 두면 `1440×900` 데스크톱에서 아래 `120px`에 다음 흰 섹션이 비친다.
   - **해결**: 히어로는 `min-height: calc(100svh / var(--z, 1))`, 핀 스테이지는 `height: max(780px, 100svh)`로 보정했다.
4. **점프 스크롤 시 헤더 테마 어긋남 & 라임 배경 대비**
   - 단순 `getBoundingClientRect()` 루프는 빠른 스크롤이나 스티키 구간에서 테마가 엇갈리기 쉽고, 라임 배경 위 연두색 포인트 로고는 대비가 낮다.
   - **해결**: `document.elementFromPoint(colCenterX, mainTop + 32)?.closest('[data-theme]')`로 헤더 바로 아래 요소를 판별하고, `.hbar.dark`에서는 포인트 컬러도 `#191a1b`로 통일했다.
5. **드로어 딤 백드롭(`z-20`) vs 플로팅 CTA(`z-40`) 레이어 충돌**
   - `<header>` 스택 컨텍스트(`z-20`) 안에 백드롭이 있고 CTA(`z-40`)가 바깥에 있으면, 메뉴를 열었을 때 어두운 배경 위로 라임 버튼만 뜬다.
   - **해결**: 드로어가 열릴 때는 CTA를 숨기거나 스택 컨텍스트를 분리한다.
6. **한글 어절 깨짐**
   - 좁은 모바일 폭(`360px` base)에서 `"통신이 아니 / 니까!"`처럼 단어가 잘렸다.
   - **해결**: `body { word-break: keep-all; }`을 전역 적용했다.

---

## 핵심 배울 점

1. **전부를 움직이지 않는다 — 선택과 집중**: `15,000px`가 넘는 페이지 전체에 3D나 패럴랙스를 도배하지 않았다. 브랜드 핵심을 말하는 **단 하나의 `2,110px` 핀 구간**에만 시선을 가두고, 나머지는 고대비 타이포그래피와 정돈된 리듬으로 속도감을 살렸다.
2. **모바일 퍼스트 서비스의 PC 여백 활용법**: 앱 가입 중심 서비스는 데스크톱에서 억지로 3단 그리드로 늘리기보다, `440px` 모바일 프레임을 유지하고 남은 좌측 여백을 QR·스토어 전환 패널로 쓰는 편이 구현 비용과 전환율 모두에 유리하다.
3. **스크롤 애니메이션은 순수 함수로 분리한다**: `IntersectionObserver` 일회성 토글은 위로 되돌아갈 때 어색해진다. `clamp` + `lin` + `ease` 순수 함수로 `offset → target`을 계산하고 `rAF` Lerp로 보간해야 양방향 스크롤이 자연스럽다.
4. **CSS `zoom`의 양면성**: 시안(`360px`) 수치를 그대로 확대하는 생산성은 높지만, `sticky` 컨테이너·`iframe`·좌표 API와 만날 때 역보정 비용이 생긴다.

---

## 나중에 이런 느낌을 낼 때 참고할 레퍼런스

### 국내 레퍼런스
- **토스(Toss) / 토스뱅크 / 토스증권 랜딩**: 큰 한글 타이포그래피(`keep-all`), 스크롤 핀 스토리텔링, 직관적인 카드 UI.
- **당근 · 카카오페이 · 카카오뱅크 웹 캠페인**: 모바일 앱 화면을 중앙·우측에 두고 PC 여백에 QR·설치 가이드를 고정하는 스플릿 셸 구조.
- **현대카드 · 29CM 브랜드 캠페인**: 네온 컬러와 다크·화이트 고대비 전환, 굵은 디스플레이 폰트와 브러시 포인트.

### 글로벌 레퍼런스 & 탐색 키워드
- **Apple Product Pages (iPhone / AirPods)**: Sticky + Spacer 기반 스크롤 핀 스토리텔링의 기본형.
- **Stripe · Linear · Vercel · Raycast**: 다크 배경 위 미세한 `1px` 보더(`#ffffff1f`), 프로스트 글라스 헤더, 시맨틱 컬러 토큰 설계.
- **갤러리**: Awwwards, Godly.website, Mobbin, Lapa Ninja
- **검색 키워드**: `scrollytelling landing page`, `sticky scroll sequence`, `mobile-first desktop split layout`, `high-contrast neon lime dark UI`, `frosted glass sticky header`

---

## 익혀두면 좋은 핵심 스킬 체크리스트

### CSS
- **`position: sticky` + Spacer 트랙**: 조상 요소에 `overflow: hidden`이 있으면 sticky가 깨지므로 `overflow-x: clip`을 쓰는 습관.
- **Container Queries (`cqw`) & `clamp()`**: 부모 칼럼 폭에 비례한 유동 헤더·메뉴 크기.
- **동적 뷰포트 단위 (`svh`, `dvh`)**: 주소창 변화나 데스크톱 높이 차이로 생기는 빈 틈 방지.
- **`backdrop-filter` & `color-mix()`**: 반투명 유리 헤더와 미세 경계선.
- **CSS Grid Row 아코디언 (`0fr ↔ 1fr`)**: JS 높이 측정 없는 부드러운 개폐.
- **Primitive → Semantic 디자인 토큰 계층화**: 원시 색상 토큰을 역할 토큰(`--fill-accent-primary`, `--text-primary`)으로 분리.

### JavaScript / 모션
- **스크롤 정규화 수학**: `clamp`, 선형 보간(`lin`), Easing(`easeInOutQuad`)으로 구간을 `0..1`로 정규화.
- **`requestAnimationFrame` + Lerp 댐핑**: `current += (target - current) * k`로 스크롤 떨림 제거.
- **GPU 합성 속성 우선**: `top`/`height`/`width` 대신 `transform`과 `opacity`만 애니메이션해 60fps 유지.
- **`ResizeObserver` & `{ passive: true }`**: 리사이즈 대응과 스크롤 성능 최적화.

### UX / QA
- **`elementFromPoint` 기반 동적 명도 대비 전환**: 섹션 배경이 바뀔 때도 내비게이션 가독성 유지.
- **`z-index` 스택 컨텍스트 설계**: 헤더, 드로어 백드롭, 플로팅 CTA, 전역 모달 포털 계층 분리.
- **다중 뷰포트 실측 QA**: 최소 `1440×900`(PC)과 `390×844`(모바일) 양쪽에서 핀 시작·종료와 잘림 확인.

---

## 사용된 모듈 & 실무 추천 스택

### 1. 원본 사이트 vs 클린룸 데모 비교

| 항목 | 원본 사이트 (`napnap.co.kr`) 실측 | 클린룸 데모 (`zzz zzz`) |
| --- | --- | --- |
| 프레임워크 | Next.js + React (App Router 구조) | Zero-dependency Vanilla HTML / CSS / JS |
| 스타일링 | Tailwind CSS v4 (`@theme`, OKLab `color-mix`, `cqw`) | 순수 CSS 변수 + Container Queries |
| 스크롤 / 모션 | Lottie · GSAP · `scroll-timeline` 미사용 — JS 스크롤 오프셋 + Lerp + CSS `grid-rows` | `requestAnimationFrame` Lerp + 순수 함수 + CSS Grid Row |
| 폰트 | `KT Flow` + `Pretendard` (`.woff2`) | `Pretendard` CDN + `word-break: keep-all` |
| 에셋 | `@2x/@3x` WebP 화보 + 인라인 SVG + YouTube Iframe API | 순수 CSS 그라데이션·도형 + 인라인 SVG |

### 2. 실무(React/Next.js)에서 재구현할 때 추천하는 모듈

| 목적 | 추천 모듈 | 실무 적용 포인트 (`<main>` 내부 스크롤 시) |
| --- | --- | --- |
| React 스크롤 모션 | `motion` (구 `framer-motion`) | `useScroll({ container: mainRef, target: storyRef })` + `useTransform` + `useSpring`으로 2,110px 핀 + Lerp를 선언적으로 구현 |
| 복잡한 타임라인·핀 | `gsap` + `ScrollTrigger` | 다중 섹션 핀 시퀀스에 강점. 내부 `<main>` 스크롤 시 `scroller: mainRef.current` 지정 필수 |
| 관성 스크롤 | `lenis` | `new Lenis({ wrapper: mainEl, content: contentEl })`로 우측 칼럼만 부드럽게 스크롤 |
| 스타일 & 토큰 | `tailwindcss` v4 + `clsx` + `tailwind-merge` | `cqw`, `svh`, `inset-ring`, `backdrop-saturate` 등 모던 CSS 유틸리티 즉시 활용 |
| 접근성 UI | `@radix-ui/react-accordion`, `react-dialog` (`shadcn/ui`) | 키보드 내비게이션과 ARIA가 보장된 단일 열림 아코디언·드로어 |
| 이미지 / 아이콘 | `next/image` + `lucide-react` | `@2x/@3x` WebP 자동 최적화와 균일한 스트로크 SVG 아이콘 |

---

## 정리 3줄

- `napnap.co.kr`은 Lottie·GSAP 없이 **`<main>` 독립 스크롤 셸, 360px `zoom` 스케일링, 단 하나의 `2,110px` sticky+Lerp 핀 구간**으로 높은 완성도를 만든다.
- 클린룸 재구현 QA에서는 `window.top` 충돌, Lerp 잔상 컷오프, `100svh` 하단 여백, `elementFromPoint` 테마 전환, 백드롭 vs CTA `z-index`, `word-break: keep-all` 같은 디테일이 체감 품질을 갈랐다.
- 다음 랜딩 페이지를 만들 때도 라이브러리부터 고르기 전에 **스크롤 컨테이너·핀 구간 수식·헤더/CTA 상태 머신**을 수치로 먼저 설계하는 편이 낫다.
