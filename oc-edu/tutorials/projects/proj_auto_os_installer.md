---
title: Миссия 4: Автоустановка OpenOS (мини-задачи)
category: PROJECTS
order: 4
completed: false
---

# 💿 Миссия 4: Автоустановка OpenOS по сети

**Цель:** собрать автоматическую станцию записи **OpenOS**. Игрок кладёт пустую дискету в робота → робот вставляет её в компьютер → по **модему** даёт команду → компьютер ставит OpenOS → робот выдаёт готовую дискету игроку!

**Схема:** компьютер с OpenOS + дисковод + `modem` (порт `100`). Напротив — робот с `inventory_controller` + `modem`.

---

## Мини-задача 4.1: Проверка связи по модему
Сначала убедитесь, что компьютер и робот слышат друг друга на порту `100`.

```lua
local PORT = 100
modem.open(PORT)
modem.broadcast(PORT, "ping")
local msg = event.pull("modem_message")
print("Получено событие: " .. tostring(msg))
```
**Чек-лист 4.1:**
- [ ] На обоих устройствах стоит сетевая карта (`modem`)
- [ ] Второе устройство получает сообщение `"ping"` на порту `100`

---

## Мини-задача 4.2: Поиск чистой дискеты (`findTargetDisk`)
На компьютере-станции учимся находить вставленную перезаписываемую дискету (не системный диск `/`).

```lua
function findTargetDisk()
  local disks = component.list("filesystem")
  for addr, ctype in pairs(disks) do
    local proxy = component.proxy(addr)
    if proxy then
      if proxy.isReadOnly() == false then
        return addr
      end
    end
  end
  return nil
end
print("Диск: " .. tostring(findTargetDisk()))
```
**Чек-лист 4.2:**
- [ ] Вставить чистую дискету в дисковод
- [ ] Убедиться, что выводится адрес диска (не `nil`)

---

## Мини-задача 4.3: Станция записи (`os_station.lua` — компьютер)
Слушает порт `100`, запускает установку OpenOS и отправляет `"done"` роботу.

```lua
local PORT = 100
modem.open(PORT)
print("Станция OpenOS готова (порт 100)")
while true do
  local ev = event.pull("modem_message")
  if ev then
    os.sleep(1)
    local diskAddr = findTargetDisk()
    if diskAddr then
      os.execute("install --from=openos")
      modem.broadcast(PORT, "done")
      print("OpenOS записан!")
    end
    if not diskAddr then
      modem.broadcast(PORT, "error")
      print("Ошибка: диск не найден")
    end
  end
end
```
**Чек-лист 4.3:**
- [ ] Запустить `os_station.lua` на компьютере-станции
- [ ] Проверить, что при получении `"install_os"` запускается установка и уходит ответ `"done"`

---

## Мини-задача 4.4: Робот-оператор (`os_robot.lua` — робот)
Ждёт дискету в слоте `1`, меняет её в дисководе, отправляет команду и выдаёт готовую дискету вверх.

```lua
local PORT = 100
local DRIVE_SIDE = sides.front
local inv = component.inventory_controller
modem.open(PORT)
print("Положите дискету в слот 1 робота")
while true do
  local disk = inv.getStackInInternalSlot(1)
  if disk then
    robot.select(2)
    inv.suckFromSlot(DRIVE_SIDE, 1, 1)
    robot.select(1)
    inv.dropIntoSlot(DRIVE_SIDE, 1, 1)
    modem.broadcast(PORT, "install_os")
    local reply = event.pull("modem_message")
    robot.select(1)
    inv.suckFromSlot(DRIVE_SIDE, 1, 1)
    robot.dropUp(1)
    print("Готовая дискета выдана!")
  end
  os.sleep(1)
end
```
**Финальный чек-лист:**
- [ ] Запущен `os_station.lua` на компьютере
- [ ] Запущен `os_robot.lua` на роботе
- [ ] Положили пустую дискету в слот 1 робота → получили готовую дискету с OpenOS!
