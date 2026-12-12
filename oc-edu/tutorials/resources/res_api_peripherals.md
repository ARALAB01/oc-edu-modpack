---
title: Шпаргалка: Модули, Сеть и Дроны
category: RESOURCES
order: 3
completed: false
---

# 🛸 Быстрая шпаргалка: Модули, Модемы и Дроны

### 1. Дроны (Drone API)
```lua
local drone = component.drone
drone.setLightColor(0x00E5FF)
drone.move(0, 3, 0)
while drone.getVelocity() > 0.05 do
    computer.pullSignal(0.2)
end
```

### 2. Беспроводные модемы (Modem API)
```lua
local modem = component.modem
modem.open(123)
modem.broadcast(123, "Координаты базы:", 100, 64, -200)
```

### 3. Геоанализатор (Geolyzer)
```lua
local geo = component.geolyzer
local scan = geo.scan(0, 0)
```
