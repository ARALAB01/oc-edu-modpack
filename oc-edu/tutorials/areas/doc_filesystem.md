---
title: Полное руководство: Filesystem API
category: AREAS
order: 6
completed: false
---

# 📁 Справочник Filesystem API

Файловая система OpenOS позволяет управлять файлами на жестких дисках, дискетах и в памяти `/tmp`.
```lua
local fs = require("filesystem")
```

### 1. Проверка и навигация
- `fs.exists(path: string): boolean` — существует ли файл или папка по указанному пути.
- `fs.isDirectory(path: string): boolean` — является ли путь каталогом.
- `fs.list(path: string): table` — список файлов и папок в директории.
- `fs.size(path: string): number` — размер файла в байтах.
- `fs.makeDirectory(path: string): boolean` — создать новую директорию.
- `fs.remove(path: string): boolean` — удалить файл или каталог.
- `fs.copy(from: string, to: string): boolean` — скопировать файл.
- `fs.rename(from: string, to: string): boolean` — переместить или переименовать файл.

### 2. Чтение и запись файлов
```lua
local fs = require("filesystem")
-- Запись в файл
local handle = fs.open("/home/log.txt", "w")
fs.write(handle, "Робот закончил смену успешно!\n")
fs.close(handle)

-- Чтение файла
local rHandle = fs.open("/home/log.txt", "r")
local content = fs.read(rHandle, math.huge)
fs.close(rHandle)
print(content)
```
