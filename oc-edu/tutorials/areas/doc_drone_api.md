---
title: Полное руководство: Drone API (Дроны)
category: AREAS
order: 10
completed: false
---

# 🛸 Справочник Drone API

Дроны — это летающие микрокомпьютеры OpenComputers. Управление дроном доступно через компонент `drone`:
```lua
local drone = component.drone
```

### 1. Навигация и полет
- `drone.move(dx: number, dy: number, dz: number)` — задать целевое смещение в пространстве (относительно текущей позиции). Макс. дистанция за шаг — 8 блоков.
- `drone.getOffset(): number` — текущее расстояние до заданной целевой точки (0 если прилетел).
- `drone.getVelocity(): number` — текущая скорость полета дрона.
- `drone.getAcceleration(): number` — текущее ускорение.
- `drone.setAcceleration(acc: number)` — изменить ускорение дрона.

### 2. Подсветка и статусы
- `drone.setLightColor(rgb: number)` — изменить цвет светодиода дрона (в шестнадцатеричном виде, например `0x00FF00` для зеленого).
- `drone.getLightColor(): number` — узнать текущий цвет подсветки.

### 💡 Алгоритм полета по контрольным точкам:
```lua
drone.setLightColor(0x00E5FF)
drone.move(0, 5, 0)
while drone.getOffset() > 0.5 do
    os.sleep(0.5)
end
drone.setLightColor(0x00FF00)
print("Высота набрана!")
```
