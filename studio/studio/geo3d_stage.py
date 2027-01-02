"""Private video review only. Keep OAuth data, video IDs and metadata out of CI logs."""
import hashlib
import os
import sys
import unicodedata
from pathlib import Path

import requests

from . import youtube

# Pin the destination independently of account names, handles and job inputs.
CHANNEL_SHA256 = "7bd838c9abc9f610e34c78192c8f1d7275be61594dcf8b5c299faf817129370f"


class Stop(Exception):
    """Only fixed, non-sensitive messages may be shown in CI."""


def normalized(title):
    return ''.join(unicodedata.normalize("NFKC", title).casefold().split())


def read(session, resource, **params):
    response = session.get(f"{youtube.API}/{resource}", params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def find_previous(session, playlist, title, marker):
    # Owner uploads include private videos. Never infer absence from a truncated list.
    seen = set()
    page = {}
    matches = []
    while True:
        data = read(session, "playlistItems", part="contentDetails", playlistId=playlist,
                    maxResults=50, **page)
        ids = [i["contentDetails"]["videoId"] for i in data["items"]]
        if ids:
            rows = read(session, "videos", part="snippet,status", id=",".join(ids))["items"]
            if {v["id"] for v in rows} != set(ids):
                raise Stop("Incomplete upload history; inspect Studio.")
            for row in rows:
                snippet = row["snippet"]
                same_title = normalized(snippet["title"]) == normalized(title)
                tagged = marker in snippet.get("tags", [])
                if same_title or tagged:
                    if not tagged or not same_title:
                        raise Stop("Possible duplicate; inspect Studio.")
                    matches.append(row)
        token = data.get("nextPageToken")
        if not token:
            break
        if token in seen or len(seen) >= 99:
            raise Stop("Upload history could not be verified.")
        seen.add(token)
        page = {"pageToken": token}
    if len(matches) > 1:
        raise Stop("Multiple versions exist; inspect Studio.")
    return matches[0] if matches else None


def verify(row, channel):
    if row["snippet"]["channelId"] != channel or row["status"]["privacyStatus"] != "private":
        raise Stop("Review destination or visibility mismatch.")
    state = row["status"]["uploadStatus"]
    if state not in ("uploaded", "processed"):
        raise Stop("Video processing requires review in Studio.")
    return state


def review(folder, mode, session):
    if mode not in ("inspect", "stage", "thumbnail"):
        raise Stop("Unsupported operation.")
    video = folder / "review.mp4"
    title = (folder / "title.txt").read_text(encoding="utf-8").strip()
    desc = (folder / "description.txt").read_text(encoding="utf-8").strip()
    image = (folder / "preview.jpeg").read_bytes()
    if (not 0 < len(title) <= 100 or not 0 < len(desc.encode()) <= 5000 or
            not image.startswith(b"\xff\xd8") or len(image) > 2_000_000 or
            any(c in title + desc for c in "<>")):
        raise Stop("Invalid metadata or thumbnail.")
    with video.open("rb") as source:
        if source.read(12)[4:8] != b"ftyp":
            raise Stop("Invalid MP4.")
        source.seek(0)
        marker = "geo3d-" + hashlib.file_digest(source, "sha256").hexdigest()[:24]

    session.headers.update(Authorization="Bearer " + youtube.access_token(session))
    channels = read(session, "channels", part="contentDetails", mine="true")
    if len(channels["items"]) != 1 or channels.get("nextPageToken"):
        raise Stop("Expected exactly one channel.")
    item = channels["items"][0]
    channel = item["id"]
    if hashlib.sha256(channel.encode()).hexdigest() != CHANNEL_SHA256:
        raise Stop("Wrong channel. Nothing uploaded.")
    previous = find_previous(session, item["contentDetails"]["relatedPlaylists"]["uploads"],
                             title, marker)
    if previous:
        status = verify(previous, channel)
        if mode != "thumbnail":
            print("Existing private review:", status, "- no new upload.")
            return
        vid = previous["id"]
    elif mode == "inspect":
        print("Channel and inputs verified. No matching upload.")
        return
    elif mode == "thumbnail":
        raise Stop("No verified private video to update.")
    else:
        print("Starting one private upload. If interrupted, inspect Studio before retrying.", flush=True)
        vid = youtube.upload_video(video, title, desc, tags=[marker, "3D地形"],
                                   privacy="private", category_id="27", made_for_kids=False,
                                   synthetic_media=True, default_language="ja", session=session)
        rows = read(session, "videos", part="snippet,status", id=vid)["items"]
        if len(rows) != 1 or rows[0]["id"] != vid:
            raise Stop("Upload sent. Verify in Studio before any retry.")
        status = verify(rows[0], channel)
    print("Private review confirmed:", status, flush=True)
    result = session.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                          params={"videoId": vid, "uploadType": "media"},
                          data=image, headers={"Content-Type": "image/jpeg"}, timeout=60)
    if not result.ok or not result.json().get("items"):
        raise Stop("Private video exists. Retry only the thumbnail.")
    print("Thumbnail accepted.")


if __name__ == "__main__":
    try:
        with requests.Session() as client:
            review(Path(os.environ["RUNNER_TEMP"]), os.environ["MODE"], client)
    except Stop as exc:
        sys.exit(str(exc))
    except Exception:
        sys.exit("Verification incomplete. Inspect Studio before any retry.")
