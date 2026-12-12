"""
Копирует все правки контента (учебник, квесты, скриншоты, 3D-постройки)
из рабочей папки игры (%APPDATA%/.ocedurebooted/oc-edu) в модпак (oc-edu/)
и на сервер (если указан), затем пересчитывает manifest.json.
"""
import os
import shutil
import subprocess
import sys

MODPACK_ROOT = os.path.dirname(os.path.abspath(__file__))
GAME_OC_EDU = os.path.join(os.environ.get("APPDATA", ""), ".ocedurebooted", "oc-edu")
MODPACK_OC_EDU = os.path.join(MODPACK_ROOT, "oc-edu")
SERVER_OC_EDU = r"E:\Games\oc-edu-rebooted\server\oc-edu"


def sync_dir(src: str, dst: str) -> int:
    copied = 0
    if not os.path.isdir(src):
        return 0
    for root, _, files in os.walk(src):
        rel = os.path.relpath(root, src)
        target_root = dst if rel == "." else os.path.join(dst, rel)
        os.makedirs(target_root, exist_ok=True)
        for name in files:
            s = os.path.join(root, name)
            d = os.path.join(target_root, name)
            if not os.path.exists(d) or os.path.getsize(s) != os.path.getsize(d) or int(os.path.getmtime(s)) > int(os.path.getmtime(d)):
                shutil.copy2(s, d)
                copied += 1
    return copied


def main():
    if not os.path.isdir(GAME_OC_EDU):
        print(f"[!] Папка не найдена: {GAME_OC_EDU}")
        return
    c1 = sync_dir(GAME_OC_EDU, MODPACK_OC_EDU)
    print(f"[+] Скопировано в модпак (oc-edu/): {c1} файл(ов)")
    if os.path.isdir(os.path.dirname(SERVER_OC_EDU)):
        c2 = sync_dir(MODPACK_OC_EDU, SERVER_OC_EDU)
        print(f"[+] Скопировано на сервер (server/oc-edu/): {c2} файл(ов)")
    subprocess.run([sys.executable, os.path.join(MODPACK_ROOT, "update_manifest.py")], check=True)


if __name__ == "__main__":
    main()
