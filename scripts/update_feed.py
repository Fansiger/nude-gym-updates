import datetime
import hashlib
import json
import os

req = json.load(open("release-request.json", encoding="utf-8"))
ver = req["version"]
repo = os.environ["GITHUB_REPOSITORY"]
assets = {}

for abi in ("arm64-v8a", "x86_64"):
    name = f"Nude-{ver}-{abi}.apk"
    if not os.path.exists(name):
        continue
    digest = hashlib.sha256()
    with open(name, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    assets[abi] = {
        "url": f"https://github.com/{repo}/releases/download/v{ver}/{name}",
        "sha256": digest.hexdigest().upper(),
        "size": os.path.getsize(name),
    }

tz = datetime.timezone(datetime.timedelta(hours=8))
feed = {
    "versionCode": int(req["versionCode"]),
    "versionName": ver,
    "publishedAt": datetime.datetime.now(tz).isoformat(timespec="seconds"),
    "notes": req.get("notes", [])[:4],
    "force": bool(req.get("force", False)),
    "minSupportedVersionCode": 1,
    "assets": assets,
}

with open("update.json", "w", encoding="utf-8") as f:
    json.dump(feed, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(json.dumps(feed, ensure_ascii=False, indent=2))
