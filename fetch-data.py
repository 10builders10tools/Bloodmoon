#!/usr/bin/env python3
"""Downloads the Minecraft server from Mojang and unpacks its data into assets/datapack."""
import hashlib, io, json, pathlib, shutil, urllib.request, zipfile

MANIFEST = "https://piston-meta.mojang.com/mc/game/version_manifest_v2.json"
ASSETS = pathlib.Path(__file__).resolve().parent / "assets"
VERSION = json.loads((ASSETS / "game_version.json").read_text())["id"]


def get(url, sha1=None):
    with urllib.request.urlopen(url, timeout=60) as r:
        data = r.read()
    if sha1 and hashlib.sha1(data).hexdigest() != sha1:
        raise SystemExit(f"checksum mismatch for {url}")
    return data


target = ASSETS / "datapack"
if target.exists():
    raise SystemExit(f"{target} already exists")
entry = next(v for v in json.loads(get(MANIFEST))["versions"] if v["id"] == VERSION)
server = json.loads(get(entry["url"], entry["sha1"]))["downloads"]["server"]
print(f"downloading Minecraft {VERSION}")
outer = zipfile.ZipFile(io.BytesIO(get(server["url"], server["sha1"])))
inner = zipfile.ZipFile(io.BytesIO(outer.read(f"META-INF/versions/{VERSION}/server-{VERSION}.jar")))
# Renamed at the end, so an interrupted run leaves no half filled datapack.
part = ASSETS / "datapack.part"
shutil.rmtree(part, ignore_errors=True)
inner.extractall(part, [n for n in inner.namelist() if n.startswith("data/")])
shutil.copytree(ASSETS / "conventional_tags/data/c", part / "data/c")
part.rename(target)
print(f"unpacked into {target}")
