---
title: Шпаргалка: Robot API (Движение, Действия, Инвентарь)
category: RESOURCES
order: 2
completed: false
---

# 🤖 Быстрая шпаргалка по Robot API

Библиотека `robot` — основной инструмент автоматизации в Minecraft.

```lua
local robot = require("robot")
```

### Команды в один клик:
- `robot.forward()` / `robot.back()` — движение вперед/назад
- `robot.up()` / `robot.down()` — подъем/спуск
- `robot.turnLeft()` / `robot.turnRight()` / `robot.turnAround()` — повороты
- `robot.swing()` / `robot.swingUp()` / `robot.swingDown()` — копание/удар
- `robot.place()` / `robot.placeUp()` / `robot.placeDown()` — установка блоков
- `robot.select(slot)` — выбор активного слота (1..16)
- `robot.suck([count])` / `robot.drop([count])` — сбор и сброс предметов
