---
title: Полное руководство: Redstone I/O
category: AREAS
order: 9
completed: false
---

# 🔴 Справочник Redstone API

Управление редстоун-сигналами через плату Redstone Card или блок Redstone I/O.
```lua
local component = require("component")
local rs = component.redstone
local sides = require("sides")
```

### 1. Стандартный сигнал (0 - 15)
- `rs.getInput(side: number): number` — считывает уровень редстоун-сигнала (0..15) с указанной стороны.
- `rs.setOutput(side: number, value: number): number` — устанавливает уровень сигнала (0..15) на указанную сторону.

### 2. Пакетный редстоун (Bundled Redstone, 16 цветов)
- `rs.getBundledInput(side: number, color: number): number` — считывает уровень сигнала цвета `color` (из библиотеки `colors`).
- `rs.setBundledOutput(side: number, color: number, value: number)` — отправляет сигнал указанного цвета по изолированному кабелю.

### 3. Пример охранного контура:
```lua
while true do
    if rs.getInput(sides.front) > 0 then
        print("Обнаружено движение!")
        rs.setOutput(sides.top, 15)
        os.sleep(1)
        rs.setOutput(sides.top, 0)
    end
    os.sleep(0.2)
end
```
