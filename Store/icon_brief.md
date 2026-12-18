# Lullwake icon brief (DESIGN_RULES.md section 5, 2026-12-06)

Design variant A "Altın Sabah" (farm/design/gentle-dawn-alarm/options.json, chosen 2026-12-06). The variant has no `icon_cmd`
(it is the app's own icon): subject and composition are unchanged. Palette golden-hour (primary #A16207, secondary/accent
#C2410C, background #F5F5F4, text #1C1917), Material 3, Nunito. 2026-12-18: the ground was remade from the two-colour
`sunrise` diagonal to ONE amber hue with depth (rule 5.4, and the note the choice left for the next icon pass).

Research: `farm/tools/competitor_icons.py "alarm clock"` and `"gentle wake up alarm"` (App Store US), sheets looked at in scratch.

| Competitor | Icon shows | Colours |
|---|---|---|
| Alarmy | outlined alarm clock with bells, thick ring | red-orange gradient ring on white |
| Alarm Clock HD | neon alarm clock outline | green neon on black |
| Apple Clock | analogue clock face | white, black hands, orange second hand |
| Alarm Clock for Me | digital "7:00" with small weather/alarm glyphs | cyan on navy |
| Alarm Clock: Music & Math | LCD "7:29" in a chrome frame | cyan on black |
| Sleep Cycle | white alarm clock outline with a tick | white on solid orange |
| Wayk | smiling cartoon sun | orange sun on blue |
| Glow Alarm | glowing yellow alarm clock outline | yellow on cream |
| Wonderwake | purple 3D alarm clock in clouds and stars | purple / night |
| PureWake | sun rising over mountains | gold on navy |
| Alarmix | alarm clock with sound-wave bars inside | gold line on charcoal |

Conventions: one alarm clock (bells on top) or a clock face fills the tile; one strong colour on a single-hue ground; gentle-wake
apps lean on sunrise/night imagery (sun, moon, mountains) and purple/navy.

Ours shows what the app does: an alarm clock whose sound rises step by step (the volume ramp): filled near-black alarm
glyph #0F172A on amber, white badge with rising bars in #9A3412 at the lower right.

Variants of 2026-12-18 (`design-packs/tools/make_icon.py`; previews looked at, 180/120/60 px, light and dark):
- a1 (chosen): `#FFC52E` soft. Bright, highest contrast between glyph and ground at 60 px.
- a2: `#FBBF24` spot. The deep rim turns olive and dull.
- a3: `#F59E0B` soft. Richer but darker; the glyph separates less at 60 px.

Rival row (`competitor_icons.py "alarm clock" --ours Assets/Art/Icon.png`, 2026-12-18): no rival has a dark clock on a
solid amber ground; ours holds its place. Installed by `tools/art/install_icon.py` (reads `tools/art/icon/v1_*` = a1).

Command:
`make_icon.py --out tools/art/icon --name v1 --bg "#FFC52E" --bg-style soft
--layer glyph=material-symbols:alarm size=0.66 x=-0.03 y=-0.02 color=#0F172A shadow=0.25
--layer shape=circle size=0.30 x=0.20 y=0.20 color=#ffffff outline=18 outline_color=#FFC52E shadow=0.25
--layer glyph=material-symbols:signal_cellular_alt size=0.19 x=0.20 y=0.20 color=#9A3412 shadow=0`
