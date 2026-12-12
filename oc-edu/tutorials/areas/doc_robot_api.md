---
title: Полное руководство: Robot API
category: AREAS
order: 3
completed: false
---

# 🤖 Полный справочник Robot API

Библиотека `robot` предоставляет высокоуровневый интерфейс для управления роботом в OpenComputers. Для подключения используйте:
```lua
local robot = require("robot")
```

### 1. Движение (Movement)
Все функции перемещения возвращают `true` при успехе, либо `nil, reason` при ошибке (например, `obstacle` или `not enough energy`).
- `robot.forward(): boolean` — сделать шаг вперед.
- `robot.back(): boolean` — сделать шаг назад.
- `robot.up(): boolean` — подняться на 1 блок вверх.
- `robot.down(): boolean` — опуститься на 1 блок вниз.
- `robot.turnLeft()` — повернуться налево на 90 градусов.
- `robot.turnRight()` — повернуться направо на 90 градусов.
- `robot.turnAround()` — развернуться на 180 градусов.

### 2. Действия (Actions)
- `robot.swing([side: number]): boolean, [string]` — взмах инструментом впереди (ломает блок или атакует моба). Возвращает `true` и тип цели (`block`, `entity`, `fire`).
- `robot.swingUp([side: number]): boolean, [string]` — взмах инструментом вверх.
- `robot.swingDown([side: number]): boolean, [string]` — взмах инструментом вниз.
- `robot.place([side: number]): boolean, [string]` — установить блок из выбранного слота впереди.
- `robot.placeUp([side: number]): boolean, [string]` — установить блок над собой.
- `robot.placeDown([side: number]): boolean, [string]` — установить блок под собой.
- `robot.use([side: number]): boolean` — применить предмет (правый клик) вперед.
- `robot.useUp([side: number]): boolean` — применить предмет вверх.
- `robot.useDown([side: number]): boolean` — применить предмет вниз.
- `robot.drain([amount: number]): boolean` — откачать жидкость из блока впереди во внутренний бак.
- `robot.fill([amount: number]): boolean` — вылить жидкость из внутреннего бака в блок впереди.

### 3. Инвентарь (Inventory)
- `robot.select(slot: number): number` — выбрать активный слот (от 1 до 16).
- `robot.count([slot: number]): number` — количество предметов в слоте (по умолчанию активный).
- `robot.space([slot: number]): number` — сколько еще предметов поместится в слот.
- `robot.drop([count: number]): boolean` — выбросить предметы из активного слота вперед.
- `robot.dropUp([count: number]): boolean` — выбросить предметы вверх.
- `robot.dropDown([count: number]): boolean` — выбросить предметы вниз.
- `robot.suck([count: number]): boolean` — подобрать предметы с земли впереди.
- `robot.suckUp([count: number]): boolean` — подобрать предметы сверху.
- `robot.suckDown([count: number]): boolean` — подобрать предметы снизу.
- `robot.transferTo(toSlot: number, [count: number]): boolean` — переместить предметы между внутренними слотами.
- `robot.inventorySize(): number` — общее количество слотов инвентаря робота.
- `robot.compareTo(otherSlot: number): boolean` — сравнить предмет в активном слоте со слотом `otherSlot`.

### 4. Сенсоры и диагностика (Sensors & Data)
- `robot.detect(): boolean` — проверяет наличие непроходимого твердого блока впереди.
- `robot.detectUp(): boolean` — проверяет наличие блока сверху.
- `robot.detectDown(): boolean` — проверяет наличие блока снизу.
- `robot.name(): string` — имя робота.
- `robot.durability(): number` — текущая прочность экипированного инструмента.
- `robot.level(): number` — уровень опыта робота (увеличивается при работе).
- `robot.tankLevel(): number` — текущий объем жидкости во встроенном баке.
- `robot.tankSpace(): number` — оставшееся место во встроенном баке.
