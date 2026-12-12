---
title: Сводный справочник: Все API и Блоки
category: RESOURCES
order: 1
completed: false
---

# 📚 Сводный справочник всех API и блоков

Данный справочник содержит исчерпывающее описание всех команд, функций, блоков палитры и API компонентов OpenComputers, поддерживаемых в визуальном редакторе и командном центре.

---

### 1. 🏃 Робот: Движение (Movement)
Библиотека: `local robot = require("robot")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Forward** | `robot.forward()` | Шаг вперед на 1 блок | `boolean, [string]` (true или nil, reason) |
| **Back** | `robot.back()` | Шаг назад на 1 блок | `boolean, [string]` (true или nil, reason) |
| **Up** | `robot.up()` | Подъем вверх на 1 блок | `boolean, [string]` (true или nil, reason) |
| **Down** | `robot.down()` | Спуск вниз на 1 блок | `boolean, [string]` (true или nil, reason) |
| **Turn Left** | `robot.turnLeft()` | Поворот влево на 90 градусов | `boolean` |
| **Turn Right** | `robot.turnRight()` | Поворот вправо на 90 градусов | `boolean` |
| **Turn Around** | `robot.turnAround()` | Разворот на 180 градусов | `boolean` |

---

### 2. ⛏️ Робот: Действия (Actions)
Библиотека: `local robot = require("robot")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Swing** | `robot.swing([side])` | Разрушение блока / удар перед собой | `boolean, [string]` (тип: 'block'/'entity') |
| **Swing Up** | `robot.swingUp([side])` | Разрушение блока над собой | `boolean, [string]` |
| **Swing Down** | `robot.swingDown([side])` | Разрушение блока под собой | `boolean, [string]` |
| **Place** | `robot.place([side])` | Установка блока из активного слота вперед | `boolean, [string]` |
| **Place Up** | `robot.placeUp([side])` | Установка блока над собой | `boolean, [string]` |
| **Place Down** | `robot.placeDown([side])` | Установка блока под собой | `boolean, [string]` |
| **Use** | `robot.use([side])` | Использование предмета (ПКМ) вперед | `boolean, [string]` |
| **Use Up** | `robot.useUp([side])` | Использование предмета (ПКМ) вверх | `boolean, [string]` |
| **Use Down** | `robot.useDown([side])` | Использование предмета (ПКМ) вниз | `boolean, [string]` |
| **Drain** | `robot.drain([amount])` | Забор жидкости из блока впереди во внутренний бак | `boolean, [string]` |
| **Drain Up** | `robot.drainUp([amount])` | Забор жидкости из блока сверху | `boolean, [string]` |
| **Drain Down** | `robot.drainDown([amount])` | Забор жидкости из блока снизу | `boolean, [string]` |
| **Fill** | `robot.fill([amount])` | Вылить жидкость из бака в блок перед собой | `boolean, [string]` |
| **Fill Up** | `robot.fillUp([amount])` | Вылить жидкость из бака в блок сверху | `boolean, [string]` |
| **Fill Down** | `robot.fillDown([amount])` | Вылить жидкость из бака в блок снизу | `boolean, [string]` |

---

### 3. 🎒 Робот: Инвентарь (Robot Inventory)
Библиотека: `local robot = require("robot")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Select Slot** | `robot.select(slot)` | Выбрать активный слот (от 1 до 16) | `number` (выбранный слот) |
| **Count in Slot** | `robot.count([slot])` | Количество предметов в слоте (по умолч. активный) | `number` (количество) |
| **Space in Slot** | `robot.space([slot])` | Сколько предметов еще поместится в слот | `number` (свободное место) |
| **Drop** | `robot.drop([count])` | Выбросить предметы из активного слота вперед | `boolean, [string]` |
| **Drop Up** | `robot.dropUp([count])` | Выбросить предметы вверх | `boolean, [string]` |
| **Drop Down** | `robot.dropDown([count])` | Выбросить предметы вниз | `boolean, [string]` |
| **Suck** | `robot.suck([count])` | Подобрать предметы с земли или из сундука спереди | `boolean, [string]` |
| **Suck Up** | `robot.suckUp([count])` | Подобрать предметы сверху | `boolean, [string]` |
| **Suck Down** | `robot.suckDown([count])` | Подобрать предметы снизу | `boolean, [string]` |
| **Transfer** | `robot.transferTo(toSlot, [count])` | Переместить предметы между слотами инвентаря | `boolean` |
| **Inventory Size** | `robot.inventorySize()` | Общее количество слотов инвентаря робота | `number` |
| **Compare To Slot** | `robot.compareTo(otherSlot)` | Сравнить активный слот с другим слотом | `boolean` |

---

### 4. 📡 Робот: Сенсоры и диагностика (Robot Data)
Библиотека: `local robot = require("robot")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Detect** | `robot.detect()` | Проверка наличия твердого блока перед собой | `boolean` |
| **Detect Up** | `robot.detectUp()` | Проверка наличия блока над собой | `boolean` |
| **Detect Down** | `robot.detectDown()` | Проверка наличия блока под собой | `boolean` |
| **Compare** | `robot.compare()` | Совпадает ли блок перед собой с предметом в руке | `boolean` |
| **Compare Up** | `robot.compareUp()` | Совпадает ли блок сверху с предметом в руке | `boolean` |
| **Compare Down** | `robot.compareDown()` | Совпадает ли блок снизу с предметом в руке | `boolean` |
| **Robot Name** | `robot.name()` | Имя робота | `string` |
| **Durability** | `robot.durability()` | Текущая прочность экипированного инструмента | `number` (0.0 .. 1.0) |
| **Robot Level** | `robot.level()` | Уровень опыта робота | `number` |
| **Tank Level** | `robot.tankLevel()` | Объем жидкости во внутреннем баке | `number` (в mB) |
| **Tank Space** | `robot.tankSpace()` | Оставшееся место во внутреннем баке | `number` (в mB) |

---

### 5. ⚡ OC: Компьютер и Энергия (Computer API)
Библиотека: `local computer = require("computer")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Energy** | `computer.energy()` | Текущий запас энергии в буфере | `number` |
| **Max Energy** | `computer.maxEnergy()` | Максимальная энергоемкость буфера | `number` |
| **Uptime** | `computer.uptime()` | Время работы компьютера в секундах | `number` |
| **Free Memory** | `computer.freeMemory()` | Объем свободной оперативной памяти | `number` (в байтах) |
| **Total Memory** | `computer.totalMemory()` | Общий объем установленной памяти | `number` (в байтах) |
| **Pull Signal** | `computer.pullSignal([timeout])` | Ожидание сигнала / прерывания шины | `string, ...` |
| **Beep** | `computer.beep([freq, dur])` | Звуковой сигнал через встроенный спикер | `void` |
| **Shutdown** | `computer.shutdown()` | Выключить компьютер | `void` |
| **Reboot** | `computer.reboot()` | Перезагрузить компьютер | `void` |

---

### 6. 🛸 OC: Дроны (Drone API)
Компонент: `local drone = component.drone`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Drone Move** | `drone.move(dx, dy, dz)` | Задать целевое смещение полета (макс. 8 блоков) | `void` |
| **Drone Offset** | `drone.getOffset()` | Оставшаяся дистанция до целевой точки (0 = прилетел) | `number` |
| **Drone Velocity** | `drone.getVelocity()` | Текущая скорость полета дрона | `number` |
| **Drone Status** | `drone.setStatusText(status)` | Установить текст статуса дрона | `void` |
| **Get Status** | `drone.getStatusText()` | Получить текущую строку статуса | `string` |
| **Drone Light** | `drone.setLightColor(rgb)` | Изменить цвет светодиода дрона (например 0x00FF00) | `void` |
| **Get Light** | `drone.getLightColor()` | Текущий цвет подсветки дрона в RGB | `number` |

---

### 7. 🔴 OC: Редстоун (Redstone API)
Компонент: `local rs = component.redstone`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **RS Input** | `redstone.getInput(side)` | Уровень входящего редстоун-сигнала (0..15) | `number` |
| **RS Output** | `redstone.setOutput(side, value)` | Установить силу выходного сигнала (0..15) | `number` (прошлый уровень) |
| **RS Bundled In** | `redstone.getBundledInput(side, color)` | Входящий сигнал цвета по изолированному кабелю | `number` (0..255) |
| **RS Bundled Out** | `redstone.setBundledOutput(side, color, val)` | Передать сигнал цвета по изолированному кабелю | `void` |

---

### 8. 📡 OC: Сеть и Модемы (Modem API)
Компонент: `local modem = component.modem`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Open Port** | `modem.open(port)` | Открыть порт (1..65535) для приема пакетов | `boolean` |
| **Close Port** | `modem.close([port])` | Закрыть порт (или все порты) | `boolean` |
| **Send Message** | `modem.send(addr, port, ...)` | Отправить адресное сообщение компьютеру по UUID | `boolean` |
| **Broadcast** | `modem.broadcast(port, ...)` | Отправить широковещательный пакет всем узлам | `boolean` |
| **Is Wireless** | `modem.isWireless()` | Проверить, является ли карта беспроводной | `boolean` |
| **Set Strength** | `modem.setStrength(dist)` | Установить дальность беспроводного сигнала (в блоках) | `void` |
| **Get Strength** | `modem.getStrength()` | Текущая дальность передачи | `number` |

---

### 9. 🛠️ OC: Модули расширения (Peripherals)
Компоненты: `geolyzer`, `navigation`, `crafting`, `inventory_controller`, `tank_controller`, `hologram`, `gpu`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Scan Block** | `geolyzer.scan(x, z)` | Сканировать вертикальный столб пород от -32 до +31 | `table` (массив плотностей) |
| **Analyze Side** | `geolyzer.analyze(side)` | Детальный анализ блока на стороне side | `table` |
| **Get GPS Pos** | `{navigation.getPosition()}` | Получить мировые координаты X, Y, Z по карте | `table` `{x, y, z}` |
| **Get Facing** | `navigation.getFacing()` | Направление взгляда робота в мире (по Side API) | `number` |
| **Find Waypoints** | `navigation.findWaypoints(range)` | Поиск установленных радиомаяков (Waypoints) | `table` |
| **Craft Items** | `crafting.craft([count])` | Скрафтить предметы по сетке крафта в инвентаре | `boolean` |
| **Item in Slot** | `inventory_controller.getStackInSlot(side, slot)` | Информация о предмете во внешнем контейнере | `table` |
| **Inventory Size (Side)** | `inventory_controller.getInventorySize(side)` | Количество слотов во внешнем контейнере | `number` |
| **Drop Into Slot** | `inventory_controller.dropIntoSlot(side, slot, count)` | Положить предмет в конкретный слот сундука | `boolean` |
| **Suck From Slot** | `inventory_controller.suckFromSlot(side, slot, count)` | Забрать предмет из конкретного слота сундука | `boolean` |
| **Fluid in Tank** | `tank_controller.getFluidInTank(side, tank)` | Информация о жидкости во внешнем резервуаре | `table` |
| **Holo Clear** | `hologram.clear()` | Очистить проекцию 3D голограммы | `void` |
| **Holo Set Voxel** | `hologram.set(x, y, z, val)` | Установить воксель в 3D проекторе | `void` |
| **GPU Set Text** | `gpu.set(x, y, text)` | Напечатать текст на мониторе по координатам | `boolean` |
| **GPU Fill** | `gpu.fill(x, y, w, h, char)` | Заполнить прямоугольник на экране символом | `boolean` |
| **GPU Set Resolution** | `gpu.setResolution(w, h)` | Задать разрешение экрана в символах | `boolean` |
| **GPU Get Resolution** | `{gpu.getResolution()}` | Текущее разрешение экрана | `table` `{w, h}` |

---

### 10. 🔌 OC: Компоненты (Component API)
Библиотека: `local component = require("component")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Get Component** | `component.get(addr)` | Найти полный UUID адрес компонента по префиксу | `string` |
| **Is Available** | `component.isAvailable(type)` | Проверить, подключен ли компонент указанного типа | `boolean` |
| **Proxy** | `component.proxy(addr)` | Создать удобный прокси-объект для вызова методов | `table` |
| **Invoke Method** | `component.invoke(addr, method, ...)` | Вызвать метод компонента напрямую без прокси | `any` |
| **List Components** | `component.list([filter])` | Получить таблицу доступных компонентов `{ [uuid] = type }` | `table` |
| **Component Type** | `component.type(addr)` | Узнать тип устройства по его адресу | `string` |
| **Component Doc** | `component.doc(addr, method)` | Встроенная справка и сигнатура метода | `string` |

---

### 11. 🔔 OC: События и Сигналы (Event API)
Библиотека: `local event = require("event")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Pull Event** | `event.pull([timeout])` | Ожидание любого системного события из очереди | `string, ...` |
| **Pull Filtered** | `event.pull(name)` | Ожидание события с заданным именем (напр. 'modem_message') | `string, ...` |
| **Push Event** | `event.push(name, data)` | Отправить пользовательский сигнал в очередь событий | `boolean` |
| **Listen Event** | `event.listen(name, fn)` | Зарегистрировать функцию постоянной обработки события | `boolean` |
| **Ignore Event** | `event.ignore(name, fn)` | Отменить регистрацию функции обработки события | `boolean` |
| **Timer** | `event.timer(interval, fn)` | Запустить периодический вызов функции каждые N секунд | `number` (ID таймера) |
| **Cancel Timer** | `event.cancel(id)` | Остановить активный таймер по его ID | `boolean` |

---

### 12. 📁 OC: Файлы (Filesystem API)
Библиотека: `local fs = require("filesystem")`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **File Exists** | `fs.exists(path)` | Проверить существование файла или папки | `boolean` |
| **Is Directory** | `fs.isDirectory(path)` | Является ли указанный путь папкой | `boolean` |
| **List Files** | `fs.list(path)` | Таблица всех файлов и папок в директории | `table` |
| **Make Dir** | `fs.makeDirectory(path)` | Создать новую папку | `boolean` |
| **Remove File** | `fs.remove(path)` | Удалить файл или директорию | `boolean` |
| **Open File** | `fs.open(path, mode)` | Открыть файл в режиме 'r' (чтение) или 'w' (запись) | `table` (дескриптор файла) |
| **Read File** | `fs.read(handle, count)` | Прочитать count байт из открытого файла | `string` |
| **Write File** | `fs.write(handle, data)` | Записать строку в открытый файл | `boolean` |
| **Close File** | `fs.close(handle)` | Закрыть дескриптор файла | `void` |
| **File Size** | `fs.size(path)` | Размер файла в байтах | `number` |
| **Copy File** | `fs.copy(from, to)` | Скопировать файл | `boolean` |
| **Rename File** | `fs.rename(from, to)` | Переименовать или переместить файл | `boolean` |

---

### 13. ⏱️ Система и ОС (System / OS)
Библиотека: `os`

| Блок | Lua-команда | Описание | Возвращаемое значение |
| --- | --- | --- | --- |
| **Sleep** | `os.sleep(seconds)` | Приостановить выполнение программы на указанное время | `void` |
| **Time** | `os.time()` | Игровое время суток в мире Minecraft (0.0 .. 24.0) | `number` |
| **Date** | `os.date()` | Текущая строковая дата и время | `string` |
| **Подключить** | `local api = require("api")` | Подключение стандартной библиотеки OpenOS | `table` |

---

### 14. 🧭 Стороны и Цвета (Sides & Colors)
Библиотеки: `sides`, `colors`

- **Стороны света и грани**:
  `sides.bottom` / `sides.down` (`0`), `sides.top` / `sides.up` (`1`),
  `sides.back` / `sides.north` (`2`), `sides.front` / `sides.south` (`3`),
  `sides.right` / `sides.west` (`4`), `sides.left` / `sides.east` (`5`).
- **Цвета (Colors)**:
  `colors.white` (0), `colors.orange` (1), `colors.magenta` (2), `colors.lightblue` (3), `colors.yellow` (4), `colors.lime` (5), `colors.pink` (6), `colors.gray` (7), `colors.silver` (8), `colors.cyan` (9), `colors.purple` (10), `colors.blue` (11), `colors.brown` (12), `colors.green` (13), `colors.red` (14), `colors.black` (15).

---

### 15. 🧩 Базовые алгоритмические блоки Lua

#### Переменные (Variables)
- **Local**: `local x = 0` — объявление локальной переменной
- **Set**: `x = 5` — присваивание значения переменной
- **Get**: `x` — получение значения переменной

#### Функции (Functions)
- **Function**: `function name(args) ... end` — объявление функции
- **Call**: `name(args)` — вызов функции
- **Return**: `return value` — возврат значения из функции

#### Логика и Условия (Logic & Conditions)
- **If**: `if condition then ... end` — условный переход
- **Logic Compare**: `(a == b)`, `(a ~= b)`, `(a < b)`, `(a > b)`, `(a <= b)`, `(a >= b)`
- **And / Or / Not**: `(a and b)`, `(a or b)`, `not a`

#### Циклы (Loops)
- **For**: `for i = 1, count do ... end` — цикл со счетчиком
- **While**: `while condition do ... end` — цикл с предусловием
- **Repeat**: `repeat ... until condition` — цикл с постусловием
- **For Each**: `for k, v in iter do ... end` — перебор таблицы
- **Break**: `break` — досрочный выход из любого цикла

#### Таблицы и Списки (Tables)
- **New Table**: `{}` — создание пустой таблицы
- **Get Item**: `t[key]` — чтение по индексу или ключу
- **Set Item**: `t[key] = val` — запись в таблицу
- **Insert**: `table.insert(t, val)` — добавление элемента в конец
- **Remove**: `table.remove(t, pos)` — удаление по индексу
- **Size**: `#t` — длина массива в таблице
- **Sort**: `table.sort(t)` — сортировка по возрастанию
- **Concat**: `table.concat(t, sep)` — склейка массива в строку
