import hashlib
import json
import os
from datetime import datetime, timezone

MODPACK_ROOT = os.path.dirname(os.path.abspath(__file__))
SYNC_DIRS = ["mods", "config", "skins", "resourcepacks", "oc-edu"]
MANIFEST_PATH = os.path.join(MODPACK_ROOT, "manifest.json")

# Client-only mod filename prefixes (excluded from dedicated server sync)
CLIENT_ONLY_MOD_PREFIXES = (
    "sodium-",
    "reeses-sodium-options-",
    "immediatelyfast-",
    "skinlayers3d-",
    "chat_heads-",
    "oceduskins-",
    "mousetweaks-",
    "appleskin-",
    "badoptimizations-",
    "chloride-",
    "cullleaves-",
    "cull-leaves-",
    "dynamiclights-",
    "fastipping-",
    "fast-ip-ping-",
    "distanthorizons-",
    "notenoughcrashes-",
    "travelerstitles-",
    "item_descriptions-",
    "immersiveoverlays-",
    "minecraft-cursor-",
    "ryoamiclights-",
    "obsidianui-",
)


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def detect_side(rel_path: str) -> str:
    low = rel_path.lower()
    if low.startswith("oc-edu/"):
        return "both"
    if low.startswith("mods/"):
        name = os.path.basename(low)
        if any(name.startswith(p) for p in CLIENT_ONLY_MOD_PREFIXES):
            return "client"
        return "both"
    if low.startswith("server_mods/"):
        return "server"
    return "client"


def generate_manifest() -> dict:
    files = []
    for folder in SYNC_DIRS + ["server_mods"]:
        folder_path = os.path.join(MODPACK_ROOT, folder)
        if not os.path.isdir(folder_path):
            continue
        for root, _, filenames in os.walk(folder_path):
            for name in sorted(filenames):
                if name.startswith(".") or name == "README.md":
                    continue
                full_path = os.path.join(root, name)
                rel_path = os.path.relpath(full_path, MODPACK_ROOT).replace("\\", "/")
                entry = {
                    "path": rel_path,
                    "size": os.path.getsize(full_path),
                    "sha256": sha256_file(full_path),
                }
                if rel_path.lower().startswith(("mods/", "server_mods/")):
                    entry["side"] = detect_side(rel_path)
                files.append(entry)

    files.sort(key=lambda x: x["path"].lower())
    manifest = {
        "name": "OC Edu Rebooted Modpack",
        "version": datetime.now(timezone.utc).strftime("%Y.%m.%d-%H%M"),
        "minecraft_version": "1.21.1",
        "loader": "neoforge",
        "loader_version": "21.1.265",
        "sync_dirs": SYNC_DIRS,
        "client_only_prefixes": list(CLIENT_ONLY_MOD_PREFIXES),
        "files": files,
    }
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Updated manifest.json: {len(files)} files indexed (version {manifest['version']}).")
    return manifest


if __name__ == "__main__":
    generate_manifest()
