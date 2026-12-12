---
title: Полное руководство: Сеть и Модемы (Modem API)
category: AREAS
order: 11
completed: false
---

# 📡 Справочник Modem API (Сетевое взаимодействие)

Беспроводные и проводные сетевые карты позволяют передавать сообщения между компьютерами, роботами и дронами.
```lua
local component = require("component")
local event = require("event")
local modem = component.modem
```

### 1. Управление портами
- `modem.open(port: number): boolean` — открыть порт (1 - 65535) для прослушивания входящих пакетов.
- `modem.close([port: number]): boolean` — закрыть порт.
- `modem.isOpen(port: number): boolean` — открыт ли порт.
- `modem.isWireless(): boolean` — является ли модем беспроводным.
- `modem.setStrength(distance: number)` — задать мощность беспроводного передатчика в блоках.

### 2. Отправка сообщений
- `modem.broadcast(port: number, ...)` — широковещательная отправка всем узлам на порту.
- `modem.send(address: string, port: number, ...)` — адресная отправка конкретному компьютеру по UUID.

### 3. Прием сообщений через Event API:
```lua
modem.open(42)
print("Ожидание радиопакета на порту 42...")
local _, _, from, port, dist, message = event.pull("modem_message")
print("Получено от " .. from .. ": " .. tostring(message))
```
