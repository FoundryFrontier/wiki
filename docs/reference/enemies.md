# Enemies

_This page is generated from `defs.gd`. Base stats are before wave scaling._

| Enemy | HP | Speed (px/s) | Damage | Range (px) | Size | Colour |
|---|---|---|---|---|---|---|
| Boss | 500 | 8 | 25 per 0.8 s | 12 | r11 | `#c02020` |
| Fast | 18 | 30 | 3 per 0.8 s | 7 | r3 | `#d0a030` |
| Grunt | 30 | 14 | 4 per 0.8 s | 7 | r4 | `#9c3b3b` |
| Heavy | 120 | 10 | 10 per 0.8 s | 8 | r6 | `#6a3a7a` |

One tile is 16 px. Multiply HP by `1 + 0.12 x wave` to get the real value.
