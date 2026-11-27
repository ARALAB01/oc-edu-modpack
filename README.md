# OC Edu Rebooted — Modpack Repository

Готовая папка сборки для публикации на GitHub (например, `https://github.com/ARALAB01/oc-edu-modpack`).

## Состав сборки (Minecraft 1.21.1 / NeoForge 21.1.262)
- `ocedurebooted-0.1.0.jar` — OC Edu Rebooted (IDE, Blockly, Учебник)
- `opencomputers-1.9.4-5.jar` — OpenComputers: Rebooted
- `ScalableCatsForce-NeoForge-3.7.1-build-11-with-library.jar` — библиотека для OC
- `create-1.21.1-6.0.10-280-slim.jar` — Create
- `ponder-neoforge-1.0.82+mc1.21.1.jar` — Ponder
- `flywheel-neoforge-1.21.1-1.0.6.jar` — Flywheel
- `Registrate-MC1.21-1.3.0+67.jar` — Registrate
- `sable-neoforge-1.21.1-2.0.6.jar` — Sable
- `create-aeronautics-neoforge-1.21.1.jar` — Create Aeronautics
- `rdpmouse-neoforge-1.21.1-1.0.0.jar` — RDPMouse

## Как опубликовать на GitHub
1. Создайте новый пустой репозиторий на GitHub (например `oc-edu-modpack`).
2. Откройте терминал в этой папке (`modpack/`) и выполните:
   ```bash
   git init
   git add .
   git commit -m "Initial modpack release"
   git branch -M main
   git remote add origin https://github.com/ARALAB01/oc-edu-modpack.git
   git push -u origin main
   ```

## Как добавлять новые моды и обновлять сборку у игроков
1. Положите нужные `.jar` в `mods/` (или конфиги в `config/`).
2. Запустите `update_manifest.bat` (или `python update_manifest.py`), чтобы пересчитать `manifest.json` и SHA-256 хеши.
3. Сделайте `git add . && git commit -m "Update mods" && git push`.
4. При следующем нажатии **ИГРАТЬ** кастомный лаунчер автоматически скачает новые/изменённые моды и удалит устаревшие!
