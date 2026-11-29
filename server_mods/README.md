# Серверные моды (server_mods)

Сюда можно положить `.jar` моды, которые нужны **только на сервере** и не должны скачиваться на клиент.
Клиентские моды (Sodium, Iris, ImmediatelyFast, 3D Skin Layers, Chat Heads, OCEduSkins) автоматически помечаются в `manifest.json` как `"side": "client"` и исключаются сервером при запуске `start_server.bat`.
