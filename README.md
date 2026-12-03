# Game Sensitivity Conversion Factors

Mouse sensitivity multipliers for 17 shooters, so you can keep the same aim (the same cm/360) when you switch games. Includes a tiny Python script and a JSON file you can drop into your own tool.

Prefer a web page? The free converter with cm/360 and eDPI is here: **https://gcscheats.com/tools/sensitivity-converter/** (no sign-up).

## How it works

Every value keeps your **cm/360** the same: how far the mouse travels for one full turn. Multiply your Counter-Strike 2 sensitivity by a game's `from_cs2` factor to get the matching value in that game, at the same DPI. Divide to go the other way.

| Game | Multiply CS2 sens by |
|------|------|
| Counter-Strike 2, CS:GO, Apex Legends, Quake Champions, TF2, Left 4 Dead 2, Titanfall 2 | 1 (same scale) |
| Overwatch 2 | 3.333 |
| Call of Duty (MW / Warzone) | 3.333 |
| Rainbow Six Siege | 3.84 |
| Fortnite (X-axis %) | 3.96 |
| Marvel Rivals | 1.257 |
| Hunt: Showdown 1896 (default) | 0.512 |
| Deadlock | 0.5 |
| Escape from Tarkov | 0.176 |
| Insurgency: Sandstorm | 0.157 |
| The Finals | 22 |

Examples at the same DPI:

- CS2 1.5 = Call of Duty 5
- CS2 2.0 = Overwatch 2 6.667
- CS2 2.0 = Fortnite 7.92 (type the number you see, e.g. 6.4 for 6.4%)
- CS2 2.0 = Deadlock 1.0 (Deadlock turns twice as far per count)

## cm/360 and eDPI

- CS2 turns 0.022 degrees per mouse count at sensitivity 1, so CS2 sensitivity 1 at 800 DPI is about **52 cm (20.45 in) per 360**.
- **eDPI** = DPI x in-game sensitivity. 400 DPI at 2.0 feels the same as 800 DPI at 1.0 in the same game.

## Usage

```bash
python convert.py 2 counter-strike-2 overwatch-2 800
# counter-strike-2 2.0 = overwatch-2 6.666  (26.0 cm/360 at 800 DPI, eDPI 1600 in counter-strike-2)
```

Game ids are listed in `sensitivity-factors.json`.

## Field of view

Matching cm/360 makes big turns identical, but FOV changes how fast small flicks feel. Games also measure FOV differently (CS2's fixed 90 is horizontal at 4:3, about 106 degrees on a 16:9 screen; Rainbow Six Siege, Rust and Tarkov use vertical FOV). To carry your view across games use the free [FOV converter](https://gcscheats.com/tools/fov-converter/).

## Source and licence

Factors from the [GCS Cheats sensitivity converter](https://gcscheats.com/tools/sensitivity-converter/). Code under the MIT licence; data under CC BY 4.0, please credit GCS Cheats with a link.

Disclosure: GCS Cheats also sells game cheats. These tools are free and need no account.
