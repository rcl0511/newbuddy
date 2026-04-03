"""
ASCII 아트를 PNG 스프라이트로 렌더링합니다.
출력: images/{species}.png
"""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

PETS = [
    ("duck", "오리", """\
    __
  <(· )___
   (  ._>
    `--´    """),
    ("goose", "거위", """\
     (·>
     ||
   _(__)_
    ^^^^    """),
    ("blob", "젤리", """\
   .----.
  ( ·  · )
  (      )
   `----´   """),
    ("cat", "고양이", """\
   /\_/\
  ( ·   ·)
  (  ω  )
  (")_(")   """),
    ("dragon", "용", """\
  /^\  /^\
 <  ·  ·  >
 (   ~~   )
  `-vvvv-´  """),
    ("octopus", "문어", """\
   .----.
  ( ·  · )
  (______)
  /\/\/\/\  """),
    ("owl", "부엉이", """\
   /\  /\
  ((·)(·))
  (  ><  )
   `----´   """),
    ("penguin", "펭귄", """\
  .---.
  (·>·)
 /(   )\
  `---´     """),
    ("turtle", "거북이", """\
   _,--._
  ( ·  · )
 /[______]\
  ``    ``  """),
    ("snail", "달팽이", """\
 ·    .--.
  \  ( @ )
   \_`--´
  ~~~~~~~   """),
    ("ghost", "유령", """\
   .----.
  / ·  · \
  |      |
  ~`~``~`~  """),
    ("axolotl", "우파루파", """\
}~(______)~{
}~(· .. ·)~{
  ( .--. )
  (_/  \_)  """),
    ("capybara", "카피바라", """\
  n______n
 ( ·    · )
 (   oo   )
  `------´  """),
    ("cactus", "선인장", """\
 n  ____  n
 | |·  ·| |
 |_|    |_|
   |    |   """),
    ("robot", "로봇", """\
   .[||].
  [ ·  · ]
  [ ==== ]
  `------´  """),
    ("rabbit", "토끼", """\
   (\__/)
  ( ·  · )
 =(  ..  )=
  (")__(")  """),
    ("mushroom", "버섯", """\
 .-o-OO-o-.
(__________)
   |·  ·|
   |____|   """),
    ("chonk", "뚱냥이", """\
  /\    /\
 ( ·    · )
 (   ..   )
  `------´  """),
]

HATS = [
    ("none",      "없음",   "none",      """\
    __
  <(· )___
   (  ._>
    `--´    """),
    ("crown",     "왕관",   "\\^^^/",    """\
   \^^^/
    __
  <(· )___
   (  ._>
    `--´    """),
    ("tophat",    "탑햇",   "[___]",     """\
   [___]
    __
  <(· )___
   (  ._>
    `--´    """),
    ("propeller", "프로펠러", "-+-",     """\
    -+-
    __
  <(· )___
   (  ._>
    `--´    """),
    ("halo",      "헤일로",  "(   )",    """\
   (   )
    __
  <(· )___
   (  ._>
    `--´    """),
    ("wizard",    "마법사",  "/^\\",     """\
    /^\
    __
  <(· )___
   (  ._>
    `--´    """),
    ("beanie",    "비니",    "(___)",    """\
   (___)
    __
  <(· )___
   (  ._>
    `--´    """),
    ("tinyduck",  "미니오리", ",>",      """\
    ,>
    __
  <(· )___
   (  ._>
    `--´    """),
]

# ── 스타일 ──────────────────────────────────────
BG       = (13, 17, 23)       # GitHub dark bg
ART_CLR  = (125, 211, 135)    # 초록
NAME_CLR = (255, 255, 255)    # 흰색
KR_CLR   = (139, 148, 158)    # 회색
BORDER   = (48, 54, 61)       # 테두리

FONT_SIZE   = 15
PAD         = 18
NAME_GAP    = 10
BORDER_R    = 12
BORDER_W    = 1

# 모노스페이스 폰트 후보
FONT_PATHS = [
    "/System/Library/Fonts/Supplemental/Courier New.ttf",
    "/Library/Fonts/Courier New.ttf",
    "/System/Library/Fonts/Monaco.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
]
NAME_FONT_PATHS = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]

def load_font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()

def rounded_rect(draw, xy, radius, fill, outline, width):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, fill=fill, outline=outline, width=width)

def make_sprite(name, kr, art, art_font, name_font, kr_font, out_dir):
    lines = art.split("\n")
    # 줄 너비 통일
    max_len = max(len(l) for l in lines)
    lines = [l.ljust(max_len) for l in lines]

    # 문자 크기 측정
    dummy = Image.new("RGB", (1, 1))
    dd = ImageDraw.Draw(dummy)
    bbox = dd.textbbox((0, 0), "W", font=art_font)
    char_w = bbox[2] - bbox[0]
    char_h = bbox[3] - bbox[1] + 2

    art_w = char_w * max_len
    art_h = char_h * len(lines)

    name_bbox = dd.textbbox((0, 0), name.capitalize(), font=name_font)
    name_h = name_bbox[3] - name_bbox[1]
    kr_bbox = dd.textbbox((0, 0), kr, font=kr_font)
    kr_h = kr_bbox[3] - kr_bbox[1]

    img_w = art_w + PAD * 2
    img_h = PAD + art_h + NAME_GAP + name_h + 4 + kr_h + PAD

    img = Image.new("RGB", (img_w, img_h), BG)
    draw = ImageDraw.Draw(img)

    # 테두리
    rounded_rect(draw, (0, 0, img_w - 1, img_h - 1), BORDER_R, BG, BORDER, BORDER_W)

    # ASCII 아트
    for i, line in enumerate(lines):
        draw.text((PAD, PAD + i * char_h), line, font=art_font, fill=ART_CLR)

    # 이름
    name_y = PAD + art_h + NAME_GAP
    name_text = name.capitalize()
    nw = dd.textbbox((0, 0), name_text, font=name_font)[2]
    draw.text(((img_w - nw) // 2, name_y), name_text, font=name_font, fill=NAME_CLR)

    # 한국어 이름
    kr_y = name_y + name_h + 4
    krw = dd.textbbox((0, 0), kr, font=kr_font)[2]
    draw.text(((img_w - krw) // 2, kr_y), kr, font=kr_font, fill=KR_CLR)

    out_path = os.path.join(out_dir, f"{name}.png")
    img.save(out_path)
    print(f"  saved → {out_path}")

def make_hat_sprite(name, kr, symbol, art, art_font, name_font, kr_font, out_dir):
    """모자 이미지: 이름 라인에 symbol 표시"""
    lines = art.split("\n")
    max_len = max(len(l) for l in lines)
    lines = [l.ljust(max_len) for l in lines]

    dummy = Image.new("RGB", (1, 1))
    dd = ImageDraw.Draw(dummy)
    bbox = dd.textbbox((0, 0), "W", font=art_font)
    char_w = bbox[2] - bbox[0]
    char_h = bbox[3] - bbox[1] + 2

    art_w = char_w * max_len
    art_h = char_h * len(lines)

    name_text = f"{name}  {symbol}" if symbol != "none" else name
    name_bbox = dd.textbbox((0, 0), name_text, font=name_font)
    name_h = name_bbox[3] - name_bbox[1]
    kr_bbox = dd.textbbox((0, 0), kr, font=kr_font)
    kr_h = kr_bbox[3] - kr_bbox[1]

    img_w = art_w + PAD * 2
    img_h = PAD + art_h + NAME_GAP + name_h + 4 + kr_h + PAD

    img = Image.new("RGB", (img_w, img_h), BG)
    draw = ImageDraw.Draw(img)
    rounded_rect(draw, (0, 0, img_w - 1, img_h - 1), BORDER_R, BG, BORDER, BORDER_W)

    for i, line in enumerate(lines):
        draw.text((PAD, PAD + i * char_h), line, font=art_font, fill=ART_CLR)

    name_y = PAD + art_h + NAME_GAP
    nw = dd.textbbox((0, 0), name_text, font=name_font)[2]
    draw.text(((img_w - nw) // 2, name_y), name_text, font=name_font, fill=NAME_CLR)

    kr_y = name_y + name_h + 4
    krw = dd.textbbox((0, 0), kr, font=kr_font)[2]
    draw.text(((img_w - krw) // 2, kr_y), kr, font=kr_font, fill=KR_CLR)

    out_path = os.path.join(out_dir, f"hat_{name}.png")
    img.save(out_path)
    print(f"  saved → {out_path}")

def main():
    out_dir = os.path.join(os.path.dirname(__file__), "images")
    os.makedirs(out_dir, exist_ok=True)

    art_font  = load_font(FONT_PATHS, FONT_SIZE)
    name_font = load_font(NAME_FONT_PATHS, 13)
    kr_font   = load_font(NAME_FONT_PATHS, 11)

    print(f"Generating {len(PETS)} sprites → images/")
    for name, kr, art in PETS:
        make_sprite(name, kr, art, art_font, name_font, kr_font, out_dir)

    print(f"Generating {len(HATS)} hat sprites → images/")
    for name, kr, symbol, art in HATS:
        make_hat_sprite(name, kr, symbol, art, art_font, name_font, kr_font, out_dir)

    print("Done!")

if __name__ == "__main__":
    main()
