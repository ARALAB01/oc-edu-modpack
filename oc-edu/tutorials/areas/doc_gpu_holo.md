---
title: Полное руководство: GPU и Голограммы
category: AREAS
order: 13
completed: false
---

# 🖥️ Справочник GPU и Голограмм

### 1. Видеокарта (GPU)
```lua
local gpu = component.gpu
```
- `gpu.bind(screenAddress: string): boolean` — привязать GPU к монитору.
- `gpu.getResolution(): number, number` — текущее разрешение экрана (символов в ширину и высоту).
- `gpu.setResolution(w: number, h: number)` — изменить разрешение.
- `gpu.set(x: number, y: number, text: string)` — вывести строку символов по координатам.
- `gpu.fill(x: number, y: number, w: number, h: number, char: string)` — заполнить прямоугольник символом.
- `gpu.setForeground(color: number)` — цвет текста (RGB или палитра).
- `gpu.setBackground(color: number)` — цвет фона.

### 2. Голографический проектор (Hologram Projector)
Проецирует 3D воксельную модель (48x32x48 или 96x32x96):
- `hologram.clear()` — очистить проекцию.
- `hologram.set(x: number, y: number, z: number, value: number)` — установить воксель (0 - воздух, 1-3 - цвет).
- `hologram.setScale(scale: number)` — масштаб проекции (0.33 .. 3.0).
- `hologram.setTranslation(x, y, z)` — смещение проекции в пространстве.
