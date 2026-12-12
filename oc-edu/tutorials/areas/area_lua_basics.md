---
title: Основы Lua: Переменные и Циклы
category: AREAS
order: 1
completed: false
---

# 🌐 Основы языка Lua

В OpenComputers все программы пишутся на языке **Lua 5.3**.

### 1. Переменные
Переменные объявляются с ключевым словом `local`:
```lua
local steps = 10
local name = "Робот-1"
local isActive = true
```

### 2. Циклы
- **Цикл for** (со счетчиком):
```lua
for i = 1, 4 do
    robot.forward()
    robot.turnRight()
end
```

- **Цикл while** (пока условие истинно):
```lua
while robot.swing() do
    print("Разрушен блок!")
end
```