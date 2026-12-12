---
title: Миссия 3: Сборщик роботов (мини-задачи + inv_utils)
category: PROJECTS
order: 3
completed: false
---

# 🤖 Миссия 3: Сборщик роботов и библиотека `inv_utils`

**Цель:** разбить большую задачу на **маленькие изолированные функции**, проверить каждую отдельно и объединить их в библиотеку **`/lib/inv_utils.lua`**.

**Что нужно на базе:** робот с `inventory_controller`, рядом **Сборщик электроники** (`assembler`) с энергией и адаптером.
@items: opencomputers:assembler|Сборщик электроники (Assembler)|res_oc_station

---

## 🧠 Схема работы автосборщика
```mermaid
flowchart LR
    A["1. scanContainer
(скан эталона)"] --> B["2. unloadFromAssembler
(выгрузка в робота)"]
    B --> C{"3. checkRecipe
(хватает деталей?)"}
    C -->|Нет| D["Стоп: список
недостающих"]
    C -->|Да| E["4. loadToAssembler
(загрузка по слотам)"]
    E --> F["5. startAndWait
(сборка робота)"]
```

---

## 🧩 Типы данных и зачем переводить значения
В Lua и в блоках редактора у каждого значения есть **тип**:

| Тип | Пример | Зачем нужен в сборщике |
|---|---|---|
| **Число (`number`)** | `1`, `16`, `stack.size` | Номер слота, количество деталей, пауза `os.sleep(1)` |
| **Текст (`string`)** | `"minecraft:iron_ingot"`, `"idle"` | Имя детали (`stack.name`), статус сборщика, сообщения в `print` |
| **Логический (`boolean`)** | `true`, `false` | Результат проверки `checkRecipe` (хватает или нет) |
| **Таблица / Список (`table`)** | `recipe`, `item` | Список всех деталей или словарь одной детали (`slot`, `name`, `count`) |
| **Пусто (`nil`)** | `nil` | Ничего не найдено (пустой слот или деталь отсутствует) |

### Перевод из одного типа в другой:
- **`tostring(x)`** — превращает **число, `boolean` или `nil` в текст**. Нужно перед выводом или склейкой через `..`:
  - `"Слот: " .. tostring(found)` — безопасно работает, даже если `found == nil`!
  - В блоках: `To String` из категории **Текст / Строки**.
- **`tonumber(s)`** — превращает **текст в число**, если пользователь ввёл `"12"` и нужно сложить/сравнить с `5`.
  - В блоках: `To Number` из категории **Текст / Строки**.
- **`#t`** — возвращает **число элементов** в списке (тип `number`). Для вывода в `print` тоже оборачиваем в `tostring(#recipe)`.
- **Важно:** в Lua строки склеиваются оператором **`..`**, а не `+`!

---

## 🔒 Зачем нужны `local` переменные и обычные (глобальные)?
Представьте два способа хранить записи:
- **`local` переменная** — это **личный блокнот внутри функции**. Она существует только между `function ...` (или `if ...` / `for ...`) и `end`. Вышли за `end` — её больше нет, и она **не мешает** другим функциям!
- **Обычная (глобальная) переменная** (без `local`) — это **общая доска на всю программу**. Любая функция может её случайно перезаписать.

```mermaid
flowchart TD
    G["Глобальная (без local)
size = 16 (общая для всех!)"]
    subgraph F1["Функция scanContainer"]
        L1["local size = 9
(видна только тут)"]
    end
    subgraph F2["Функция unloadFromAssembler"]
        L2["local size = 12
(не ломает F1!)"]
    end
```

**Простое правило:**
- Почти **всегда** используйте `local` для временных переменных (`local size`, `local slot`, `local stack`, `local item`).
- Без `local` объявляйте только то, что реально должно быть доступно **из любого места программы** (например, общие функции библиотеки или константы).

---

## Мини-задача 3.1: Сканер шаблона (`scanContainer`)
Читает все непустые слоты сборщика/сундука и складывает детали в список `recipe`.

```lua
local inv = component.inventory_controller
function scanContainer(side)
  local recipe = {}
  local size = inv.getInventorySize(side)
  if not size then
    return recipe
  end
  for slot = 1, size do
    local stack = inv.getStackInSlot(side, slot)
    if stack then
      local item = {}
      item["slot"] = slot
      item["name"] = stack.name
      item["count"] = stack.size
      table.insert(recipe, item)
    end
  end
  return recipe
end
local testRecipe = scanContainer(sides.front)
print("Найдено деталей: " .. tostring(#testRecipe))
```
**Чек-лист 3.1:**
- [ ] Положить 2–3 любые детали в сборщик перед роботом
- [ ] Запустить тест и убедиться, что `#testRecipe` совпадает с числом занятых слотов

---

## Мини-задача 3.2: Поиск детали в роботе (`findItemInRobot`)
Находит номер слота в собственном инвентаре робота по `name` или `label`.

```lua
local inv = component.inventory_controller
function findItemInRobot(targetName)
  local invSize = robot.inventorySize()
  for slot = 1, invSize do
    local stack = inv.getStackInInternalSlot(slot)
    if stack then
      if stack.name == targetName then
        return slot
      end
    end
  end
  return nil
end
local found = findItemInRobot("minecraft:cobblestone")
print("Слот детали: " .. tostring(found))
```
**Чек-лист 3.2:**
- [ ] Положить тестовый предмет в слот 3 робота
- [ ] Подставить его `name` и убедиться, что вернулся слот `3`
- [ ] Убрать предмет и убедиться, что вернулся `nil`

---

## Мини-задача 3.3: Подсчёт количества (`countItemInRobot`)
Суммирует количество одинаковых деталей по всем слотам робота.

```lua
local inv = component.inventory_controller
function countItemInRobot(targetName)
  local total = 0
  local invSize = robot.inventorySize()
  for slot = 1, invSize do
    local stack = inv.getStackInInternalSlot(slot)
    if stack then
      if stack.name == targetName then
        total = total + stack.size
      end
    end
  end
  return total
end
print("Всего: " .. tostring(countItemInRobot("minecraft:cobblestone")))
```
**Чек-лист 3.3:**
- [ ] Разложить один тип предмета по 2 разным слотам (например 4 и 6)
- [ ] Убедиться, что вывело `Всего: 10`

---

## Мини-задача 3.4: Проверка рецепта (`checkRecipe`)
Проверяет, хватает ли всех ингредиентов из списка `recipe`. Возвращает `true`, если всего хватает, и `false`, если чего-то нет.

```lua
function checkRecipe(recipe)
  for i = 1, #recipe do
    local item = recipe[i]
    local have = countItemInRobot(item["name"])
    if have < item["count"] then
      print("Не хватает: " .. item["name"])
      return false
    end
  end
  return true
end
```
**Чек-лист 3.4:**
- [ ] Убрать одну деталь из робота → функция должна вывести `Не хватает: ...` и вернуть `false`
- [ ] Вернуть деталь → функция должна вернуть `true`

---

## Мини-задача 3.5: Выгрузка из сборщика (`unloadFromAssembler`)
Забирает все предметы из сборщика в инвентарь робота.

```lua
local inv = component.inventory_controller
function unloadFromAssembler(side)
  local size = inv.getInventorySize(side)
  if not size then
    return false
  end
  for slot = 1, size do
    local stack = inv.getStackInSlot(side, slot)
    if stack then
      inv.suckFromSlot(side, slot, stack.size)
    end
  end
  return true
end
unloadFromAssembler(sides.front)
print("Сборщик очищен!")
```
**Чек-лист 3.5:**
- [ ] Положить детали в сборщик и запустить функцию
- [ ] Все детали переехали в инвентарь робота, сборщик пуст

---

## Мини-задача 3.6: Загрузка в сборщик (`loadToAssembler`)
Находит каждую деталь рецепта в роботе и кладёт её ровно в нужный слот сборщика.

```lua
local inv = component.inventory_controller
function loadToAssembler(side, recipe)
  for i = 1, #recipe do
    local item = recipe[i]
    local slot = findItemInRobot(item["name"])
    if not slot then
      return false
    end
    robot.select(slot)
    inv.dropIntoSlot(side, item["slot"], item["count"])
  end
  return true
end
```
**Чек-лист 3.6:**
- [ ] Детали лежат в роботе в случайных слотах
- [ ] После запуска все детали легли в свои слоты в сборщике

---

## Мини-задача 3.7: Запуск сборки (`startAndWait`)
Запускает `assembler.start()` и ждёт, пока `assembler.status()` станет `"idle"`.

```lua
function startAndWait()
  assembler.start()
  while true do
    local status = assembler.status()
    if status == "idle" then
      break
    end
    os.sleep(1)
  end
  print("Сборка завершена!")
end
```
**Чек-лист 3.7:**
- [ ] Сборщик подключён к энергии и заполнен компонентами робота
- [ ] После запуска начинается сборка, по окончании в терминал выводится `Сборка завершена!`

---

## Финал: Сборка робота по шаблону (`builder.lua`)
```lua
local sides = require("sides")
local invUtils = require("inv_utils")
local asmSide = sides.front
print("1) Сканирую шаблон...")
local recipe = invUtils.scanContainer(asmSide)
print("Найдено деталей: " .. tostring(#recipe))
print("2) Выгружаю детали...")
invUtils.unloadFromAssembler(asmSide)
print("3) Проверяю наличие...")
local ok = invUtils.checkRecipe(recipe)
if not ok then
  print("Сборка отменена: не хватает деталей")
  return
end
print("4) Загружаю детали...")
invUtils.loadToAssembler(asmSide, recipe)
print("5) Запускаю сборку!")
invUtils.startAndWait()
print("Готово! Новый робот собран!")
```
**Финальный чек-лист:**
- [ ] Все функции 3.1–3.7 проверены отдельно
- [ ] Робот сам сканирует эталон, выгружает, проверяет, загружает и собирает нового робота!
