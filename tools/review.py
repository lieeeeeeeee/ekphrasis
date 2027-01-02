"""判定役には全項目を同じ順で聞く。対象と土台を知るのは集計側だけ。"""

# 部位ごとの (測る軸, 見た目の問い)。一部だけを選んで通すことはできない。
FOCUS = {
    "目": (("瞳の間隔", "外側の白目", "虹彩の縦横比"),
          ("虹彩の形", "顔に占める目の大きさ", "両目の配置", "まぶたと虹彩の間の白", "虹彩の明暗と底の塗り方", "瞳孔と光の描き方")),
    "まつ毛": ((), ("まつ毛の形と集まり方",)),
    "輪郭": (("顔の縦横比", "頬の入り角", "頬の折れ角"), ("頬から顎の形", "顔の比率")),
    "口": (("口の高さ",), ("鼻と口",)),
    "髪": ((), ("髪の描き方",)),
    "肌": ((), ("肌と頬の塗り",)),
    "線": ((), ("線の強弱",)),
    "体": (("頭身",), ("頭と体の比率",)),
    "塗り": ((), ("全体の明暗と塗り",)),
}
WHOLE = ("頭と体の比率", "全体の明暗と塗り", "全身の線と描き込み", "絵全体のその他の差")
FACE = tuple(k for _, keys in FOCUS.values() for k in keys if k not in WHOLE) + ("顔のその他の差",)

MATCH, DIFFERENT, UNKNOWN = "一致", "差", "未確認"
GAP = "上まぶたと虹彩の分離"


def gap_state(readings):
    """左右とも2回読めたときだけ一致とする。"""
    if len(readings) != 2:
        raise ValueError("上まぶたと虹彩の判定は2回必要")
    votes = {r[side]["白目"] for r in readings for side in "LR"}
    if "接する" in votes:
        return DIFFERENT
    return MATCH if votes == {"離れる"} else UNKNOWN


def evidence(checks, looks, whole):
    """一致には両回答が必要。差の指摘と未確認を成功率で相殺しない。"""
    if len(looks) != 2:
        raise ValueError("顔の判定は2回必要")
    states = {k: {"範囲内": MATCH, "外れ": DIFFERENT, UNKNOWN: UNKNOWN}[s]
              for k, (_, s) in checks.items()}
    for keys, opinions in ((FACE, looks), (WHOLE, [whole])):
        for key in keys:
            votes = {v["parts"][key]["判定"] for v in opinions}
            if not votes <= {MATCH, DIFFERENT, UNKNOWN}:
                raise ValueError(f"不明な判定: {key}")
            states[key] = DIFFERENT if DIFFERENT in votes else MATCH if votes == {MATCH} else UNKNOWN
    passed = all(v["pass"] for v in [*looks, whole]) and all(v == MATCH for v in states.values())
    return states, passed


def assess_group(baseline, candidates, focus, preserve=()):
    """土台で繰り返し外れた部位だけを試す。条件の積を1枚ごとに取る。"""
    if len(baseline) != 3 or len(candidates) not in (1, 3):
        raise ValueError("土台は3枚、各案は初回1枚か確認3枚")
    axes, parts = FOCUS[focus]
    required = set(axes + parts)
    keys = set(baseline[0])
    if focus == "目" and GAP in keys:
        required.add(GAP)
    if not (required | set(preserve)) <= keys or any(set(r) != keys for r in baseline + candidates):
        raise ValueError("対象か維持する項目が判定にない")

    def repeated(state):
        return {k for k in keys if sum(r[k] == state for r in baseline) >= 2}

    protected = repeated(MATCH) | set(preserve)
    prior = repeated(DIFFERENT)
    reasons = []
    for item in candidates:
        failures = []
        if not required & prior:
            failures.append("土台で対象の差を再現できない")
        for k in sorted(keys):
            if item[k] == MATCH:
                continue
            if k in required:
                failures.append(f"対象: {k} ({item[k]})")
            elif k in protected:
                failures.append(f"維持: {k} ({item[k]})")
            elif item[k] == DIFFERENT and k not in prior:
                failures.append(f"新しい差: {k}")
        reasons.append(failures)
    count = reasons.count([])
    return {"reasons": reasons, "count": count,
            "confirm": len(candidates) == 1 and count == 1,
            "adopt": len(candidates) == 3 and count >= 2}
