---
title: Полное руководство: Модули (Гео/Нав/Крафт/Инвентарь)
category: AREAS
order: 8
completed: false
---

# 🛠️ Справочник Модулей и Расширений

### 1. Геоанализатор (Geolyzer)
Позволяет сканировать породу вокруг робота.
- `geolyzer.scan(x: number, z: number): table` — возвращает столбец плотностей блоков от -32 до +31 по вертикали.
- `geolyzer.analyze(side: number): table` — подробный анализ блока на указанной стороне (твердость, имя).

### 2. Модуль навигации (Navigation Upgrade)
- `navigation.getPosition(): number, number, number` — текущие абсолютные координаты X, Y, Z в мире (требуется карта в модуле).
- `navigation.getFacing(): number` — текущее направление взгляда робота (по Side API).
- `navigation.findWaypoints(range: number): table` — поиск установленных радиомаяков (Waypoints) в радиусе `range`.

### 3. Модуль крафта (Crafting Upgrade)
- `crafting.craft([count: number]): boolean` — собирает рецепт крафта, разложенный в верхних слотах 1-3, 5-7, 9-11 инвентаря робота.

### 4. Контроллер инвентаря (Inventory Controller)
- `inventory_controller.getInventorySize(side: number): number` — размер внешнего сундука или хранилища на стороне `side`.
- `inventory_controller.getStackInSlot(side: number, slot: number): table` — получить информацию о предмете во внешнем контейнере.
- `inventory_controller.dropIntoSlot(side: number, slot: number, [count: number]): boolean` — положить предмет в конкретный слот сундука.
- `inventory_controller.suckFromSlot(side: number, slot: number, [count: number]): boolean` — забрать предмет из конкретного слота сундука.
