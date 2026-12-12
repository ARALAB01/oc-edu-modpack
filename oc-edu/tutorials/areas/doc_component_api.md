---
title: Полное руководство: Component API
category: AREAS
order: 4
completed: false
---

# 🔌 Справочник Component API

Компоненты — это аппаратные узлы (видеокарта, модем, редстоун-контроллер, геоанализатор), подключенные к шине компьютера.
```lua
local component = require("component")
```

### 1. Поиск и доступ
- `component.list([filter: string]): table` — возвращает таблицу `{ [address] = type }` всех доступных компонентов.
- `component.isAvailable(type: string): boolean` — проверяет, подключен ли хотя бы один компонент указанного типа.
- `component.get(addressPrefix: string): string` — возвращает полный UUID адрес по префиксу.
- `component.proxy(address: string): table` — создает удобный объект-прокси для вызова методов компонента.

### 2. Прямой вызов методов
- `component.invoke(address: string, method: string, ...): any` — вызывает метод компонента напрямую без создания прокси.
- `component.doc(address: string, method: string): string` — возвращает встроенную сигнатуру и справку метода.
- `component.type(address: string): string` — возвращает точный тип компонента по его адресу.

### 💡 Пример работы с Geolyzer через Component API:
```lua
local component = require("component")
if component.isAvailable("geolyzer") then
    local geo = component.geolyzer
    local scanData = geo.scan(0, 0)
    print("Плотность блока снизу:", scanData[32])
end
```
