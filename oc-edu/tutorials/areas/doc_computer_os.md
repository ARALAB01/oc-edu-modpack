---
title: Полное руководство: Computer & OpenOS
category: AREAS
order: 5
completed: false
---

# ⚡ Справочник Computer API и OpenOS

Библиотека `computer` предоставляет низкоуровневое управление вычислительным узлом и энергией.

### 1. Энергия и статус
- `computer.energy(): number` — текущее количество энергии в буфере робота/компьютера.
- `computer.maxEnergy(): number` — максимальная емкость энергохранилища.
- `computer.uptime(): number` — время работы компьютера с момента включения (в секундах реального времени).
- `computer.freeMemory(): number` — свободный объем оперативной памяти в байтах.
- `computer.totalMemory(): number` — общий установленный объем RAM.

### 2. Управление питанием и сигналы
- `computer.beep([freq: number, dur: number])` — воспроизвести звуковой сигнал через встроенный спикер.
- `computer.shutdown([reboot: boolean])` — выключить компьютер или перезагрузить при передаче `true`.

### 3. Библиотека OS (OpenOS)
- `os.sleep(seconds: number)` — приостановить выполнение программы на указанное время (уступает квант времени другим процессам).
- `os.time(): number` — игровое время Minecraft (в часах от 0.0 до 24.0).
- `os.date([format: string]): string` — форматированная дата и время.
