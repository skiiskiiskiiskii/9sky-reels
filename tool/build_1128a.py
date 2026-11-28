#!/usr/bin/env python3
"""made 2026-11-28, batch 1128a: 10 reels BT39-BT48 (Kirill: 10 new reels). Standing since 11-27: the clean
"bad together." look - one Cormorant line on top, plain cuts at real speed, no cards / bubbles / flashes / reverse /
strong push-ins; simple logical lines; V01 pages (black / white on half beats, HIS / HERS), pair or 2 x 2 finale.

From Metricool 11-28 13:30: BT30 "don't date someone who matches you." 3.6K (68.7 %, 6.1 s avg, 30 saves) is the new
best; then BT14 "she ruined him." 2.4K, BT26 "same red. two zips." 2.3K, BT35 "one red for two." 2.3K. So the lines
here are either a short relationship statement / advice (like BT30) or a plain statement of what is shown (like BT35);
the hooks lean on COUPLE (one take, or her hand -> the walk, as in BT30 / BT35), with two mixes and two bright ones."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_1024 import img, cat, P, O, SP
import vitrine as V
from vitrine2 import vpage2, vstacked2, vgrid
from build_1119a import gr, sh, couple_red, soles_red
import loopreel

V.TONES.setdefault("lamp", ((92, 86, 78), (5, 5, 5)))
OUT = "/mnt/user-data/outputs/ready-2026-11-28a/"
NUMS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
WHITE = {"WF", "WB", "XWF", "XWB"}
COLLAR_SPOT = (0.5, 0.38, 0.56, 0.3)


def o(name):
    return O + "bt1128_" + name + ".jpg"


def pages(tag, keys, tone, scale=0.9, cy=0.47, spot=None):
    return [(0.5, img(vpage2(P[k], o(f"{tag}{j}"), "N° " + NUMS[j],
                             cat(j + 1, "HERS  ·  WHITE" if k in WHITE else "HIS  ·  BLACK"), tone, scale=scale, cy=cy,
                             spot=spot), 1)) for j, k in enumerate(keys)]


def stack(a, b, tag, tone):
    return (3, img(vstacked2(P[a], P[b], o(tag), "N° VII", tone=tone), 1))


def grid(keys, tag, tone):
    return (3, img(vgrid([P[k] for k in keys], o(tag), "N° VII", "FIRST LOOK", tone), 1))


def hand_walk(g, hand_n, hand_zoom, flip, **walk):
    """BT30's hook: her hand over his shoes, then the walk to the red soles on both"""
    return [sh("COUPLE", 0.55, hand_n, g, zoom=hand_zoom, crop_x=0.45, crop_y=0.6, flip=flip),
            couple_red(g, flip=flip, **walk)]


FRONTS4 = ["KF", "WF", "ZF", "XWF"]
R = []

g = gr(b=-0.012, c=1.05, s=0.9)
R.append(("BT39_date-someone-who-notices-the-collar", "date someone who\nnotices the collar.",
          [couple_red(g, zoom=1.12, crop_x=0.55, crop_y=0.66)],
          pages("39", ["KF", "WF", "KB", "WB", "KF", "WF"], "vitrine", scale=0.92, spot=COLLAR_SPOT) + [stack("PF", "PB", "39f", "vitrine")],
          "COUPLE one take 1.0x; quarter zips only, glow on the collar, vitrine; QZ pair front / back"))

g = gr(b=-0.014, c=1.06, s=0.92); g.update(rm=0.015)
R.append(("BT40_if-she-wears-red-bottoms-check-his-collar", "if she wears red bottoms,\ncheck his collar.",
          [sh("NAILS", 0.55, 21, g, zoom=1.05, crop_y=0.55), sh("COUPLE", 1.7, 37, g, zoom=1.05, crop_y=0.6),
           sh("SOLES", 2.95, 18, g, zoom=1.05, crop_y=0.5), soles_red(18, g, zoom=1.12, crop_y=0.6)],
          pages("40", ["WF", "KF", "WB", "KB", "WF", "KF"], "oxblood", scale=0.92, spot=COLLAR_SPOT) + [grid(["KF", "WF", "KB", "WB"], "40f", "oxblood")],
          "NAILS heels in the mist -> COUPLE his loafers -> SOLES legs -> SOLES logo sole + her red sole; quarter zips only, white first, oxblood; QZ 2 x 2"))

g = gr(b=-0.012, c=1.06, s=0.9, g=0.98)
R.append(("BT41_he-matches-her-not-the-other-way-around", "he matches her.\nnot the other way around.",
          [sh("SOLES", 1.5, 39, g, zoom=1.2, crop_x=0.45), sh("COUPLE", 2.0, 37, g, zoom=1.15, crop_y=0.65),
           sh("SOLES", 5.42, 18, g, zoom=1.12, crop_y=0.5)],
          pages("41", ["KF", "WF", "ZF", "XWF", "KB", "WB"], "slate") + [stack("PF", "ZPF", "41f", "slate")],
          "SOLES her red nails -> COUPLE his loafers -> SOLES both soles close; slate; QZ pair over zip pair"))

g = gr(b=-0.012, c=1.05, s=0.9); g.update(rh=0.015)
R.append(("BT42_the-red-is-for-her", "the red is for her.",
          hand_walk(g, 21, 1.2, False, zoom=1.05, crop_x=0.5, crop_y=0.6),
          pages("42", ["ZF", "XWF", "KF", "WF", "ZB", "XWB"], "bronze", spot=COLLAR_SPOT) + [stack("ZPF", "ZPB", "42f", "bronze")],
          "COUPLE: her hand -> the walk -> red on both (BT30's hook, not mirrored); zips first, bronze; zip pair front / back"))

g = gr(b=-0.012, c=1.05, s=0.9)
R.append(("BT43_black-for-him-white-for-her-red-for-both", "black for him. white for her.\nred for both.",
          [couple_red(g, speed=1.1, zoom=1.0, crop_x=0.5, crop_y=0.72, flip=True)],
          pages("43", ["KF", "WF", "ZF", "XWF", "KF", "WF"], "vitrine") + [grid(FRONTS4, "43f", "vitrine")],
          "COUPLE one take 1.1x, full frame (V01's framing), mirrored; vitrine; 2 x 2 fronts"))

g = gr(b=-0.014, c=1.06, s=0.9); g.update(bs=0.01)
R.append(("BT44_only-she-knows-its-red-inside", "only she knows\nit's red inside.",
          hand_walk(g, 39, 1.3, True, zoom=1.15, crop_x=0.5, crop_y=0.62),
          pages("44", ["ZF", "WF", "KF", "XWF", "ZB", "WB"], "ink", spot=COLLAR_SPOT) + [stack("PF", "PB", "44f", "ink")],
          "COUPLE mirrored: her hand (longer, tighter) -> the walk -> red on both; ink; QZ pair front / back"))

gb = gr(b=0.02, c=1.06, s=0.86, g=1.05)
R.append(("BT45_matching-without-matching", "matching\nwithout matching.",
          [sh("COUPLE", 1.5, 58, gb, zoom=1.0, crop_y=0.55), sh("MARBLE", 0.0, 18, gb, zoom=1.2, crop_y=0.5, flip=True),
           sh("MARBLE", 0.49, 18, gb, zoom=1.05, crop_y=0.55)],
          pages("45", ["ZF", "WF", "KF", "XWF", "ZB", "WB"], "lamp") + [grid(["ZF", "WF", "KF", "XWF"], "45f", "lamp")],
          "bright: COUPLE his shoes in the flash, wide -> MARBLE -> MARBLE red heel; zip and QZ crossed (his zip / her QZ), lamp; 2 x 2"))

g = gr(b=-0.012, c=1.06, s=0.92); g.update(rm=0.02)
R.append(("BT46_his-favorite-color-is-her-shoes", "his favorite color\nis her shoes.",
          [couple_red(g, speed=1.05, zoom=1.25, crop_x=0.4, crop_y=0.72)],
          pages("46", ["KF", "WF", "ZF", "XWF", "KB", "XWB"], "smoke") + [stack("PF", "ZPF", "46f", "smoke")],
          "COUPLE one take 1.05x, tight on the shoes; smoke; QZ pair over zip pair"))

gb = gr(b=0.02, c=1.06, s=0.86, g=1.05)
R.append(("BT47_red-is-in-the-details", "red is in the details.",
          [sh("SOLES", 0.55, 21, gb, zoom=1.1, crop_y=0.55), sh("COUPLE", 1.6, 37, gb, zoom=1.25, crop_y=0.62),
           sh("MARBLE", 0.0, 18, gb, zoom=1.1, crop_y=0.5), sh("MARBLE", 0.49, 18, gb, zoom=1.2, crop_x=0.55, crop_y=0.55, flip=True)],
          pages("47", ["KF", "XWF", "ZF", "WF", "KB", "XWB"], "vitrine", scale=0.94, spot=COLLAR_SPOT) + [grid(FRONTS4, "47f", "vitrine")],
          "bright: SOLES her hand -> COUPLE his shoes in the flash -> MARBLE -> MARBLE red heel mirrored; garments a bit bigger, vitrine; 2 x 2"))

g = gr(b=-0.012, c=1.05, s=0.9, g=0.98)
R.append(("BT48_couples-that-match-last-longer", "couples that match\nlast longer.",
          [couple_red(g, speed=1.12, zoom=1.15, crop_x=0.6, crop_y=0.6, flip=True)],
          pages("48", ["WF", "KF", "XWF", "ZF", "WB", "KB"], "bronze") + [grid(["WF", "KF", "XWF", "ZF"], "48f", "bronze")],
          "COUPLE one take 1.12x, mirrored; white first, bronze; 2 x 2"))

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    ledger = []
    for i, (k, line, hook, after, idea) in enumerate(R):
        ledger.append(["1128a", k, "bad together track (99 BPM grid)", line.replace("\n", " "), idea])
        if only and k.split("_")[0] not in only:
            continue
        assert abs(sum(b for b, _ in after) - 6) < 1e-6, k
        r = loopreel.make(OUT + k + ".mp4", hook, line, after, seed=56000 + i)
        json.dump(dict(hook=hook, line=line, after=after), open(os.path.join(SP, f"bt1128_{k}.json"), "w"),
                  indent=1, ensure_ascii=False)
        print(k, json.dumps(r))
    json.dump(ledger, open(os.path.join(SP, "ledger_1128a.json"), "w"), indent=1)
