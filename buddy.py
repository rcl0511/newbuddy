import math, secrets

SPECIES = ['fox','goose','blob','cat','dragon','octopus','owl','penguin',
           'turtle','snail','ghost','axolotl','capybara','cactus',
           'robot','rabbit','mushroom','chonk']
EYES    = ["·","✦","×","◉","@","°"]
HATS    = ["none","crown","tophat","propeller","halo","wizard","beanie","tinyduck"]
RARITIES       = ["common","uncommon","rare","epic","legendary"]
RARITY_WEIGHTS = {"common":60,"uncommon":25,"rare":10,"epic":4,"legendary":1}
BASE_STAT      = {"common":5,"uncommon":15,"rare":25,"epic":35,"legendary":50}
STATS   = ["DEBUGGING","PATIENCE","CHAOS","WISDOM","SNARK"]
SALT    = "friend-2026-401"

def fnv32(s):
    h = 2166136261
    for c in s:
        h ^= ord(c)
        h = (h * 16777619) & 0xFFFFFFFF
    return h

def imul(a, b):
    return ((a & 0xFFFF) * b + (((a >> 16) & 0xFFFF) * (b & 0xFFFF) << 16)) & 0xFFFFFFFF

def make_rng(seed):
    state = [seed & 0xFFFFFFFF]
    def next_float():
        state[0] = (state[0] + 1831565813) & 0xFFFFFFFF
        k = state[0]
        v = imul(k ^ (k >> 15), 1 | k)
        v = (v + imul(v ^ (v >> 7), 61 | v)) ^ v
        return ((v ^ (v >> 14)) & 0xFFFFFFFF) / 4294967296
    return next_float

def pick(rng, arr):
    return arr[math.floor(rng() * len(arr))]

def get_rarity(rng):
    total = sum(RARITY_WEIGHTS.values())
    r = rng() * total
    for name in RARITIES:
        r -= RARITY_WEIGHTS[name]
        if r < 0: return name
    return "common"

def gen_stats(rng, rarity):
    base  = BASE_STAT[rarity]
    best  = pick(rng, STATS)
    worst = pick(rng, STATS)
    while worst == best: worst = pick(rng, STATS)
    result = {}
    for s in STATS:
        if s == best:    result[s] = min(100, base + 50 + math.floor(rng() * 30))
        elif s == worst: result[s] = max(1,   base - 10 + math.floor(rng() * 15))
        else:            result[s] = base + math.floor(rng() * 40)
    return result

def generate(uuid):
    seed    = fnv32(uuid + SALT)
    rng     = make_rng(seed)
    rarity  = get_rarity(rng)
    species = pick(rng, SPECIES)
    eye     = pick(rng, EYES)
    hat     = "none" if rarity == "common" else pick(rng, HATS)
    shiny   = rng() < 0.01
    stats   = gen_stats(rng, rarity)
    return {"rarity":rarity,"species":species,"eye":eye,"hat":hat,"shiny":shiny,"stats":stats}

# ── 조건 설정 ────────────────────────────────────
TARGET_SPECIES = "dragon"       # 원하는 종류. None이면 전체
TARGET_RARITY  = "legendary"    # 원하는 희귀도. None이면 전체
TARGET_SHINY   = False          # True면 shiny만
MIN_DEB_WIS    = 150            # DEBUGGING + WISDOM 합계 최소값
# ────────────────────────────────────────────────

results = []
for _ in range(5_000_000):
    uuid = secrets.token_hex(16)
    b = generate(uuid)
    if TARGET_SPECIES and b['species'] != TARGET_SPECIES: continue
    if TARGET_RARITY  and b['rarity']  != TARGET_RARITY:  continue
    if TARGET_SHINY   and not b['shiny']:                  continue
    score = b['stats']['DEBUGGING'] + b['stats']['WISDOM']
    if score < MIN_DEB_WIS: continue
    results.append((score, uuid, b))

results.sort(reverse=True)
for score, uuid, b in results[:15]:
    s = b['stats']
    print(f"{uuid}  {b['rarity']:<12} {b['species']:<10} {b['eye']} {b['hat']:<12}"
          f"  DEB:{s['DEBUGGING']} WIS:{s['WISDOM']} score:{score}")
