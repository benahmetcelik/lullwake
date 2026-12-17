"""Status-bar icon: the Material Symbols Rounded "alarm" glyph (filled, Apache-2.0) from design-packs, exported as a
white Android vector drawable. Needs: pip install fonttools."""
import os
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
font = TTFont(os.path.join(ROOT, '..', 'design-packs/icons/material-symbols/MaterialSymbolsRounded.ttf'))
font = instantiateVariableFont(font, {'FILL': 1, 'wght': 500, 'opsz': 24, 'GRAD': 0})
glyphs = font.getGlyphSet()
name = next(n for n in ('alarm', 'alarm_on') if n in glyphs)
em = font['head'].unitsPerEm
pen = SVGPathPen(glyphs)
glyphs[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, em)))  # font units are y-up
with open(os.path.join(ROOT, 'android/app/src/main/res/drawable/ic_stat_alarm.xml'), 'w') as f:
    f.write(f'''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp"
    android:viewportWidth="{em}" android:viewportHeight="{em}">
    <path android:fillColor="#FFFFFFFF" android:pathData="{pen.getCommands()}" />
</vector>
''')
