# Range overflow

**Status:** live, as of 2026-07, per line 536

## What it is
A card whose cited range runs off the end of the file: it says its blocks live at lines 536 to 999999, and the far end of that range is outside the source.

## If you change this
**Hits:** the bounds of the file itself.
**Does not hit:** the source, which wins.
