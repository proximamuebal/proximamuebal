# Visual reference — Crimson Eye

Reference: user-provided 15.15-second 1080×1920 video at 60 fps (909 decoded frames). No raw video is stored in this repository by this change.

## Observed details
- The eye uses dense small ASCII glyphs, largely bone white, black and crimson. The on-screen code describes 168×74 cells and the console reports 12,432 glyphs.
- 2.25–2.73 s: rightward gaze, slight movement, closure over a few frames.
- 4.33–4.82 s: pupil contracts and red/cyan channel displacement plus horizontal distortion appears.
- 9.67–10.15 s: pupil moves downward and a blink begins.
- 12.25–12.73 s: pupil contracts, closure and strong distortion.
- Overall sampled sequence: asymmetrical almond-shaped lids, large dark pupil, small point highlight, radial red markings, gritty surrounding texture. These are visual observations; the actual source code and exact optical model are not available.

## Design variants
| Asset | Character |
| --- | --- |
| [Ossuary](../assets/ossuary.svg) | Charcoal stone, iron chains, muted blood-red engraving. Default. |
| [Drowned Relic](../assets/drowned.svg) | Cold wet-stone atmosphere, oxidized metal and faint crimson. |
| [Iron Vigil](../assets/iron.svg) | Worn dark iron, warmer rust undertones, heavier red accents. |

The existing 60-fps eye assets and WebGL pointer demo remain unchanged; the profile frame and typography are distinct original designs. No neon effects, flowers or wood in the selected variant.
