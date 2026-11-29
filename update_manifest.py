import hashlib
import json
import os
from datetime import datetime, timezone

MODPACK_ROOT = os.path.dirname(os.path.abspath(__file__))
SYNC_DIRS = ["mods", "config", "skins", "resourcepacks"]
MANIFEST_PATH = os.path.join(MODPACK_ROOT, "manifest.json")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def generate_manifest() -> dict:
    files = []
    for folder in SYNC_DIRS:
        folder_path = os.path.join(MODPACK_ROOT, folder)
        if not os.path.isdir(folder_path):
            continue
        for root, _, filenames in os.walk(folder_path):
            for name in sorted(filenames):
                if name.startswith(".") or name == "README.md":
                    continue
                full_path = os.path.join(root, name)
                rel_path = os.path.relpath(full_path, MODPACK_ROOT).replace("\\", "/")
                files.append({
                    "path": rel_path,
                    "size": os.path.getsize(full_path),
                    "sha256": sha256_file(full_path),
                })

    files.sort(key=lambda x: x["path"].lower())
    manifest = {
        "name": "OC Edu Rebooted Modpack",
        "version": datetime.now(timezone.utc).strftime("%Y.%m.%d-%H%M"),
        "minecraft_version": "1.21.1",
        "loader": "neoforge",
        "loader_version": "21.1.262",
        "sync_dirs": SYNC_DIRS,
        "files": files,
    }
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Updated manifest.json: {len(files)} files indexed (version {manifest['version']}).")
    return manifest


if __name__ == "__main__":
    generate_manifest()
