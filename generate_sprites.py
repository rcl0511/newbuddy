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

FONT_SIZE   = 20
NAME_GAP    = 12
BORDER_R    = 14
BORDER_W    = 1

# 모든 스프라이트가 동일한 크기로 출력됨
CANVAS_W      = 320
CANVAS_PET_H  = 200   # 펫 (4줄)
CANVAS_HAT_H  = 230   # 모자 (5줄)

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

def measure_char(font):
    dummy = Image.new("RGB", (1, 1))
    dd = ImageDraw.Draw(dummy)
    bbox = dd.textbbox((0, 0), "W", font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1] + 2

def draw_card(img_w, img_h, art, art_font, name_text, kr, name_font, kr_font, label_color=NAME_CLR):
    char_w, char_h = measure_char(art_font)
    lines = art.split("\n")
    art_h = char_h * len(lines)
    art_w = char_w * max(len(l) for l in lines)

    dummy = Image.new("RGB", (1, 1))
    dd = ImageDraw.Draw(dummy)
    name_h = dd.textbbox((0, 0), name_text, font=name_font)[3] - dd.textbbox((0, 0), name_text, font=name_font)[1]
    kr_h   = dd.textbbox((0, 0), kr,        font=kr_font  )[3] - dd.textbbox((0, 0), kr,        font=kr_font  )[1]

    label_block = NAME_GAP + name_h + 4 + kr_h
    art_top  = (img_h - label_block - art_h) // 2
    name_y   = art_top + art_h + NAME_GAP
    kr_y     = name_y + name_h + 4

    img  = Image.new("RGB", (img_w, img_h), BG)
    draw = ImageDraw.Draw(img)
    rounded_rect(draw, (0, 0, img_w - 1, img_h - 1), BORDER_R, BG, BORDER, BORDER_W)

    art_x = (img_w - art_w) // 2
    for i, line in enumerate(lines):
        draw.text((art_x, art_top + i * char_h), line, font=art_font, fill=ART_CLR)

    nw = dd.textbbox((0, 0), name_text, font=name_font)[2]
    draw.text(((img_w - nw) // 2, name_y), name_text, font=name_font, fill=label_color)

    krw = dd.textbbox((0, 0), kr, font=kr_font)[2]
    draw.text(((img_w - krw) // 2, kr_y), kr, font=kr_font, fill=KR_CLR)

    return img

def make_sprite(name, kr, art, art_font, name_font, kr_font, out_dir):
    img = draw_card(CANVAS_W, CANVAS_PET_H, art, art_font,
                    name.capitalize(), kr, name_font, kr_font)
    out_path = os.path.join(out_dir, f"{name}.png")
    img.save(out_path)
    print(f"  saved → {out_path}")

def make_hat_sprite(name, kr, symbol, art, art_font, name_font, kr_font, out_dir):
    name_text = f"{name}  {symbol}" if symbol != "none" else name
    img = draw_card(CANVAS_W, CANVAS_HAT_H, art, art_font,
                    name_text, kr, name_font, kr_font)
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
