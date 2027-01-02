"""Move one reviewed cut through a GitHub draft release. No publishing operations."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import secrets
import subprocess
import sys
import tempfile

REPO = "takahashi-shoten/takahashi-dashboard"
BASE = f"repos/{REPO}/releases"
CHUNK = 32 * 1024**2
MAX_PARTS = 96  # one page including the three sidecars
SIDECARS = {"title.txt": 512, "description.txt": 5000, "preview.jpeg": 2_000_000}


class Invalid(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def api(endpoint, *args):
    # Never include API response bodies, upload URLs or metadata in CI diagnostics.
    return subprocess.run(["gh", "api", endpoint, *args], check=True, timeout=180,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout


def draft(number):
    require(re.fullmatch("[1-9][0-9]{0,19}", str(number)), "Invalid draft number.")
    data = json.loads(api(f"{BASE}/{number}"))
    require(data["id"] == int(number) and data["draft"] is True and
            re.fullmatch("geo3d-review-[0-9a-f]{24}", data["tag_name"]),
            "Expected a private review draft.")


def inventory(number):
    draft(number)
    rows = json.loads(api(f"{BASE}/{number}/assets?per_page=100"))
    assets = {row["name"]: row for row in rows}
    require(len(rows) == len(assets) <= MAX_PARTS + len(SIDECARS) and
            all(a["state"] == "uploaded" for a in rows), "Incomplete draft assets.")
    return assets


def digest(data):
    return hashlib.sha256(data).hexdigest()


def package_hash(video_hash, sidecars):
    # Fixed order, four fixed-width hashes. The dispatch pins video AND presentation.
    checks = [video_hash] + [digest(sidecars[name]) for name in SIDECARS]
    return digest("".join(checks).encode("ascii"))


def verify_sidecars(files):
    require(all(0 < len(files[k]) <= limit for k, limit in SIDECARS.items()),
            "Invalid sidecar size.")
    title = files["title.txt"].decode().strip()
    desc = files["description.txt"].decode().strip()
    require(0 < len(title) <= 100 and desc and not any(c in title + desc for c in "<>")
            and files["preview.jpeg"].startswith(b"\xff\xd8"), "Invalid metadata or JPEG.")


def upload_part(number, existing, name, data):
    checksum = "sha256:" + digest(data)
    if name in existing:
        row = existing.pop(name)
    else:
        draft(number)
        # A regular file supplies a known Content-Length even when the master is piped.
        with tempfile.NamedTemporaryFile() as part:
            part.write(data)
            part.flush()
            url = f"https://uploads.github.com/{BASE}/{number}/assets?name={name}"
            row = json.loads(api(url, "-X", "POST", "-H", "Content-Type: application/octet-stream",
                                 "--input", part.name))
    require(row["state"] == "uploaded" and row["name"] == name and row["size"] == len(data)
            and row.get("digest") == checksum, "Part mismatch. Do not reuse this draft.")


def prepare(stream, files, expected, number=None):
    """With no number, perform a fully offline preflight. Resume by immutable part digest."""
    verify_sidecars(files)
    require(re.fullmatch("[0-9a-f]{64}", expected), "Expected a full master SHA-256.")
    existing = inventory(number) if number else {}
    sha = hashlib.sha256()
    count = 0
    while block := stream.read(CHUNK):
        require(count < MAX_PARTS, "Review exceeds part limit.")
        if not count:
            require(block[4:8] == b"ftyp", "Expected MP4.")
        sha.update(block)
        if number:
            upload_part(number, existing, f"part-{count:03d}", block)
        count += 1
    require(count and sha.hexdigest() == expected, "Master hash mismatch.")
    if number:
        for name in SIDECARS:
            upload_part(number, existing, name, files[name])
        require(not existing, "Unexpected assets in draft.")
        draft(number)
    return package_hash(expected, files)


def fetch(number, pin, folder):
    require(re.fullmatch("[0-9a-f]{64}", pin), "Expected a full package SHA-256.")
    assets = inventory(number)
    count = len(assets) - len(SIDECARS)
    require(1 <= count <= MAX_PARTS, "Invalid part count.")
    names = [f"part-{i:03d}" for i in range(count)]
    require(set(assets) == set(names) | SIDECARS.keys(), "Unexpected or missing asset.")

    def download(name, limit):
        item = assets[name]
        require(0 < item["size"] <= limit and type(item["id"]) is int, "Invalid asset.")
        data = api(f"{BASE}/assets/{item['id']}", "-H", "Accept: application/octet-stream")
        require(len(data) == item["size"] and item["digest"] == "sha256:" + digest(data),
                "Asset verification failed.")
        return data

    files = {name: download(name, limit) for name, limit in SIDECARS.items()}
    verify_sidecars(files)
    sha = hashlib.sha256()
    with (folder / "review.mp4").open("xb") as output:
        for name in names:
            part = download(name, CHUNK)
            require(len(part) == CHUNK or name == names[-1], "Short intermediate part.")
            sha.update(part)
            output.write(part)
    require(package_hash(sha.hexdigest(), files) == pin, "Package verification failed.")
    draft(number)
    for name, data in files.items():
        with (folder / name).open("xb") as f:
            f.write(data)


def probe(path, seconds):
    require(re.fullmatch("[1-9][0-9]{0,4}", seconds), "Expected whole seconds.")
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-f", "mov",
        "-show_entries", "stream=codec_type,codec_name,width,height,duration:format=duration",
        "-of", "json", str(path)], timeout=90, stderr=subprocess.DEVNULL)
    info = json.loads(raw)
    videos = [s for s in info["streams"] if s["codec_type"] == "video"]
    audio = [s for s in info["streams"] if s["codec_type"] == "audio"]
    require(len(videos) == len(audio) == 1 and videos[0]["width"] == 3840
            and videos[0]["height"] == 2160 and videos[0]["codec_name"] == "h264"
            and audio[0]["codec_name"] == "aac" and all(
                abs(float(s["duration"]) - int(seconds)) <= 0.5
                for s in (videos[0], audio[0], info["format"])), "4K format or duration mismatch.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["check", "create-draft", "send", "fetch", "probe"])
    parser.add_argument("--folder", type=Path, required=True)
    parser.add_argument("--master", default="")
    parser.add_argument("--draft", default="")
    parser.add_argument("--pin", default="")
    parser.add_argument("--seconds", default="")
    args = parser.parse_args()
    if args.operation == "fetch":
        fetch(args.draft, args.pin, args.folder)
    elif args.operation == "probe":
        probe(args.folder / "review.mp4", args.seconds)
    else:
        files = {name: (args.folder / name).read_bytes() for name in SIDECARS}
        verify_sidecars(files)
        if args.operation == "create-draft":
            tag = "geo3d-review-" + secrets.token_hex(12)
            result = json.loads(api(BASE, "-X", "POST", "-f", f"tag_name={tag}",
                                    "-F", "draft=true", "-f", "name=Private review - DO NOT PUBLISH"))
            require(result["draft"] is True, "Draft creation not confirmed.")
            print(result["id"])
        else:
            if args.operation == "send":
                require(args.draft, "Provide the review draft number.")
            print(prepare(sys.stdin.buffer, files, args.master,
                          args.draft if args.operation == "send" else None))


if __name__ == "__main__":
    try:
        main()
    except Invalid as error:
        sys.exit(str(error))
    except Exception:
        sys.exit("Review transfer failed. Check permissions, assets and media locally.")
