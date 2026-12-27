"""geo3d video upload via the YouTube Data API (studio.youtube). Modes: check | upload (private only) | publish (private -> public; needs an explicit owner-approval reference).
Env: YT_OAUTH_CLIENT_ID/_CLIENT_SECRET/_REFRESH_TOKEN (the workflow maps the geo3d channel's refresh token onto the last one). Never prints a token or secret.
Usage: yt_upload.py check | upload VIDEO TITLE_FILE DESC_FILE THUMB | publish VIDEO_ID APPROVAL_REF"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "studio"))
from studio import youtube, ledger

def main():
    m = sys.argv[1]
    if m == "check":
        r = youtube.connection_check(); print(json.dumps(r, ensure_ascii=False, default=str)); return
    if m == "upload":
        video, tf, df, thumb = sys.argv[2:6]
        title = open(tf, encoding="utf-8").read().strip().splitlines()[0][:100]; desc = open(df, encoding="utf-8").read()
        vid = youtube.upload_video(video, title, desc, tags=["富士山", "駿河湾", "3D地形", "地形", "標高"], privacy="private", synthetic_media=True, default_language="ja")
        st = youtube.video_stats([vid]).get(vid, {}); out = {"video_id": vid, "privacyStatus": st.get("privacyStatus")}
        try: youtube.set_thumbnail(vid, thumb); out["thumbnail"] = "set"
        except Exception as e: out["thumbnail"] = "NOT set (" + str(e)[:120] + ")"   # 403 = phone verification (human step H2)
        print(json.dumps(out, ensure_ascii=False)); return
    if m == "publish":
        vid, ref = sys.argv[2], sys.argv[3]
        if len(ref.strip()) < 8: raise SystemExit("approval reference required (owner's H4 approval text/ref)")
        con = ledger.connect(":memory:")
        youtube.approve(con, "geo3d", youtube.APPROVE_PUBLIC, "owner:" + ref[:200]); youtube.set_privacy(vid, "public", con, "geo3d")
        print(json.dumps({"video_id": vid, "privacyStatus": youtube.video_stats([vid]).get(vid, {}).get("privacyStatus")})); return
    raise SystemExit(__doc__)
main()
