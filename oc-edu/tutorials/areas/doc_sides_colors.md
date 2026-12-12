---
title: Справочник: Стороны (Sides) и Цвета (Colors)
category: AREAS
order: 12
completed: false
---

# 🧭 Справочник Сторон и Цветов

Библиотеки `sides` и `colors` задают стандартные целочисленные константы OpenComputers.
```lua
local sides = require("sides")
local colors = require("colors")
```

### 1. Стороны (Sides)
| Имя | Индекс | Относительно робота | В мире |
| --- | --- | --- | --- |
| `sides.bottom` / `sides.down` | `0` | Снизу | Снизу (-Y) |
| `sides.top` / `sides.up` | `1` | Сверху | Сверху (+Y) |
| `sides.back` / `sides.north` | `2` | Сзади | Север (-Z) |
| `sides.front` / `sides.south` | `3` | Впереди | Юг (+Z) |
| `sides.right` / `sides.west` | `4` | Справа | Запад (-X) |
| `sides.left` / `sides.east` | `5` | Слева | Восток (+X) |

### 2. Цвета (Colors)
Используются для редстоун-шин, кабелей и светодиодов:
`colors.white` (0), `colors.orange` (1), `colors.magenta` (2), `colors.lightblue` (3), `colors.yellow` (4), `colors.lime` (5), `colors.pink` (6), `colors.gray` (7), `colors.silver` (8), `colors.cyan` (9), `colors.purple` (10), `colors.blue` (11), `colors.brown` (12), `colors.green` (13), `colors.red` (14), `colors.black` (15).
