#!/usr/bin/env python3
"""videos/index.html 을 만든다. 영상을 추가하면 ITEMS 에 한 줄 넣고 다시 실행."""
import os, html
G = {'hand': '손그림·회화', 'three': '3D', 'info': '설명·그래픽', 'retro': '레트로·아트'}
# (파일이름, 제목, 분류, 한 줄 설명, 도구, 소스). 소스가 저장소에 없으면 None
ITEMS = [
 ('01-watercolor', '수채화 호수', 'hand', '번지는 물감, 종이 질감, 물 위 반영', 'Python', '2d/watercolor.py'),
 ('02-painting', '움직이는 회화 밤마을', 'hand', '붓 자국이 흐르는 유화풍 밤 풍경', 'Python', '2d/painting.py'),
 ('03-sketch', '스케치 골목', 'hand', '선이 스스로 그려진 뒤 색이 켜짐', 'Python', '2d/sketch.py'),
 ('04-shapes', '손그림 앱 만들기', 'hand', '손으로 그린 도형으로 설명하기', 'Python', '2d/shapes.py'),
 ('05-pixel', '픽셀아트', 'retro', '낮은 해상도 도트 장면', 'Python', '2d/pixel.py'),
 ('06-glass', '스테인드글라스', 'retro', '납선 유리 조각과 빛', 'Python', '2d/glass.py'),
 ('07-ink', '수묵', 'hand', '먹 번짐과 여백, 낙관', 'Python', '2d/ink.py'),
 ('08-lowpoly', '로우폴리 섬', 'three', '면이 보이는 낮은 다각형 3D (자체 투영)', 'Python', '2d/lowpoly.py'),
 ('09-shadow', '그림자극', 'retro', '빛 앞의 검은 실루엣', 'Python', '2d/shadow.py'),
 ('10-mascot', '캐릭터 IP 콩톡몽', 'three', '씨앗·물방울·구름 캐릭터의 만남', 'Three.js', 'three/mascot.html'),
 ('11-voxel', '복셀 섬', 'three', '정육면체가 떨어져 쌓이는 섬', 'Three.js', 'three/world.js'),
 ('12-brick', '블록 장난감 등대', 'three', '조립 블록이 한 조각씩 올라감', 'Three.js', 'three/world.js'),
 ('13-clay', '클레이 꽃', 'three', '점토 질감의 꽃이 자람', 'Three.js', 'three/world.js'),
 ('14-popup', '종이 팝업북', 'three', '책이 펼쳐지며 마을이 서고 밤이 옴', 'Three.js', 'three/world.js'),
 ('15-infographic', '플랫 인포그래픽', 'info', '물의 순환을 4단계로', 'Python', '2d/g2d.py'),
 ('16-map', '지도 여정', 'info', '가상의 섬 위를 따라가는 경로', 'Python', '2d/g2d.py'),
 ('17-collage', '종이 콜라주', 'info', '찢은 종이가 붙으며 장면 완성', 'Python', '2d/g2d.py'),
 ('18-maths', '수학 애니메이션', 'info', '원(푸리에)으로 하트 그리기', 'Python', '2d/g2d.py'),
 ('19-minimal', '흑백 미니멀', 'info', '선과 점만으로 한 문장 전하기', 'Python', '2d/g2d.py'),
 ('20-synthwave', '신스웨이브 VHS', 'retro', '네온 격자, 줄무늬 해, 테이프 노이즈', 'Python', '2d/g2d.py'),
 ('21-ukiyoe', '우키요에풍 물결', 'retro', '겹물결 무늬와 먼 산', 'Python', '2d/g2d.py'),
 ('22-psychedelic', '60년대 사이키델릭', 'retro', '일렁이는 색띠 포스터', 'Python', '2d/g2d.py'),
 ('23-rubberhose', '러버호스 주전자', 'retro', '1930년대풍 고무관 팔다리 캐릭터', 'Python', '2d/g2d.py'),
 ('24-neobrutal', '네오 브루탈리즘 매거진', 'info', '굵은 테두리와 원색 블록의 잡지 편집', 'Python', '2d/more.py'),
 ('25-cache', '테크 설명: 캐시', 'info', '지연 시간 차이를 움직임으로 비교', 'Python', '2d/more.py'),
 ('26-appdemo', '앱 런칭 데모', 'info', '2.5D 휴대폰 화면 시연 (가상의 앱)', 'Python', '2d/more.py'),
 ('27-isocity', '아이소메트릭 도시', 'three', '작은 도시가 세워지고 낮에서 밤으로', 'Three.js', 'three/more.js'),
 ('28-hologram', '3D 홀로그램 구조도', 'three', '웹 요청이 오가는 길', 'Three.js', 'three/more.js'),
 ('29-diorama', '패럴랙스 디오라마', 'three', '겹겹의 종이 숲과 창문', 'Three.js', 'three/more.js'),
 ('30-papercraft', '종이 분해도: 부엉이', 'three', '흩어진 종이 겹이 하나로 모임', 'Three.js', 'three/more.js'),
 ('31-claude-animation-skills', '커피 한 잔: 모션 그래픽', 'info', '원두가 가루, 물방울, 커피잔으로 이어서 변함', 'Canvas', None),
 ('32-explainer-video', '커피 한 잔: 인포그래픽', 'info', '핸드드립 4단계를 단면도와 시간축으로', 'Canvas', None),
 ('33-lemo-opuscar', '커피 한 잔: 자동차 광고', 'retro', '원두를 싣고 달리는 레트로 포스터풍 광고', 'Canvas', None),
 ('34-stickman-video-director', '커피 한 잔: 스틱맨', 'hand', '배터리 3%인 스틱맨이 커피로 충전됨', 'Canvas', None),
 ('35-claude-animated-shorts', '커피 한 잔: 3D 쇼츠', 'three', '3D 주방에서 원두 캐릭터가 커피가 됨', 'Three.js', None),
 ('36_riso-potato-bicycle', '노을 자전거, 리소그래프', 'retro', '잉크 4색 망점과 어긋난 색판으로 찍은 박스감자의 노을 라이딩', 'Canvas + WebGL', None),
 ('37-spritestack', '스프라이트 스태킹 마을', 'retro', '납작한 도트 그림을 층층이 쌓아 3D처럼', 'Python', '2d/craft.py'),
 ('38-knit', '털실 뜨개 겨울', 'hand', '한 줄씩 떠지는 니트 속 양 한 마리', 'Python', '2d/craft.py'),
 ('39-ps1', 'PS1 새벽 골목', 'three', '떨리는 폴리곤, 일그러진 텍스처, 낮은 해상도', 'Three.js', 'three/craft.js'),
 ('40-chalk', '분필 파스텔 노을', 'hand', '칠판 위에 문질러 그린 바다와 연', 'Python', '2d/craft.py'),
 ('41-pinscreen', '핀스크린', 'retro', '바늘 2만 개의 그림자로 만든 달, 눈, 새', 'Python', '2d/craft.py'),
 ('42-marionette', '마리오네트', 'three', '줄 일곱 개에 매달린 나무 인형의 춤', 'Three.js', 'three/craft.js'),
 ('43-cubism', '큐비즘 기타', 'hand', '정물이 조각나 여러 시점으로 겹침', 'Python', '2d/artists.py'),
 ('44-bauhaus', '바우하우스 포스터', 'retro', '원, 삼각, 사각이 박자에 맞춰 돌고 조립됨', 'Python', '2d/artists.py'),
 ('45-artnouveau', '아르누보 공작', 'retro', '덩굴 곡선과 금테 아치, 펼쳐지는 꼬리깃', 'Python', '2d/artists.py'),
 ('46-doubleexposure', '이중노출 숲', 'retro', '옆얼굴 안에서 해가 뜨고 밤이 옴', 'Python', '2d/artists.py'),
 ('47-oneline', '한 줄 그림', 'hand', '한 번도 떼지 않고 집, 고양이, 자전거, 커피까지', 'Python', '2d/artists.py'),
 ('48-origami', '종이접기 비행기', 'three', '접는 선마다 실제로 접히는 종이가 날아오름', 'Three.js', 'three/craft.js'),
 ('49-lipsync', '립싱크: 콩이와 톡이', 'three', '대사의 모음에서 입 모양과 목소리를 만듦', 'Three.js', 'three/craft.js'),
 ('50-voxdoc', '종이 다큐: 버스는 왜 몰려올까', 'info', '증거판을 카메라로 훑고 브라운관으로 빠져나옴', 'Python', '2d/story.py'),
 ('51-samescene', '한 장면 여덟 화풍', 'retro', '같은 바다를 평면, 픽셀, 연필, 분필, 뜨개, 망점, 네온, 수채화로', 'Python', '2d/story.py'),
 ('52-nighttrain', '밤기차 창밖', 'retro', '설원, 건널목, 터널, 도시가 흐르는 픽셀 창가', 'Python', '2d/craft.py'),
]
# 16:9 가로 영상 (두 칸 폭으로 표시)
WIDE = {'31-claude-animation-skills', '32-explainer-video', '33-lemo-opuscar', '34-stickman-video-director', '36_riso-potato-bicycle'}
SRC = 'https://github.com/sang-mil/sang-mil.github.io/blob/main/videos/src/'
e = html.escape
cards = []
for slug, title, group, desc, tool, src in ITEMS:
    wide = ' class="wide"' if slug in WIDE else ''
    link = f' · <a href="{SRC}{src}" target="_blank" rel="noopener noreferrer">코드</a>' if src else ''
    cards.append(f'''  <figure data-g="{group}"{wide}>
    <video controls playsinline preload="none" poster="media/{slug}.jpg" src="media/{slug}.mp4" aria-label="{e(title)}"></video>
    <figcaption><b>{slug[:2]} {e(title)}</b><span>{e(desc)}</span>
    <small>{e(tool)}{link}</small></figcaption>
  </figure>''')
buttons = '<button type="button" data-f="all" aria-pressed="true">전체 %d</button>' % len(ITEMS)
buttons += ''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{v} {sum(i[2]==k for i in ITEMS)}</button>' for k, v in G.items())
page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>코드로 그린 영상 | 조상혁</title>
<meta name="description" content="모든 장면과 소리를 코드로 만든 영상 스타일 {len(ITEMS)}가지">
<link rel="stylesheet" href="/style.css">
<style>
main,footer{{max-width:960px}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}}
.filters button{{font:inherit;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:none;color:var(--fg);cursor:pointer}}
.filters button[aria-pressed=true]{{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 12px}}
@media(min-width:720px){{.grid{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}
figure{{margin:0}} figure[hidden]{{display:none}}
video{{width:100%;aspect-ratio:9/16;display:block;border-radius:8px;background:#000}}
.wide{{grid-column:span 2}} .wide video{{aspect-ratio:16/9}}
figcaption{{font-size:.85rem;line-height:1.5;margin-top:6px}}
figcaption b,figcaption span,figcaption small{{display:block}}
figcaption span,figcaption small{{color:var(--muted)}}
.sheet{{width:100%;max-width:560px;border-radius:8px}}
</style>
</head>
<body>
<header class="topnav"><nav><a href="/">포트폴리오</a><a href="/blog/">블로그</a><a href="/videos/">영상</a></nav></header>
<main>
<h1>코드로 그린 영상</h1>
<p>모든 장면과 소리를 코드로 만든 영상 스타일 모음. "이런 소스가 있었지" 하고 다시 꺼내 보는 곳.</p>
<div class="filters" role="group" aria-label="분류">{buttons}</div>
<div class="grid">
{chr(10).join(cards)}
</div>
<section>
<h2>콩톡몽 캐릭터 시트</h2>
<p>씨앗 콩이 · 물방울 톡이 · 구름 몽이 (<a href="{SRC}three/chars.js">chars.js</a>)</p>
<img class="sheet" src="media/character-sheet.jpg" alt="콩톡몽 세 캐릭터의 정면, 측면, 뒷면과 표정" loading="lazy">
</section>
</main>
<footer><p>© 조상혁</p></footer>
<script>
const figs=[...document.querySelectorAll('figure')], btns=[...document.querySelectorAll('.filters button')];
btns.forEach(b=>b.onclick=()=>{{btns.forEach(x=>x.setAttribute('aria-pressed',x===b));
  figs.forEach(f=>{{f.hidden=b.dataset.f!=='all'&&f.dataset.g!==b.dataset.f; if(f.hidden) f.querySelector('video').pause()}})}});
document.addEventListener('play',ev=>figs.forEach(f=>{{const v=f.querySelector('video'); if(v!==ev.target) v.pause()}}),true);
</script>
</body>
</html>
'''
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')
open(out, 'w', encoding='utf-8').write(page)
print(len(ITEMS), 'items')
