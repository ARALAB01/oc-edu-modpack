---
title: Урок 1: Станция сборки и первый робот
category: PROJECTS
order: 0
completed: false
---

# 🛠️ Урок 1: Станция сборки и первый робот

В этом уроке мы построим **станцию сборки роботов**, соберём своего первого программируемого робота, установим на него **OpenOS** и подключим **Планшет OC-EDU**.

---

### 1. Станция сборки и разборки
Установите рядом **Сборщик электроники** (Assembler) и **Разборщик** (Disassembler), подключив их к источнику энергии (например, генератору или конвертеру):
@items: opencomputers:assembler|Сборщик электроники (Assembler)|res_oc_station, opencomputers:disassembler|Разборщик (Disassembler)|res_oc_station
![[screenshot_67407.png]]


---

### 2. Сборка первого робота
Откройте **Сборщик** (кликните по нему иконкой выше, чтобы прочитать про каждый компонент — **ЛКМ по иконке**):
- Выберите корпус (Computer Case / Корпус робота) и установите следующие компоненты:
@items: opencomputers:apu1|APU (Процессор + Видеокарта)|res_oc_apu_ram, opencomputers:ram1|Оперативная память (RAM)|res_oc_apu_ram, opencomputers:eeprom|BIOS (EEPROM Lua BIOS)|res_oc_bios_disk, opencomputers:diskdrive|Дисковод (Disk Drive)|res_oc_bios_disk, opencomputers:keyboard|Клавиатура (Keyboard)|res_oc_io_screen, opencomputers:screen1|Монитор 1 уровня (Screen Tier 1)|res_oc_io_screen, opencomputers:inventoryupgrade|Улучшение: Инвентарь|res_oc_inv_upgrades, opencomputers:inventorycontrollerupgrade|Улучшение: Контроллер инвентаря|res_oc_inv_upgrades

- Также не забудьте жёсткий диск (HDD) для хранения операционной системы и ваших программ.
- Нажмите кнопку **Assemble** (Собрать) и дождитесь завершения сборки.

![[screenshot_35427.png]]


---

### 3. Установка OpenOS
1. Поставьте собранного робота в мир и вставьте в его слот дискеты **OpenOS (Floppy Disk)**.
2. Включите робота (ПКМ → кнопка питания) и дождитесь загрузки системы с дискеты.
3. Введите в терминале команду:
```lua
install
```

4. Подтвердите установку на жёсткий диск (`Y`) и перезагрузите робота (`Y`). После перезагрузки дискету OpenOS можно вынуть!

![[screenshot_48927.png]]

---

### 4. Использование Планшета OC-EDU
Возьмите в руки **Планшет OC-EDU** и кликните **Шифт+ПКМ по роботу**, чтобы привязаться к нему:
@items: ocedurebooted:tablet|Планшет OC-EDU|res_oc_openos_tablet

- В планшете вы можете писать программы на **Блоках** или на **Lua**, сохранять файлы в `/home` и запускать их кнопкой **▶ Run** (интерфейс сразу закроется, чтобы вы видели работу робота!).

![Скриншот: Подключение планшета к роботу](tablet_connect.png)