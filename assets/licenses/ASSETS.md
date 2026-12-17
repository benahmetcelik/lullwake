# Assets

- Alarm sounds (`assets/audio/*.wav`), the wake-up task's pad tones and the ring files `lullwake_ring_0..2`: recorded instrument
  samples from VSCO 2 Community Edition by Versilian Studios, CC0 1.0 (https://github.com/sgossner/VSCO-2-CE),
  `game-assets/Audio/VersilianStudios_vsco2-ce-instruments` (tubular bells, glockenspiel, pizzicato cellos, flute, piano, harp,
  xylophone, marimba). Arranged (timing, fades, level, volume ramp) by `tools/build_audio.py`; no synthesised audio.
- Status-bar icon `ic_stat_alarm`: Material Symbols Rounded `alarm` glyph (Apache-2.0), exported by `tools/art/notif_icon.py`.
- Fonts: Nunito (SIL OFL 1.1, `design-packs/fonts/nunito`, https://github.com/googlefonts/nunito) and Noto Sans Arabic
  (SIL OFL 1.1, `design-packs/fonts/notosansarabic`). License texts in `assets/fonts/OFL-*.txt`, shown in Settings > Open-source licenses.
- UI icons: Material Symbols Rounded via Flutter `Icons.*_rounded` (Apache-2.0, Google).
- Empty-state illustration: Open Doodles "coffee" by Pablo Stanley (CC0 1.0, https://www.opendoodles.com/), recoloured to the
  Golden Hour theme by `tools/art/recolor_doodle.py` (`assets/illustrations/empty_alarms_{light,dark}.png`).
- App icon: `design-packs/tools/make_icon.py` (variant v1, `tools/art/icon/`): Material Symbols `alarm` + `signal_cellular_alt`
  glyphs (Apache-2.0) on the `sunrise` gradient; installed by `tools/art/install_icon.py` into the Android mipmaps, iOS AppIcon
  and `Store/graphics/icon_512.png`.
- `lullwake_ring_0..2` and `ic_stat_alarm` are kept from the resource shrinker by res/raw/keep.xml.
- Store screenshots (en/tr) are rendered from the real widgets by `tools/shots/store_shots_test.dart` (theme, Nunito, Material icons, Open Doodles); feature graphic by `tools/art/make_feature.py` from the icon + those shots. No other external files.
