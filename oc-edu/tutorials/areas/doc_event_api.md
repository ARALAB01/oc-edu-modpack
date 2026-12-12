---
title: Полное руководство: Event API
category: AREAS
order: 7
completed: false
---

# 🔔 Справочник Event API

Событийная модель позволяет компьютеру реагировать на сигналы сети, клики мыши, клавиатуру и таймеры.
```lua
local event = require("event")
```

### 1. Ожидание и фильтрация событий
- `event.pull([timeout: number], [name: string]): string, ...` — ожидает поступления события из очереди. Возвращает имя события и его параметры.
- `event.pullFiltered([timeout: number], filter: function): string, ...` — фильтрует события через предикат.
- `event.push(name: string, ...): boolean` — генерирует пользовательский сигнал в системную очередь событий.

### 2. Таймеры и подписки
- `event.timer(interval: number, callback: function, [times: number]): number` — запускает таймер с вызовом функции каждые `interval` секунд. Возвращает ID таймера.
- `event.cancel(timerId: number): boolean` — останавливает активный таймер.
- `event.listen(name: string, callback: function): boolean` — регистрирует постоянный обработчик на тип события.
- `event.ignore(name: string, callback: function): boolean` — отменяет регистрацию обработчика.
