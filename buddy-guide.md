# Claude Code 펫(Buddy) 입양하기

---

## Step 1. 원하는 펫의 UUID 구하기

UUID는 펫의 외형과 능력치를 결정하는 고유 코드입니다. 아래 두 가지 방법 중 하나로 구하세요.

### 방법 A. 사이트 이용 (간단)

**https://variety.is/posts/claude-code-buddies/#build-your-own** 접속

페이지 중간 "BUILD YOUR BUDDY" 에서 원하는 종류·희귀도 선택 → 능력치 아래 **Copy** 버튼 클릭

> 사이트가 느리거나 접속이 안 될 때는 방법 B를 사용하세요.

---

### 방법 B. 스크립트로 직접 찾기 (사이트 대체)

원하는 조건을 코드에 입력하면 조건에 맞는 UUID를 직접 뽑아줍니다.

#### 1. `buddy.py` 상단의 조건 수정

```python
TARGET_SPECIES = "dragon"       # 원하는 종류. None이면 전체
TARGET_RARITY  = "legendary"    # 원하는 희귀도. None이면 전체
TARGET_SHINY   = False          # True면 shiny만
MIN_DEB_WIS    = 150            # DEBUGGING + WISDOM 합계 최소값 (관계없으면 0)
```

**종류(SPECIES) 선택지:**
`fox` `goose` `blob` `cat` `dragon` `octopus` `owl` `penguin`
`turtle` `snail` `ghost` `axolotl` `capybara` `cactus` `robot` `rabbit` `mushroom` `chonk`

**희귀도(RARITY) 선택지:**
`common` `uncommon` `rare` `epic` `legendary`

#### 2. 실행

```bash
python3 buddy.py
```

> 500만 개 UUID를 탐색하므로 1~2분 걸립니다.

#### 3. 결과에서 UUID 복사

```
a3f9c2e1b4d8...  legendary    dragon     ✦ crown       DEB:98 WIS:87 score:185
```

맨 앞의 긴 문자열이 UUID입니다. 이 값을 다음 단계에서 사용하세요.

---

## Step 2. UUID 적용

터미널(Mac: Terminal / Windows: PowerShell)을 열고 아래 명령어를 실행합니다.

### Mac

```bash
cp ~/.claude.json ~/.claude.json.backup
```

```bash
python3 -c "
import json, os
path = os.path.expanduser('~/.claude.json')
with open(path) as f: d = json.load(f)
d.setdefault('oauthAccount', {})['accountUuid'] = '여기에UUID붙여넣기'
d.pop('companion', None)
with open(path, 'w') as f: json.dump(d, f, indent=2)
print('완료')
"
```

### Windows (PowerShell)

```powershell
Copy-Item "$env:USERPROFILE\.claude.json" "$env:USERPROFILE\.claude.json.backup"
```

```powershell
python3 -c "
import json, os
path = os.path.join(os.environ['USERPROFILE'], '.claude.json')
with open(path) as f: d = json.load(f)
d.setdefault('oauthAccount', {})['accountUuid'] = '여기에UUID붙여넣기'
d.pop('companion', None)
with open(path, 'w') as f: json.dump(d, f, indent=2)
print('완료')
"
```

> `'여기에UUID붙여넣기'` 부분을 Step 1에서 복사한 UUID로 교체하세요.

---

## Step 3. Claude Code에서 /buddy 실행

```
/buddy
```

처음 실행하면 이름·성격이 자동으로 만들어집니다.

---

## (선택) 이름·성격 직접 바꾸기

Step 3 이후에 실행하세요.

### Mac

```bash
NAME="원하는이름"
PERSONALITY="원하는 성격. Always speaks in Korean."

python3 -c "
import json, os
path = os.path.expanduser('~/.claude.json')
with open(path) as f: d = json.load(f)
d['companion']['name'] = '$NAME'
d['companion']['personality'] = '$PERSONALITY'
with open(path, 'w') as f: json.dump(d, f, indent=2)
print('완료')
"
```

### Windows (PowerShell)

```powershell
$NAME = "원하는이름"
$PERSONALITY = "원하는 성격. Always speaks in Korean."

python3 -c "
import json, os
path = os.path.join(os.environ['USERPROFILE'], '.claude.json')
with open(path) as f: d = json.load(f)
d['companion']['name'] = '$NAME'
d['companion']['personality'] = '$PERSONALITY'
with open(path, 'w') as f: json.dump(d, f, indent=2)
print('완료')
"
```

> personality는 200자까지만 반영됩니다. 한국어로 말하게 하려면 끝에 `Always speaks in Korean.` 추가.

---

## 처음부터 다시 하고 싶을 때

### Mac

```bash
python3 -c "
import json, os
path = os.path.expanduser('~/.claude.json')
with open(path) as f: d = json.load(f)
d.pop('companion', None)
with open(path, 'w') as f: json.dump(d, f, indent=2)
print('초기화 완료')
"
```

### Windows (PowerShell)

```powershell
python3 -c "
import json, os
path = os.path.join(os.environ['USERPROFILE'], '.claude.json')
with open(path) as f: d = json.load(f)
d.pop('companion', None)
with open(path, 'w') as f: json.dump(d, f, indent=2)
print('초기화 완료')
"
```

이후 `/buddy` 다시 실행하면 새 펫이 생성됩니다.

---

## (고급) 원하는 조건으로 UUID 직접 찾기

사이트 없이 `buddy.py`를 직접 실행해 조건에 맞는 UUID를 찾는 방법입니다.
→ [buddy.py 사용법 보기](#방법-b-스크립트로-직접-찾기-사이트-대체)

---

## 펫 종류

| 종 | 영문명 | 성격 |
|---|---|---|
| 우파루파 | Axolotl | 치유계, 핑크색 작은 요정 |
| 젤리 | Blob | 말랑말랑한 부정형 생물 |
| 선인장 | Cactus | 까칠하지만 따뜻한 마음의 식물 친구 |
| 카피바라 | Capybara | 득도한 마스터, 언제나 평온함 |
| 고양이 | Cat | 도도하고 새침하지만 가끔 애교 부림 |
| 뚱냥이 | Chonk | 통통하고 귀여운 신비한 생물 |
| 용 | Dragon | 터미널을 지키는 늠름한 꼬마 용 |
| 유령 | Ghost | 어디서든 나타나는 투명한 친구 |
| 거위 | Goose | 장난꾸러기, 가끔 사고를 침 |
| 버섯 | Mushroom | 구석에서 조용히 관찰하는 친구 |
| 문어 | Octopus | 멀티태스킹의 달인, 손길이 닿는 곳마다 |
| 부엉이 | Owl | 지혜로운 멘토, 밤샘 코딩의 동반자 |
| 펭귄 | Penguin | 코드 리뷰 때마다 정장을 차려입음 |
| 토끼 | Rabbit | 활기 넘치고 반응 속도가 매우 빠름 |
| 로봇 | Robot | 이성을 중시하는 금속 친구 |
| 달팽이 | Snail | 느리지만 꼼꼼한 인내심의 대가 |
| 거북이 | Turtle | 묵묵하고 믿음직한 장거리 주자 |
| 여우 | Fox | 영리하고 눈치 빠른 전략가 |

---

## 능력치 시스템

| 능력치 | 한국어 | 높으면 어떤 성격? |
|---|---|---|
| DEBUGGING | 디버깅 | 버그를 귀신같이 잡아냄. 날카롭고 꼼꼼한 탐정 스타일 |
| PATIENCE | 인내 | 차분하고 여유롭게 기다려줌. 절대 서두르지 않는 타입 |
| CHAOS | 혼돈 | 예측 불가하고 즉흥적. 가끔 엉뚱한 해결책을 들고 옴 |
| WISDOM | 지혜 | 조언이 깊고 철학적. 왜 그런지를 먼저 설명해주는 타입 |
| SNARK | 독설 | 직언을 서슴지 않음. 틀린 코드에 한마디씩 덧붙임 |

### 희귀도별 능력치 기본값

| 희귀도 | 기본값 | 느낌 |
|---|---|---|
| common | 5 | 평범하고 성실 |
| uncommon | 15 | 슬슬 개성이 보임 |
| rare | 25 | 뚜렷한 강점과 약점 |
| epic | 35 | 강렬한 존재감 |
| legendary | 50 | 최고 스탯이 거의 100에 달함 |

