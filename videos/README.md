# 코드로 그린 영상

페이지: https://sang-mil.github.io/videos/

장면은 코드로 그리고 소리는 numpy 로 합성한 1080×1920 30fps 영상입니다. `media/` 는 웹용 720×1280 압축본입니다.
31~34번과 36번은 16:9 가로 영상(웹용 1280×720)입니다. 31~36번의 원본 코드는 저장소에 없습니다.
37~52번은 노션에 모은 기법 중 페이지에 없던 것을 한 편씩 만든 것입니다. 목소리(49번)도 numpy 로 합성한 소리입니다.

## 다시 뽑기
- 준비: ffmpeg, Python (`numpy opencv-python pillow`), 글꼴 3개를 `src/2d/fonts/` 에 저장
  (Google Fonts: NanumPenScript-Regular, Gaegu-Bold, NanumMyeongjo-Regular. 37번 이후는 NanumMyeongjo-ExtraBold, BlackHanSans-Regular 도 필요). `ink.py` 는 Noto Serif CJK 도 필요
- 2D: `cd src/2d && mkdir -p out && python3 watercolor.py` / `python3 g2d.py synthwave`
- 3D: `cd src/three && npm install && pip install playwright` 후 `python3 mascot.py` / `python3 world.py clay`
  (Chrome 경로가 다르면 `CHROME=...`)
- 37번 이후 2D: `python3 craft.py stack|knit|chalk|pins|window`, `python3 artists.py cubism|bauhaus|nouveau|exposure|oneline`, `python3 story.py vox|styles` (scipy 필요)
- 37번 이후 3D: `cd src/three && python3 craft3.py ps1|puppet|fold|talk`
- 정지 화면만 확인: `--stills 3,6`

## 페이지에 영상 추가
`media/` 에 mp4·jpg 를 넣고 `src/make_page.py` 의 `ITEMS` 에 한 줄 추가한 뒤 실행합니다.
가로 영상은 파일이름을 `WIDE` 에도 넣습니다.
