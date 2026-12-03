"""Convert mouse sensitivity between games while keeping the same cm/360.

Factors come from https://gcscheats.com/tools/sensitivity-converter/ (free, no sign-up).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "sensitivity-factors.json")))
FACTORS = {g["id"]: g["from_cs2"] for g in DATA["games"]}
CS2_YAW = DATA["cs2_yaw_degrees_per_count"]  # degrees per mouse count at sens 1


def convert(sens, from_game, to_game):
    """Return the sensitivity in to_game that matches sens in from_game (same DPI)."""
    cs2 = sens / FACTORS[from_game]
    return cs2 * FACTORS[to_game]


def cm_per_360(sens, game, dpi):
    """How far the mouse travels for a full turn, in centimetres."""
    cs2 = sens / FACTORS[game]
    inches = 360 / (CS2_YAW * cs2 * dpi)
    return inches * 2.54


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("usage: python convert.py <sens> <from_game> <to_game> <dpi>")
        print("games:", ", ".join(FACTORS))
        sys.exit(1)
    s, a, b, dpi = float(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4])
    out = convert(s, a, b)
    print(f"{a} {s} = {b} {out:.3f}  ({cm_per_360(s, a, dpi):.1f} cm/360 at {dpi} DPI, eDPI {s*dpi:.0f} in {a})")
